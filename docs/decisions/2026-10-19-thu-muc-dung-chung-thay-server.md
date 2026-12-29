# Thư mục OneDrive dùng chung thay cho server

**Bối cảnh.** Database nằm trên một máy Windows, người dùng ở nhiều nơi và không biết SQL. Bản v6 nhận yêu cầu bằng file Excel dạng lưới, khó điền.

**Quyết định.** v7 dùng một trang HTML mở bằng nháy đúp, trao đổi với runner qua file trong thư mục OneDrive. Bảng được nhận theo bộ cột, không theo tên.

**Đã loại.** Web server hoặc mở database ra internet: phải lo bảo mật và người vận hành. Giữ Excel của v6: không ghép được điều kiện và / hoặc. Khai tên bảng bằng tay: mỗi máy đặt tên một kiểu, thêm tháng mới lại phải sửa.
