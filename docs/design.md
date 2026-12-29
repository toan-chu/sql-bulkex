# Thiết kế SQL BulkEx v7.2

## Mục tiêu và phạm vi
Người không biết SQL tự lấy dữ liệu tờ khai xuất nhập khẩu từ PostgreSQL nằm trên một máy Windows ở Hà Nội. Không có server: thư mục OneDrive dùng chung vừa là giao diện vừa là đường vận chuyển.

Ngoài phạm vi: mở database ra internet, phân quyền theo từng người, bước duyệt của admin.

## Các phần

| Phần | File | Việc |
|---|---|---|
| Trang người dùng | `app/web/BulkEx.html`, `Help.html` | đọc danh mục, ghép yêu cầu, ghi vào `input/`, hiện kết quả |
| Runner | `app/bulkex/runner.py` | mỗi 2 phút: quét bảng, đọc yêu cầu, ghi kết quả và trạng thái |
| Quét bảng | `scan.py`, `app/datasets.yaml` | nhận bảng Export / Import theo bộ cột, đọc năm-tháng trong tên bảng |
| Danh mục | `catalog.py`, `app/labels.yaml` | danh sách trường, tên Anh / Việt, giá trị gợi ý |
| Dựng SQL | `query.py` | kiểm yêu cầu theo danh mục rồi dựng SQL có tham số |
| OneDrive | `onedrive.py` | ghim `input/` và `_system/` trên máy, `output/` chỉ giữ trên mây |
| Thư mục chung | `workspace.py` | nhận ra thư mục chung sau khi bị đổi tên hoặc chuyển chỗ, sửa lại cấu hình |
| Trình cài đặt | `CAI-DAT.bat`, `setup.py` | đăng nhập, quét, chọn thư mục chung, cài lịch chạy nền |

## Luồng dữ liệu

```text
BulkEx.html ── input/<yêu cầu>.json ──▶ runner ── SQL chỉ đọc ──▶ PostgreSQL
     ▲                                    │
     ├── _system/catalog.js ◀─────────────┤  trường, kiểu, giá trị gợi ý, các tháng có dữ liệu
     ├── _system/status.js  ◀─────────────┤  đang chờ / đang chạy / xong / lỗi
     └── output/<file>.xlsx|csv ◀─────────┘
```

Trang đọc hai file `.js` bằng thẻ `<script>` nên chạy được khi mở bằng nháy đúp. Trình duyệt không cho ghi thẳng vào `input/` thì trang tải file về để người dùng tự kéo vào.

## Giao diện giữa các phần

**Yêu cầu** (`input/*.json`, `schema: bulkex-request/1`): `id` · `requester` · `name` · `action` (count | export) · `description` · `parts[]`, mỗi phần một bảng:
- `dataset`: export | import
- `period`: `{months: [YYYY-MM]}`
- `filter`: cây nhóm `{match: all|any, items: [{field, op, values} | nhóm con]}`
- `output`: `{rows: {columns, sort, distinct} | null, summary: {group_by, measures, top} | null}`

**Trạng thái** (`_system/status.json`, `schema: bulkex-status/2`): chỉ nhớ việc đang chạy hoặc đang chờ. Việc đã xong đọc thẳng từ `_system/done` và `_system/failed`, kết quả nằm trong khoá `_result` của từng file.

**Danh mục** (`_system/catalog.js`, `schema: bulkex-catalog/1`): không chứa tên database, schema hay bảng.

**Cấu hình riêng máy** (`config/`): `connection.yaml`, `.password`, `bulkex.yaml` (thư mục chung, mã nhận dạng `workspace_id` và các ngưỡng), `values.json`, `runner.lock` (khoá một lượt chạy, hệ điều hành tự nhả khi tiến trình chết), `PROBLEM.txt` (chỉ có khi không tìm thấy thư mục chung).

**Dấu của thư mục chung**: `_system/bulkex-<mã 12 ký tự>.id`. Đầu mỗi lượt, runner kiểm thư mục đang lưu có đúng dấu không:
1. Đúng thì chạy.
2. Mất thì tìm dấu trong mọi thư mục OneDrive đồng bộ về máy; thấy đúng một thì sửa `bulkex.yaml` rồi chạy tiếp, ghi vào log.
3. Không thấy, hoặc thấy nhiều bản cùng dấu, thì ghi `PROBLEM.txt`, dừng lượt đó và thử lại sau 2 phút.

Cấu hình của bản cũ chưa có mã: thư mục đang lưu đã từng trả yêu cầu thì giữ; còn trống hoặc mất thì lấy thư mục duy nhất có lịch sử yêu cầu. Runner không bao giờ tạo thư mục chung; chỉ trình cài đặt được tạo.

**Trình cài đặt** không chạy yêu cầu đang chờ, chỉ chuẩn bị trang rồi để lịch chạy nền làm.

**Nhật ký**: `_system/log/bulkex.log` và `_system/log/requests.csv` trong thư mục chung.

## Mở trang trên cổng web nội bộ
Hướng đã chốt ngày 2026-12-29: người dùng mở trang ngay trên cổng web thay vì mở `BulkEx.html` trong thư mục. Runner và cấu trúc thư mục chung giữ nguyên; phần trên web do repo của cổng làm. Trang web chỉ cần bốn việc với thư mục chung:

| Việc | File | Cần biết |
|---|---|---|
| Đọc danh mục | `_system/catalog.js` | nội dung là `window.BULKEX_CATALOG = {…};` sau một dòng chú thích: cắt lấy phần `{…}` rồi đọc như JSON, không chạy như mã |
| Đọc trạng thái | `_system/status.js` | tương tự, biến `BULKEX_STATUS`. File chỉ ghi lại khi có thay đổi, nên `updated_at` cũ không có nghĩa là runner đã dừng |
| Gửi yêu cầu | `input/<id>.json` | theo `bulkex-request/1` ở trên, tên file trùng `id`. Bắt buộc có `requester` và `name`. `id` theo mẫu `YYYYMMDD-HHMMSS-<người>-<tên>`, chỉ chữ không dấu, số và gạch ngang |
| Mở kết quả | `output/<file>` | tên file nằm trong `files` của từng yêu cầu ở trạng thái `done` |

- Cổng chọn thư mục chung ở trang cấu hình của nó. Nên lưu mã thư mục (item ID) của SharePoint thay vì đường dẫn, vì thư mục đã từng bị đổi tên. Thư mục đúng là thư mục có `_system/bulkex-….id` (có sau khi runner 7.2 chạy lượt đầu).
- Runner không đọc cấu hình của cổng: nó tự tìm thư mục theo dấu. Hai bên phải trỏ cùng một thư mục.
- Người dùng cần quyền ghi vào `input/` và quyền đọc phần còn lại.
- Trạng thái "đã gửi, đang chờ" là do trang tự nhớ; runner chỉ ghi `running`, `waiting`, `done`, `failed`.
- `BulkEx.html` trong thư mục vẫn chạy được, dùng làm bản dự phòng khi chuyển.

## Giới hạn an toàn
Kết nối chỉ đọc; mỗi câu SQL dừng sau 15 phút; trên 3 triệu dòng ra CSV, trên 10 triệu dòng thì từ chối; ổ còn dưới 5 GB thì không xuất file.

## Phép thử nghiệm thu
- Lọc theo mã HS, công ty, nước rồi nhận đúng các dòng đó trong `output/`: `tests/v7/test_runner_pg.py`.
- Cài đặt trọn vòng, chỉ hỏi mật khẩu khi không có cái nào dùng được: `tests/v7/test_setup.py`.
- Thư mục chung bị đổi tên, chuyển chỗ, mất, có hai bản; khoá nhả khi tiến trình bị tắt: `tests/v7/test_workspace.py`.
- Trên máy Hà Nội: gửi một yêu cầu từ trang, trong khoảng 5 phút thấy chữ xanh **ready** và mở được file.
