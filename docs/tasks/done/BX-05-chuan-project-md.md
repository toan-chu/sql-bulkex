# BX-05 — Đưa repo về chuẩn PROJECT.md

Người làm: Claude · Nhánh: `BX-05-chuan-project-md` · 2026-12-29

## Đề bài
Kỳ vọng của người dùng: "Refractor Repo này theo chuẩn mới của PROJECT.md" · "Chuẩn mới là ko còn folder handoff nữa nhé."

Chỉ đổi cấu trúc và tài liệu. Ngoài phạm vi: đổi cách chạy của runner, trang web, trình cài đặt.

## Phép thử
- Gốc repo có `AGENTS.md` và `docs/`, không còn `handoff/`.
- `app/` không đổi hành vi: phép thử ra đúng như mốc trước khi sửa.

## Việc cần làm
- [x] Chạy phép thử lấy mốc
- [x] Chuyển nội dung còn đúng, bỏ phần đã chết
- [x] CI, lint, quét bí mật trước khi commit
- [x] So lại với mốc

## Báo cáo

| File cũ | Nội dung còn đúng | Chỗ mới |
|---|---|---|
| `handoff/RULES.md` phần A | không, chuẩn cũ | bỏ, `AGENTS.md` theo PROJECT.md |
| `handoff/RULES.md` phần B | luật sản phẩm | `AGENTS.md`, mục Quy ước riêng (bỏ `configure_stdio()` và luật đọc workbook: code hiện tại không còn dùng) |
| `handoff/MAP.md` | kiến trúc v7 | `docs/design.md` |
| `handoff/STATE.md` | việc chờ người dùng, bẫy | `docs/progress.md` |
| phiếu BX-01, BX-02, BX-04 | lịch sử | `docs/tasks/done/`, giữ nguyên nội dung |
| quyết định nằm trong BX-02 | lý do bỏ v6, lý do `output/` chỉ ở trên mây | `docs/decisions/` |
| `REF-SQL_Code-Standardization.xlsx` | bảng tra cứu | `docs/reference/` |
| `handoff-standard-v2.0.md`, `REF-handoff-standard-v1.1.md`, `SPEC-bulkex-v6.md` | không | bỏ, còn trong lịch sử git |

Thêm mới: `CLAUDE.md` (một dòng trỏ tới `AGENTS.md`), `.github/workflows/ci.yml`, `ruff.toml`, `.pre-commit-config.yaml`, `requirements-dev.txt`. Trong `app/` chỉ đổi một dòng chú thích trỏ tới file luật.

Kết quả so mốc, Windows 11, Python 3.14, PostgreSQL 18:

```text
trước: 1 failed, 44 passed
sau:   1 failed, 44 passed
```

Phép thử hỏng là `test_full_setup_into_a_test_folder`, hỏng sẵn từ trước: bản giả lập lệnh hệ thống trả về rỗng nên chỉ qua được trên Linux. Sửa ở BX-06.

## Soát
ĐẠT ngày 2026-12-29: CI trên GitHub xanh cả hai phần (Linux có PostgreSQL: 57 đạt; Windows không có PostgreSQL: 10 đạt, 47 bỏ qua). Người dùng cho đẩy thẳng lên nhánh chính.
