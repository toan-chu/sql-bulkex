# SQL BulkEx

> Cho nhân viên không biết SQL lấy dữ liệu tờ khai xuất nhập khẩu từ PostgreSQL trên một máy Windows ở Hà Nội, qua một trang web và một thư mục OneDrive dùng chung.

## Lệnh
- Cài đặt để sửa code: `python -m pip install -r requirements.txt -r requirements-dev.txt`, rồi `pre-commit install` (quét bí mật trước mỗi commit)
- Cài lên máy có database: nháy đúp `CAI-DAT.bat`
- Chạy một lượt: `python app/bulkex once` · xem bảng nào được nhận: `python app/bulkex scan`
- Test toàn bộ: `python -B -m pytest -q` · test một file: `python -B -m pytest -q tests/v7/test_setup.py`
  - Cần biến `BULKEX_TEST_PG`, ví dụ `host=localhost user=postgres password=secret port=5432`. Thiếu biến này thì phép thử PostgreSQL bị bỏ qua: "skipped" không phải là đạt. PostgreSQL phải có mật khẩu.
- Lint: `python -m ruff check .` (code chưa có kiểu đầy đủ nên chưa đặt bước kiểm kiểu)

## Tài liệu của dự án
- `docs/design.md`: thiết kế đã chốt — mục tiêu, phạm vi, kiến trúc, luồng dữ liệu, giao diện giữa các phần, phép thử nghiệm thu. Đổi kiến trúc thì sửa file này trước khi sửa code; chỉ mô tả hiện trạng, lý do nằm ở `docs/decisions/`.
- `docs/decisions/`: mỗi quyết định kiến trúc một file ngắn — bối cảnh, quyết định, phương án đã loại và vì sao.
- `docs/tasks/`: mỗi phần việc một file, đặt tên `<MÃ>-<số>-<tên-ngắn>.md`; xong thì chuyển vào `docs/tasks/done/`.
- `docs/progress.md`: tối đa 60 dòng, ghi đè mỗi lần kết phiên — đang mở việc gì, ai làm, trạng thái; vừa xong gì; đang chờ người dùng gì; bẫy đã biết.
- `docs/shots/`: ảnh chụp khi chạy thử, làm bằng chứng; ảnh không còn phần việc nào trỏ tới thì xoá.

## Đọc gì khi bắt đầu
- Luôn đọc file này và `docs/progress.md`; việc của mình thì đọc đúng file phần việc đó.
- Chỉ đọc `docs/design.md` khi việc đụng kiến trúc hoặc giao diện giữa các phần; chỉ mở phần việc cũ khi phần việc hiện tại trỏ tới nó. Không quét cả `docs/`.

## Phần việc
- File phần việc gồm: **Đề bài** (kỳ vọng của người dùng chép nguyên lời, mục tiêu 1–3 câu, ngoài phạm vi, giao diện được dùng) · **Phép thử** (ai bấm gì, thấy gì, trong bao lâu, điều gì không được xảy ra; chỉ ghi thứ thấy được hoặc đo được) · **Việc cần làm** (ô đánh dấu) · **Báo cáo** (đã đổi gì, lệnh và kết quả dán nguyên, lệch so với đề bài, giả định kỹ thuật) · **Soát** (kết quả: ĐẠT, HỎNG hoặc CHƯA ĐO ĐƯỢC, kèm lý do).
- Phần việc tự đủ: đọc một file là hiểu việc, không phải lần ngược chuỗi.
- Mỗi phần việc một agent làm, trên một nhánh riêng; không sửa file thuộc phần việc đang mở của agent khác, cần đụng thì báo agent điều phối.
- Ai ghi phần người đó: không sửa mục đã ghi của bên kia; bất đồng thì ghi thêm ở mục Soát.
- Giả định kỹ thuật mà sai thì tốn công làm lại: ghi ba dòng — quyết định gì · vì sao chọn · sai thì phải làm lại gì.
- Soát HỎNG thì người làm sửa thêm một vòng; HỎNG lần hai thì dừng, đưa người dùng đúng hai phương án bằng lời thường, kèm hậu quả và một khuyến nghị. CHƯA ĐO ĐƯỢC thì sửa phép thử trước, không sửa sản phẩm.
- Phép thử phải biết đỏ: làm hỏng thử một chỗ để chắc nó báo lỗi.

## Git và pull request
- Luật phải đúng mọi lần thì giao cho máy giữ, không trông vào agent nhớ: dựng ngay khi tạo dự án một CI chạy test và lint cho mọi pull request, một bước quét bí mật trước khi commit, và nhờ người giữ quyền repo khoá nhánh chính chỉ nhận merge qua pull request đã xanh.
- Không push thẳng lên nhánh chính. Mỗi phần việc một nhánh tên `<MÃ>-<số>-<tên-ngắn>`, xong thì push nhánh và mở pull request.
- Pull request ghi: phần việc nào, đã đổi gì, lệnh test và kết quả, ảnh chụp nếu có giao diện, rủi ro còn lại. Test tự động của repo phải xanh trước khi xin duyệt; người có quyền trên repo duyệt và merge.
- Trước khi làm, kéo nhánh chính mới nhất về; trùng sửa với người khác thì báo, không ghi đè thay đổi của họ.
- Không commit mật khẩu, khoá, token hay file cấu hình chứa chúng: bí mật nằm trong `.env` (đã có trong `.gitignore`), repo chỉ giữ `.env.example`. Lỡ đẩy bí mật lên thì báo ngay để đổi khoá; xoá file sau đó không đủ vì lịch sử git vẫn giữ.

## Bằng chứng
- Thứ thấy trên màn hình chỉ kết luận được khi đã chạy bản thật và có ảnh trong `docs/shots/`.
- Kết quả lệnh (test đạt hay hỏng, file lành hay hỏng, mã hoá ký tự) chỉ bên đã chạy lệnh trên chính máy đó mới kết luận được, kèm lệnh và kết quả.
- Đọc file qua lớp trung gian (thư mục đồng bộ, máy ảo, bản sao) thì ghi "chưa kiểm trên máy thật" cho tới khi có lệnh chạy trên máy thật.
- Hai bên bất đồng thì bằng chứng thắng lập luận.

## Quy ước riêng của dự án
- Mọi câu SQL dựng bằng `psycopg2.sql`: tên bảng, tên cột qua `Identifier`, giá trị qua tham số. Không ghép chuỗi SQL từ nội dung người dùng gửi lên.
- Tên trường và phép so sánh trong yêu cầu phải nằm trong danh mục đã quét; ngoài danh mục thì từ chối.
- Trang và file trong thư mục chung không bao giờ chứa tên database, schema hay bảng, trừ `_system/tables.json` và log dành cho admin.
- Runner chạy nền không có cửa sổ nên không được hỏi gì bằng bàn phím: thiếu mật khẩu thì ghi log rồi thoát.
- Đọc `.password` và file YAML bằng `utf-8-sig`, vì PowerShell có thể ghi thêm ký tự BOM ở đầu file.
- `config/` là cấu hình riêng từng máy (thay cho `.env`), không commit gì trong đó trừ `config/connection.example.yaml`.
- Runner chạy trên máy ở Hà Nội; Task Scheduler, `CAI-DAT.bat` và OneDrive chỉ kết luận được trên máy Windows thật.
- `output/` chỉ giữ trên mây, `input/` và `_system/` luôn giữ trên máy. Không ghim cả thư mục chung: đã từng làm đầy ổ máy Hà Nội.
- Runner không được tạo thư mục chung, không dùng `mkdir(parents=True)` bên trong nó: đường dẫn cũ mà bị tạo lại thì OneDrive đẩy một bản trống lên cho mọi người.
- `app/web/BulkEx.html` là bản gốc; bản trong thư mục chung do runner chép ra, sửa ở đó sẽ bị ghi đè.
- Đổi tên trường trong `app/labels.yaml` thì sửa luôn bảng tra trong `README.md`.

## Chuẩn README
- Áp cho README của mọi repo và mọi dự án trên máy, kể cả dự án chưa đưa lên git.
- Đoạn đầu phải để người không biết code hiểu công cụ làm gì và họ được lợi gì; chi tiết kỹ thuật xuống dưới.

```
# <Tên dự án> v<phiên bản>

[huy hiệu shields.io: license · ngôn ngữ + phiên bản · hạ tầng chính · nền tảng · số phép thử đã đạt]

> **Một câu: công cụ này làm gì, cho ai.**
> Một dòng luồng: ai đưa gì vào -> công cụ làm gì -> kết quả xuất hiện ở đâu.

## 🎯 Ai làm gì
## 🔄 Luồng chạy
## 🚀 Cài đặt
## 📋 Dùng thế nào
## ❓ Hỏng thì làm gì
```

- Tiêu đề mục có emoji dẫn đầu để quét nhanh bằng mắt.
- **Ai làm gì**: bảng ba cột Vai trò, Việc, Cần biết code?; cột cuối trả lời thẳng Có hoặc Không.
- **Luồng chạy**: sơ đồ ASCII trong khối mã, không dùng ảnh, vì ảnh gãy khi đổi chỗ.
- Huy hiệu chỉ ghi thứ kiểm được: số phép thử đã đạt là con số thật, không phải trang trí.
- Huy hiệu số phép thử cập nhật trong cùng lần chạy phép thử; lệnh và kết quả dán vào Báo cáo của phần việc đó.
- Agent tự viết hoặc cập nhật README theo chuẩn này khi dựng dự án và khi xong một phần việc làm đổi cách dùng, phiên bản hoặc số phép thử; không chờ được yêu cầu.

## Ngôn ngữ
- Tài liệu dự án, README và phần việc viết tiếng Việt có dấu; tên file, lệnh, mã và đường dẫn giữ nguyên.
- Tên mục, trạng thái (ĐẠT, HỎNG, CHƯA ĐO ĐƯỢC) viết đúng từng chữ như file này, vì nhiều agent cùng ghi vào một file.
