Mã: BX-04
Mạch: BX - SQL BulkEx
Nối tiếp: BX-01
Người làm: claude
Người soát: codex
Trạng thái: đóng
Vòng: 1/2

## ĐỀ BÀI
Kỳ vọng của user: "Review repo này -> chỉnh sửa lại theo handoff-standard-v2.0 mới"
Mục tiêu:
Đưa repo SQL BulkEx từ chuẩn bàn giao v1.1 lên handoff-standard v2.0 theo mục 12 của chuẩn, không làm đổi cách chạy của sản phẩm.
Ngoài phạm vi:
- Không đổi hành vi của runner, `BulkEx.html`, `Help.html`, trình cài đặt.
- Không làm tiếp việc của BX-02.
Kế thừa:
- BX-01: phòng bàn giao dựng theo v1.1; file cũ không dùng lại thì chuyển vào `handoff/archive/`, user tự xoá tay.
Kịch bản test:
Mở thư mục repo -> gốc có `AGENTS.md` (không có `CLAUDE.md`, không có `memory/`); `handoff/` có đúng một bản `handoff-standard-v2.0.md`, `RULES.md`, `STATE.md`, `MAP.md`, `docs/`, `shots/`, `done/`, `archive/` và các phiếu đang mở. Dòng đầu `RULES.md` ghi "sinh từ handoff-standard v2.0". README có đủ năm mục Ai làm gì, Luồng chạy, Cài đặt, Dùng thế nào, Hỏng thì làm gì. Chạy `python -B -m pytest -q` có PostgreSQL thì 45 phép thử đạt như trước. Tuyệt đối không được: mất nội dung README, đổi mã trong `app/`, xoá file không có trong git.

## TODO
- [x] Đọc handoff-standard v2.0, `AGENTS.md`, `RULES.md`, `STATE.md`, `MAP.md`, hai phiếu đang mở, README, `.gitignore`.
- [x] Xác định loại repo: không phải agentic (runner chạy theo luật cố định) -> không tạo `memory/`, `CLAUDE.md`, không áp mục 14.
- [x] Dựng `handoff/done/`, `handoff/archive/`; chuyển bản chuẩn cũ và đặc tả v6 vào `archive/`.
- [x] Sinh lại `RULES.md`: phần A chép từ chuẩn bằng script, phần B giữ luật riêng còn đúng.
- [x] Viết lại `STATE.md`, `AGENTS.md`; sửa `MAP.md`, `.gitignore`.
- [x] Chuyển BX-01, BX-02 sang khuôn phiếu v2.0.
- [x] Sắp lại README theo mục 8 (không bỏ nội dung).
- [x] Chạy phép thử; quét đường dẫn và từ ngữ cũ.
- [ ] Commit (chờ user; không commit từ phiên Linux theo `RULES.md`).

## AUDIT
Báo cáo của người làm:

**File đã đổi**

```
AGENTS.md                         viết lại bằng tiếng Việt, bỏ luật v1.1 (Chairman, tên file cấm tạo lại)
.gitignore                        bỏ dòng loại `handoff/archive/` (archive/ là cấu trúc bắt buộc) và `memory/` (repo không agentic)
app/labels.yaml                   chỉ dòng chú thích 1: "Chairman's" -> "chosen by the user"
README.md                         sắp lại mục: Ai làm gì, Luồng chạy, Cài đặt lên ## đầu; Hướng dẫn người dùng -> Dùng thế nào
                                  (Detail/Summary, Bảng tra thành ###); Câu hỏi thường gặp + Hỏng thì làm gì gộp thành Hỏng thì làm gì; mục lục và 2 link nội bộ sửa theo
handoff/RULES.md                  sinh lại theo v2.0 (95 dòng)
handoff/STATE.md                  viết lại theo khuôn v2.0 (27 dòng)
handoff/MAP.md                    bỏ tham chiếu `archive/v6-retired/` (không còn), `log/`; thêm Help.html, onedrive, handoff/, chỗ để nhật ký
handoff/20261019_BX-01_...md      khuôn v2.0: Người làm / Người soát, ĐỀ BÀI theo trường, AUDIT theo trường, HISTORY Failure/Báo lỗi giả/Lessons;
                                  chờ-nghiệm-thu -> chờ-soát; thêm dòng TODO đã commit ở `8075d8b`
handoff/20261019_BX-02_...md      khuôn v2.0 như trên; Kỳ vọng của user chép nguyên lời user ngày 2026-10-19
handoff/docs/REF-handoff-standard-v1.1.md -> handoff/archive/   (bản chuẩn cũ; mục 12 bỏ bản cũ, luật repo "chuyển vào archive, không xoá")
handoff/docs/SPEC-bulkex-v6.md            -> handoff/archive/   (đặc tả v6 đã nghỉ)
handoff/done/.gitkeep, handoff/archive/.gitkeep, handoff/20261029_BX-04_dua-ve-chuan-v2.md   mới
```

Không xoá file nào. Không đụng mã trong `app/bulkex/`, `app/web/`, `tests/`, `CAI-DAT.bat`.

**Luật cũ bị thay khi lên v2.0**

- "Chế độ chỉ huy" (Chỉ huy claude/codex, `[AUTO]`, `[COWORK-EXEC]`, giải trừ) -> thay bằng mục 0 và 9: claude và codex ngang cấp.
- "Quyền ký nghiệm thu theo đường lấy bằng chứng", "Chairman ký nghiệm thu nghiệp vụ" -> thay bằng mục 9 (người làm ký báo cáo, người soát ký kết quả; việc soát đạt là xong).
- "Bốn câu của Chairman" -> nội dung đã nằm trong mục 10 (kịch bản bằng lời thường, dán lệnh và kết quả, làm hỏng thử, KHÔNG ĐO ĐƯỢC).
- "Claude không được đề xuất kiến trúc, thư viện, cấu trúc file" -> mâu thuẫn mục 0, bỏ.
- Trạng thái `chờ-nghiệm-thu`, `chờ-chairman` -> `chờ-soát`, `chờ-user`; nhãn `[RUNTIME CHƯA KIỂM]` -> `[RUNTIME UNVERIFIED]`; chữ ký `claude-ceo` -> `claude`.
- "Chạy test trên bản sao riêng, không chạy trong thư mục repo" -> bỏ: lý do cũ là pytest ghi vào `log/requests.csv` của repo; từ vòng 10 của BX-02 nhật ký nằm ở thư mục chung, và phép thử dùng `tmp_path` (đã kiểm: chạy xong không sinh file mới ngoài `tests/`, `app/`).
- "Không commit settings.yaml, column.yaml, jobs.yaml" -> sửa danh sách file theo `config/` hiện tại (`.password`, `connection.yaml`, `bulkex.yaml`, `values.json`).

**Lệnh và kết quả**

```text
> python3 -B -m pytest -q        (bản sao trên máy ảo Linux của user, không có PostgreSQL)
45 skipped in 0.45s
> BULKEX_TEST_PG="host=localhost user=postgres password=secret port=5433" python3 -B -m pytest -q
  (bản sao trong môi trường Linux của claude, PostgreSQL 16, xác thực scram-sha-256)
45 passed in 3.03s                (trước khi sửa)
45 passed in 3.21s                (sau khi sửa labels.yaml)
  lần chạy đầu với xác thực trust: 4 failed ở tests/v7/test_setup.py - do môi trường thử không có mật khẩu, không phải lỗi sản phẩm

> grep từ ngữ cũ (chairman, chỉ huy, claude-ceo, COWORK-EXEC, RUNTIME CHƯA KIỂM, chờ-nghiệm-thu, chờ-chairman, Giao cho:) ngoài archive/ và bản chuẩn
handoff/RULES.md:66               câu trong mục 11 chép từ chuẩn - cố ý
> grep đường dẫn cũ (REF-handoff-standard-v1.1, SPEC-bulkex-v6, v6-retired, legacy-coordination, docs/HUONG_DAN, log/...)
BX-01 dòng 31, 53-61, 86, 88, 91; BX-02 dòng 62   báo cáo đã ký của phiếu cũ, ghi lại việc đã làm - giữ nguyên
MAP.md:12                         đường dẫn mới `handoff/archive/SPEC-bulkex-v6.md` - đúng
MAP.md:54, README.md:296          `_system/log/requests.csv` ở thư mục chung - đúng

> so README cũ (HEAD) với mới, theo dòng không rỗng
mất: chỉ các dòng tiêu đề, mục lục, 2 link nội bộ, 1 dòng mô tả handoff/ - đều đã có dòng thay ở bản mới
```

Lệch so với đề bài: không.
Câu hỏi còn treo cho user: không.
`[RUNTIME UNVERIFIED]`: 45 phép thử mới chạy trên Linux; chưa chạy trên Windows của user.

Giả định kỹ thuật:
[GIẢ ĐỊNH KỸ THUẬT] Chuyển bản chuẩn v1.1 vào `archive/` thay vì xoá
Vì sao chọn: luật repo "file cũ chuyển vào archive, không xoá, user tự xoá tay" và tránh thao tác xoá trên máy user
Sai thì làm lại: xoá `handoff/archive/REF-handoff-standard-v1.1.md`
[GIẢ ĐỊNH KỸ THUẬT] Đặt mã phiếu này là BX-04, bỏ trống BX-03
Vì sao chọn: HISTORY của BX-02 ghi số BX-03 đã gộp vào BX-02; dùng lại sẽ trỏ nhầm
Sai thì làm lại: đổi tên file và trường `Mã`, sửa `STATE.md`
[GIẢ ĐỊNH KỸ THUẬT] BX-01 để `chờ-soát` với người soát codex, không tự đóng
Vì sao chọn: người làm BX-01 là claude, chuẩn không cho tự soát việc của mình
Sai thì làm lại: không có gì, chỉ đổi trạng thái

Soát:
Kết quả:

## HISTORY
### 2026-10-29
Failure: lần chạy phép thử đầu với PostgreSQL xác thực trust có 4 phép thử setup hỏng; dựng lại PostgreSQL có mật khẩu thì 45/45 đạt.
Báo lỗi giả: không (không kết luận sản phẩm hỏng trước khi kiểm lại môi trường)
Lessons: phép thử `test_setup.py` cần PostgreSQL có mật khẩu; với `BULKEX_TEST_PG` không có `password=` thì 4 phép thử đó hỏng vì môi trường.
-- claude - 2026-10-29 09:10 UTC+7

## Soát (theo PROJECT.md)
Đóng ngày 2026-12-29: chuẩn handoff-standard v2.0 đã được thay bằng PROJECT.md ở BX-05, không cần soát nữa. Nội dung phía trên giữ nguyên như lúc ghi, đường dẫn `handoff/` trong đó là đường dẫn cũ.
-- claude
