# Nhận ra thư mục chung bằng file dấu

**Bối cảnh.** Runner lưu đường dẫn tuyệt đối. Khi thư mục trên SharePoint bị đổi tên, OneDrive đổi tên theo trên máy, còn runner tạo lại đường dẫn cũ thành thư mục trống rồi chạy tiếp ở đó. Yêu cầu của người dùng nằm ở thư mục thật nên không ai trả lời.

**Quyết định.** Đặt trong `_system` một file dấu có mã riêng ở ngay tên file, lưu mã đó trong cấu hình. Mất đường dẫn thì tìm dấu trong các thư mục OneDrive đang đồng bộ. Không chắc thì dừng và báo, không đoán.

**Đã loại.**
- Tìm theo tên "BulkEx": chính thư mục này cũng có thể bị đổi tên, và bản trống trùng tên.
- Hỏi SharePoint qua Microsoft Graph theo mã thư mục: phải đăng nhập, cấp quyền và giữ khoá trên máy Hà Nội.
- Ghi mã trong nội dung file: OneDrive có thể chưa tải nội dung về, đọc sẽ lỗi; tên file thì luôn thấy.
