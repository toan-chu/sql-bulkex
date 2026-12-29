"""Find the shared folder again after somebody renames or moves it on SharePoint.

The folder carries a mark, _system/bulkex-<id>.id, and config/bulkex.yaml remembers that id. When the saved path no
longer exists, the synced OneDrive / SharePoint folders are searched for the mark and the config is corrected.
The id is in the file name, so the search only lists folders and never makes OneDrive download anything.
Nothing here creates the shared folder: a re-created path would be synced to everyone as an empty copy.
"""
from __future__ import annotations

import dataclasses
import datetime as dt
import os
import re
import uuid
from pathlib import Path

from .config import Settings, WorkspaceMissing, update_config

MARK_RE = re.compile(r"^bulkex-([0-9a-f]{12})\.id$")
MAX_DEPTH = 10
PROBLEM_FILE = "PROBLEM.txt"  # in config/: the log lives in the shared folder, which is exactly what is missing


def sync_roots() -> list:
    """OneDrive / SharePoint folders synced on this computer (Windows registry + environment)."""
    roots, seen = [], set()
    try:
        import winreg
        base = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\SyncEngines\Providers\OneDrive")
        i = 0
        while True:
            try:
                sub = winreg.OpenKey(base, winreg.EnumKey(base, i))
            except OSError:
                break
            i += 1
            try:
                mount, _ = winreg.QueryValueEx(sub, "MountPoint")
                if mount and mount not in seen and Path(mount).exists():
                    seen.add(mount)
                    roots.append(Path(mount))
            except OSError:
                continue
    except (ImportError, OSError):
        pass
    for env in ("OneDriveCommercial", "OneDrive"):
        p = os.environ.get(env)
        if p and p not in seen and Path(p).exists():
            seen.add(p)
            roots.append(Path(p))
    return roots


def is_workspace(path: Path) -> bool:
    return (path / "_system").is_dir() and (folder_id(path) is not None or (path / "input").is_dir())


def folder_id(path: Path) -> str | None:
    try:
        for name in os.listdir(path / "_system"):
            m = MARK_RE.match(name)
            if m:
                return m.group(1)
    except OSError:
        pass
    return None


def new_id() -> str:
    return uuid.uuid4().hex[:12]


def mark(path: Path, ws_id: str):
    (path / "_system" / f"bulkex-{ws_id}.id").write_text(
        "BulkEx finds this folder by this file, even after the folder is renamed or moved. Please keep it.\n", encoding="utf-8")


def history(path: Path) -> int:
    """Requests already answered here. An empty copy made by an old version has none."""
    n = 0
    for sub in ("done", "failed"):
        try:
            n += sum(name.endswith(".json") for name in os.listdir(path / "_system" / sub))
        except OSError:
            pass
    return n


def find_workspaces(roots) -> list:
    """Every BulkEx shared folder below the given folders."""
    roots = sorted({Path(r) for r in roots}, key=lambda p: len(p.parts))
    top = [r for i, r in enumerate(roots) if not any(r.is_relative_to(o) for o in roots[:i])]
    found, todo = [], [(r, 0) for r in top]
    while todo:
        folder, depth = todo.pop()
        if is_workspace(folder):
            found.append(folder)
            continue
        if depth >= MAX_DEPTH:
            continue
        try:
            with os.scandir(folder) as entries:
                todo += [(Path(e.path), depth + 1) for e in entries
                         if not e.name.startswith((".", "$")) and e.is_dir(follow_symlinks=False)]
        except OSError:  # no permission, or renamed while we look
            continue
    return sorted(found)


def locate(current: Path, ws_id: str | None, roots=None) -> Path:
    """The shared folder's path now. Raises WorkspaceMissing instead of guessing between several folders."""
    current = Path(current)
    here = is_workspace(current)
    if here and (folder_id(current) == ws_id if ws_id else folder_id(current) or history(current)):
        return current
    others = [p for p in find_workspaces(sync_roots() if roots is None else roots) if p != current]
    if ws_id:
        matches = [p for p in others if folder_id(p) == ws_id]
    else:  # saved by a version without marks: the folder people really used is the one with answered requests
        matches = [p for p in others if history(p)]
    if len(matches) == 1:
        return matches[0]
    if here:
        return current
    if matches:
        raise WorkspaceMissing(f"The shared folder {current} is gone and {len(matches)} folders could replace it: "
                               + "; ".join(map(str, matches)) + ". Run CAI-DAT.bat and choose one.", matches)
    raise WorkspaceMissing(f"The shared folder {current} is gone and was not found in the synced OneDrive folders. "
                           "Check that OneDrive is running and still syncs it, or run CAI-DAT.bat to choose another folder.", others)


def settle(settings: Settings, config_dir: Path, roots=None) -> Settings:
    """Settings that point at the shared folder as it is now; config/bulkex.yaml is corrected when it has moved."""
    config_dir, old = Path(config_dir), settings.workspace
    problem = config_dir / PROBLEM_FILE
    try:
        path = locate(old, settings.workspace_id, roots)
    except WorkspaceMissing as e:
        problem.write_text(f"{dt.datetime.now().isoformat(timespec='seconds')}\n{e}\n", encoding="utf-8")
        raise
    problem.unlink(missing_ok=True)
    ws_id = settings.workspace_id or folder_id(path) or new_id()
    if folder_id(path) != ws_id:
        mark(path, ws_id)
    if path != old or ws_id != settings.workspace_id:
        update_config(config_dir, workspace=str(path), workspace_id=ws_id)
    if path == old:
        return dataclasses.replace(settings, workspace_id=ws_id)
    own_log = settings.log_dir != old / "_system" / "log"
    return dataclasses.replace(settings, workspace=path, workspace_id=ws_id, log_dir=settings.log_dir if own_log else None)
