"""The shared folder is renamed or moved on SharePoint: the runner follows it and never makes an empty copy. No PostgreSQL needed."""
import subprocess
import sys
from pathlib import Path

import pytest

from bulkex import workspace as W
from bulkex.config import Settings, load_settings, load_yaml
from bulkex.runner import PassLock

APP = Path(__file__).resolve().parents[2] / "app"


def make_ws(path, done=0, ws_id=None):
    for sub in ("input", "output", "_system/done", "_system/failed"):
        (path / sub).mkdir(parents=True)
    for i in range(done):
        (path / "_system" / "done" / f"r{i}.json").write_text("{}", encoding="utf-8")
    if ws_id:
        W.mark(path, ws_id)
    return path


def configure(tmp_path, ws, ws_id=None):
    cfgdir = tmp_path / "config"
    cfgdir.mkdir(exist_ok=True)
    text = f"workspace: '{ws}'\nmax_rows: 7\n" + (f"workspace_id: {ws_id}\n" if ws_id else "")
    (cfgdir / "bulkex.yaml").write_text(text, encoding="utf-8")
    return cfgdir


def settle(tmp_path, cfgdir):
    return W.settle(load_settings(cfgdir), cfgdir, roots=[tmp_path / "sync"])


def test_renamed_parent_folder_is_followed_and_remembered(tmp_path):
    old = make_ws(tmp_path / "sync" / "Data-Analysis" / "data-request" / "BulkEx", done=2, ws_id="aaaaaaaaaaaa")
    cfgdir = configure(tmp_path, old, "aaaaaaaaaaaa")
    (tmp_path / "sync" / "Data-Analysis").rename(tmp_path / "sync" / "05_Data-Analysis")
    new = tmp_path / "sync" / "05_Data-Analysis" / "data-request" / "BulkEx"
    s = settle(tmp_path, cfgdir)
    assert s.workspace == new and s.log_dir == new / "_system" / "log"
    saved = load_yaml(cfgdir / "bulkex.yaml")
    assert saved["workspace"] == str(new) and saved["max_rows"] == 7      # the admin's other settings stay
    assert not (tmp_path / "sync" / "Data-Analysis").exists()             # no empty copy at the old place


def test_the_bulkex_folder_itself_can_be_renamed(tmp_path):
    old = make_ws(tmp_path / "sync" / "BulkEx", ws_id="aaaaaaaaaaaa")
    cfgdir = configure(tmp_path, old, "aaaaaaaaaaaa")
    old.rename(tmp_path / "sync" / "Lay du lieu XNK")
    assert settle(tmp_path, cfgdir).workspace == tmp_path / "sync" / "Lay du lieu XNK"


def test_folder_not_found_stops_with_a_note_and_creates_nothing(tmp_path):
    (tmp_path / "sync").mkdir()
    gone = tmp_path / "sync" / "Gone" / "BulkEx"
    cfgdir = configure(tmp_path, gone, "aaaaaaaaaaaa")
    with pytest.raises(W.WorkspaceMissing):
        settle(tmp_path, cfgdir)
    assert not gone.parent.exists()
    assert str(gone) in (cfgdir / W.PROBLEM_FILE).read_text(encoding="utf-8")
    make_ws(gone, ws_id="aaaaaaaaaaaa")                                    # OneDrive brings it back
    assert settle(tmp_path, cfgdir).workspace == gone
    assert not (cfgdir / W.PROBLEM_FILE).exists()


def test_two_copies_are_never_guessed(tmp_path):
    make_ws(tmp_path / "sync" / "A" / "BulkEx", ws_id="aaaaaaaaaaaa")
    make_ws(tmp_path / "sync" / "B" / "BulkEx", ws_id="aaaaaaaaaaaa")
    cfgdir = configure(tmp_path, tmp_path / "sync" / "Old" / "BulkEx", "aaaaaaaaaaaa")
    with pytest.raises(W.WorkspaceMissing) as e:
        settle(tmp_path, cfgdir)
    assert len(e.value.candidates) == 2


def test_upgrade_leaves_the_empty_copy_for_the_folder_with_history(tmp_path):
    """The old version re-created the renamed path as an empty folder; its config still points there."""
    ghost = make_ws(tmp_path / "sync" / "Data-Analysis" / "BulkEx")
    make_ws(tmp_path / "sync" / "03_Tool" / "BulkEx")                      # another empty copy
    real = make_ws(tmp_path / "sync" / "01_Data-Request" / "BulkEx", done=3)
    cfgdir = configure(tmp_path, ghost)
    s = settle(tmp_path, cfgdir)
    assert s.workspace == real
    assert W.folder_id(real) == load_yaml(cfgdir / "bulkex.yaml")["workspace_id"]   # found by its mark from now on


def test_upgrade_keeps_a_working_folder(tmp_path):
    mine = make_ws(tmp_path / "sync" / "BulkEx", done=1)
    make_ws(tmp_path / "sync" / "99_Archive" / "BulkEx", done=50)
    cfgdir = configure(tmp_path, mine)
    assert settle(tmp_path, cfgdir).workspace == mine


def test_missing_workspace_is_not_created_by_the_runner(tmp_path):
    with pytest.raises(W.WorkspaceMissing):
        Settings(workspace=tmp_path / "nope" / "BulkEx").ensure_dirs()
    assert not (tmp_path / "nope").exists()


def test_lock_frees_itself_when_its_process_is_killed(tmp_path):
    """A lock file left by a killed pass used to block every pass for 3 hours."""
    path = tmp_path / "runner.lock"
    code = ("import sys, time; sys.path.insert(0, sys.argv[1]); from pathlib import Path; from bulkex.runner import PassLock; "
            "lock = PassLock(Path(sys.argv[2])); print(lock.acquire(), flush=True); time.sleep(60)")
    p = subprocess.Popen([sys.executable, "-B", "-c", code, str(APP), str(path)], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, text=True)
    try:
        assert p.stdout.readline().strip() == "True"
        assert PassLock(path).acquire() is False
    finally:
        p.kill()
        p.wait()
    lock = PassLock(path)
    assert lock.acquire() is True
    lock.release()


def test_a_deleted_subfolder_is_put_back(tmp_path):
    ws = make_ws(tmp_path / "sync" / "BulkEx", done=1, ws_id="aaaaaaaaaaaa")
    (ws / "output").rmdir()
    s = settle(tmp_path, configure(tmp_path, ws, "aaaaaaaaaaaa"))
    s.ensure_dirs()
    assert s.workspace == ws and (ws / "output").is_dir()


def test_the_move_is_written_in_the_log(tmp_path, monkeypatch):
    from bulkex import __main__ as M
    make_ws(tmp_path / "sync" / "New" / "BulkEx", ws_id="aaaaaaaaaaaa")
    cfgdir = configure(tmp_path, tmp_path / "sync" / "Old" / "BulkEx", "aaaaaaaaaaaa")
    (cfgdir / "connection.yaml").write_text("password: x\n", encoding="utf-8")
    monkeypatch.setattr(M, "CONFIG_DIR", cfgdir)
    monkeypatch.setattr(M, "load_settings", lambda: load_settings(cfgdir))
    monkeypatch.setattr(M, "load_connection", lambda: {})
    monkeypatch.setattr(W, "sync_roots", lambda: [tmp_path / "sync"])
    monkeypatch.setattr(M, "run_with_lock", lambda r: 0)
    assert M.main(["once"]) == 0
    text = (tmp_path / "sync" / "New" / "BulkEx" / "_system" / "log" / "bulkex.log").read_text(encoding="utf-8")
    assert "renamed or moved" in text and "Old" in text
