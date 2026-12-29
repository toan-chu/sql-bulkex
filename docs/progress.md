# Đang tới đâu

Cập nhật 2026-12-29, Claude.

## Đang mở
- BX-06 (Claude): tự tìm lại thư mục chung, sửa lỗi cài đặt đứng ở bước 4 (`docs/tasks/BX-06-tu-tim-thu-muc-chung.md`). Code xong, 57/57 phép thử đạt trên Windows; chờ chạy trên máy Hà Nội.
- Đưa trang lên cổng web nội bộ: làm ở repo của cổng, theo mục "Mở trang trên cổng web nội bộ" trong `docs/design.md`. Repo này giữ runner.

## Vừa xong
- BX-05: đưa repo về chuẩn PROJECT.md (`docs/tasks/done/BX-05-chuan-project-md.md`).

## Chờ người dùng
- Pull và chạy lại `CAI-DAT.bat` trên máy Hà Nội.
- Xoá hai thư mục BulkEx trống trên SharePoint mà bản cũ đã tạo ngày 2026-12-25.
- Từ 2025-01 đến 2025-09 có tháng tồn tại cả bảng `vietnam_*` lẫn `vn_*`; runner đang lấy `vietnam_*`. Đúng chưa?
- Tên tiếng Việt trong `app/labels.yaml` do Claude viết từ tên cột, cần rà, nhất là nhóm thuế và vận đơn.
- Khoá nhánh `master` trên GitHub, chỉ nhận merge qua pull request đã xanh.

## Bẫy đã biết
- Thiếu `BULKEX_TEST_PG` thì phép thử PostgreSQL bị bỏ qua mà pytest vẫn báo xanh.
- Mẫu yêu cầu (presets) lưu trong trình duyệt từng người; xoá dữ liệu trình duyệt là mất, trừ khi đã Back up.
- `ma_nuoc` là nước bên kia giao dịch, khác nghĩa giữa Export và Import. Nghĩa này suy từ dữ liệu, chưa đối chiếu tài liệu hải quan.
- Repo đang công khai trên GitHub: không ghi tên người, tên khách hay đường dẫn SharePoint vào tài liệu và commit.
