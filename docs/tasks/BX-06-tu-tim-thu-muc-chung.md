# BX-06 — Tự tìm lại thư mục chung, sửa cài đặt đứng ở bước 4

Người làm: Claude · Nhánh: `BX-06-tu-tim-thu-muc-chung` (nối từ BX-05) · 2026-12-29

## Đề bài
Kỳ vọng của người dùng: "Bên máy trạm chạy đang có lỗi, tôi cần cải tiến phiên bản này để tự detect lỗi và fix lại đường dẫn bên đó (do [quản lý thư mục] thay đổi tên folder trên sharepoint). Nãy chạy lại Cai Dat.bat thì nó ngừng ở bước 4"

Ngoài phạm vi: trang `BulkEx.html`, cách dựng SQL, tốc độ của yêu cầu nặng.

## Nguyên nhân (đọc từ log thật ngày 25 và 29/12)
1. **Đường dẫn**: thư mục chung bị đổi tên tối 25/12. Runner tạo lại đường dẫn cũ (`mkdir(parents=True)`) và chạy trên bản trống; SharePoint có thêm hai thư mục BulkEx trống, tạo lúc 22:27 và 22:39.
2. **Đứng ở bước 4**: bước này chạy luôn mọi yêu cầu đang chờ mà không báo gì. Lúc 09:22 nó bắt đầu một yêu cầu nặng (19 tháng, 19 nhóm mã HS).
3. **Khoá kẹt**: khoá là một file trong thư mục chung, tạo lúc 09:13, không được xoá. Từ 09:20 mọi lượt chạy nền đều "skipped"; bản cũ chờ đủ 3 giờ mới bỏ qua khoá này.
4. **Chạy trùng**: trình cài đặt không dùng khoá nên một yêu cầu bị làm hai lần, 09:13 và 09:15.

Chưa rõ vì sao lượt chạy giữ khoá lúc 09:13 biến mất; log không ghi gì.

## Phép thử
- Đổi tên hoặc chuyển thư mục chung, hoặc thư mục cha: trong 2 phút runner chạy tiếp ở chỗ mới, đường dẫn cũ không mọc lại.
- Không tìm thấy, hoặc có hai bản: không tạo thư mục nào, có `config/PROBLEM.txt`.
- Chạy `CAI-DAT.bat` khi có yêu cầu nặng đang chờ: bước 4 không chạy yêu cầu đó, báo số yêu cầu đang chờ rồi sang bước 5.
- Tắt ngang một lượt đang chạy: lượt sau chạy được ngay.

## Việc cần làm
- [x] Phép thử tái hiện từng lỗi
- [x] `workspace.py`, khoá mới, bước 4 mới
- [x] Chạy trọn vòng trên Windows bằng lệnh thật
- [ ] Chạy trên máy Hà Nội

## Báo cáo
Windows 11, Python 3.14, PostgreSQL 18:

```text
tests/v7/test_workspace.py    10 passed
tests/v7/test_runner_pg.py    40 passed
tests/v7/test_setup.py         7 passed
ruff check .                  All checks passed!
```

- Làm hỏng thử ba chỗ (bỏ chặn tạo thư mục, bỏ kiểm lịch sử, cho bước 4 chạy yêu cầu): mỗi chỗ đều làm đỏ đúng phép thử của nó.
- Chạy `python app/bulkex once` như lịch chạy nền: có khoá cũ còn kẹt vẫn chạy; đổi tên hai cấp thư mục thì yêu cầu được trả ở chỗ mới; mất thư mục thì dừng và báo; thư mục trở lại dưới tên khác thì tự chạy tiếp.
- Cho hàm dò chạy chỉ đọc trên thư mục SharePoint thật: thấy ba thư mục BulkEx, chọn đúng thư mục có 175 yêu cầu đã làm, dưới 0,1 giây.
- Sửa phép thử cài đặt trọn vòng vốn chỉ đạt trên Linux.

Giả định kỹ thuật:
- Quyết định: khoá nằm trong `config/` của máy chạy. Vì sao: chỉ một máy chạy runner, và hệ điều hành tự nhả khoá khi tiến trình chết. Sai thì phải làm lại: nếu có hai máy cùng phục vụ một thư mục thì cần khoá chung.

## Soát
CHƯA ĐO ĐƯỢC trên máy Hà Nội: chưa có OneDrive thật đổi tên giữa chừng, chưa chạy `CAI-DAT.bat` và Task Scheduler ở đó.
