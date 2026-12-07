Cập nhật: 2026-10-29 09:20 UTC+7 - bởi claude

## Việc đang mở
BX-01 - người làm claude - chờ-soát - vòng 1/2
BX-02 - người làm claude - đang-làm - vòng 1/2
BX-04 - người làm claude - chờ-soát - vòng 1/2

## Hôm qua
- 2026-10-21: BX-02 chạy thật ở máy Hà Nội; vòng góp ý 15–18 xong (cảnh báo bộ lọc `any`, cảnh báo bảng không có bộ lọc, Copy tự đổi vai người xuất/nhập khẩu, README và `Help.html` viết lại). 45 phép thử.
- 2026-10-29: BX-04 đưa repo lên handoff-standard v2.0. 45/45 phép thử đạt trên PostgreSQL 16 trong môi trường Linux của claude; chưa chạy trên Windows.

## Vừa đóng
(chưa có)

## Đang treo, cần user
- BX-02: chạy thử trên máy của user theo kịch bản test trong phiếu (cài bằng nháy đúp, lấy vài mã HS và vài mặt hàng).
- BX-02: 2025-01..09 có cả bảng `vietnam_export` và `vn_export`, runner đang lấy `vietnam_*` - xác nhận đúng chưa.
- BX-02: tên tiếng Việt trong `app/labels.yaml` do claude viết từ tên cột - cần rà, nhất là nhóm thuế và vận đơn.

## Bẫy đã biết
- Thiếu biến `BULKEX_TEST_PG` thì cả 45 phép thử bị bỏ qua và pytest vẫn báo xanh: "45 skipped" không phải "đạt".
- Truy vấn bị dừng sau 15 phút (`query_timeout_minutes`); Task Scheduler dùng `IgnoreNew` nên một lượt treo chặn mọi lượt sau.
- Presets lưu trong trình duyệt của từng người (trang mở bằng `file://`); xoá dữ liệu trình duyệt là mất, chỉ còn Back up / Restore. `[RUNTIME UNVERIFIED]` trên Chrome/Edge Windows.
- `ma_nuoc` là nước bên kia giao dịch, khác nghĩa giữa Export và Import; nghĩa này suy từ dữ liệu, chưa đối chiếu tài liệu hải quan.

## Báo lỗi giả
Tháng này: 0
