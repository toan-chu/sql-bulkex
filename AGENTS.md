# SQL BulkEx

SQL BulkEx cho nhân viên không biết SQL lấy dữ liệu tờ khai xuất nhập khẩu từ một PostgreSQL nằm trên một máy Windows ở Hà Nội. Người dùng mở `BulkEx.html`, chọn điều kiện và gửi yêu cầu qua một thư mục OneDrive dùng chung; runner chạy nền trên máy Hà Nội dựng câu SQL an toàn có tham số và ghi file kết quả về lại thư mục đó.

Trước khi làm bất cứ việc gì trong repo:

1. Đọc `handoff/RULES.md` và `handoff/STATE.md`.
2. Mở đúng một phiếu của việc mình làm trong `handoff/`.
3. Chỉ đọc `handoff/MAP.md` khi việc đụng tới kiến trúc.

Lệnh kiểm: `python -B -m pytest -q` (phép thử PostgreSQL cần biến `BULKEX_TEST_PG`, xem `handoff/RULES.md`).
