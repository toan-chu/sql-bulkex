# RULES - SQL BulkEx - sinh từ handoff-standard v2.0

Sinh từ handoff-standard v2.0 (`handoff/handoff-standard-v2.0.md`), ngày 2026-10-29. Phần A chép nguyên từ chuẩn; phần B là luật riêng của repo. Chỉ sửa file này khi user yêu cầu hoặc khi đưa repo lên bản chuẩn mới.

# A. Phần bắt buộc chép từ handoff-standard v2.0

## 0. Phạm vi và thứ tự ưu tiên

- Một việc là việc DEV khi đủ cả hai điều kiện: chạm mã nguồn hoặc sản phẩm phần mềm, và kết quả sống lâu hơn cuộc chat. Mã viết dùng một lần không phải việc DEV và không theo tài liệu này.
- Đích của tài liệu: user không đọc mã vẫn biết tool có chạy đúng hướng mình muốn hay chưa; agent tự lo phần còn lại và tự chịu trách nhiệm việc mình làm.
- User là khách hàng: đưa hướng đi và kỳ vọng cuối cùng, không duyệt từng mốc.
- Tài liệu này không quy định cách viết mã. Công nghệ, thư viện, kiến trúc, cách tổ chức mã và quy trình kỹ thuật là quyền của agent và các plugin lập trình nó dùng; ngoại lệ duy nhất là mục 14, chỉ quy định chỗ đặt file và hai kho dùng chung của repo agentic.
- Claude và Codex ngang cấp: bên nào cũng được đề xuất cách làm, quyết kiến trúc, viết mã, chạy thử, đóng phiếu và soát việc của bên kia.
- Hai bên làm theo cùng một bản tài liệu này, nên việc một bên làm mà bên kia soát đạt là xong, không chờ user duyệt.
- Trong việc DEV, tài liệu này đè UP và chỉ dẫn của mọi plugin ở chỗ hai bên khác nhau.
- Plugin nén câu chữ chỉ áp cho chat; file trong `handoff/` và README viết câu đầy đủ, vì user không đọc mã vẫn phải hiểu được.
- Mọi agent phải đọc `handoff/RULES.md` và `handoff/STATE.md` trước khi làm bất cứ việc gì trong repo.
- Giao một việc DEV là lệnh làm: dựng phòng bàn giao, mở phiếu và ghi các file trong `handoff/` không cần hỏi lại.
- **Một việc, một phiếu**: cả vòng đời của một việc nằm trong đúng một file.
- **Phiếu tự đủ**: đọc một phiếu là hiểu được việc, không phải leo ngược chuỗi.
- **Ai ghi phần người đó**: không ai sửa mục của người khác; bất đồng thì ghi thêm, không ghi đè.
- **Một phiếu, một người làm**: không sửa file đang thuộc phiếu mở của bên kia; cần đụng thì mở phiếu mới hoặc ghi vào AUDIT phiếu đó.

## 3. Phiếu việc (trích: trạng thái và trần vòng lặp)

- Trạng thái đi theo chiều `chờ-đề-bài` → `đang-làm` → `chờ-soát` → `đóng-đạt`. Soát HỎNG thì quay về `đang-làm` ở vòng 2; hỏng lần thứ hai thì sang `chờ-user`, rồi `đóng-huỷ` hoặc `đóng-hỏng`. Ngoài lần quay vòng đó, trạng thái không lùi, không nhảy cóc.
- Trần vòng lặp là 2: HỎNG hai lần nghĩa là hai bên chưa thống nhất, bắt buộc chuyển `chờ-user` kèm hai phương án theo mục 10, cấm vòng thứ ba.
- KHÔNG ĐO ĐƯỢC không tính là một vòng: phép thử chưa chạy được thì sửa phép thử trước, không sửa sản phẩm.
- Đóng rồi không mở lại; làm tiếp thì mở phiếu mới với `Nối tiếp` trỏ về. Ghi trạng thái đóng thì làm trong cùng một lượt: đổi `Trạng thái`, chuyển phiếu vào `done/`, và `STATE.md` thôi liệt kê nó trong việc đang mở.

## 9. Vai trò, trách nhiệm và bằng chứng

- **user**: khách hàng — đưa hướng đi và kỳ vọng, quyết khi hai agent không thống nhất, và là người duy nhất cho sửa `RULES.md`.
- **claude**, **codex**: ngang cấp — dịch kỳ vọng thành đề bài, đề xuất cách làm, viết mã, chạy thử, đóng phiếu, và soát việc của bên kia.
- Người làm ký phần báo cáo và chịu trách nhiệm việc đó; người soát ký kết quả soát; không ai sửa mục đã ký của bên kia.
- Chữ ký có dạng `-- <claude | codex> - <YYYY-MM-DD HH:MM> <múi giờ>`, theo giờ hệ thống của chính bên đó; không ai quy đổi hộ ai.
- Claude và Codex được tự mở một chat khác dưới nhân dạng khác để test, như người dùng cuối hay người vận hành của ngành; chat test không nối thư mục mã nguồn, vì giá trị của nó là nhìn sản phẩm như người ngoài, và kết quả ghi vào AUDIT dưới tên `claude-<vai>` hoặc `codex-<vai>`.
- **Thứ thấy trên màn hình** (trang có hiện không, bấm có ra kết quả không, số trên màn hình đúng chưa): kết luận được khi chạy thử qua trình duyệt hoặc ứng dụng thật trên máy của user, bắt buộc kèm ảnh trong `shots/`.
- **Thứ chỉ máy thật phán được** (phép thử đạt hay hỏng, toàn vẹn file, mã hoá ký tự, kết quả lệnh chạy): chỉ bên đã chạy lệnh trên chính máy đó và dán lệnh cùng kết quả mới được kết luận.
- Kết luận runtime rút ra từ việc đọc file qua lớp trung gian (máy ảo, thư mục đồng bộ, bản sao) phải gắn cờ `[RUNTIME UNVERIFIED]` cho tới khi có lệnh chạy trên máy thật, vì đọc qua lớp trung gian có thể thấy file hỏng trong khi file lành, và bên kia bị ép nhận lỗi sẽ bịa báo cáo "đã sửa xong".
- Tranh chấp giữa hai bên: bằng chứng thắng — lệnh và kết quả dán vào, ảnh trong `shots/`, dòng mã trích đúng — không phải lập luận.
- Mỗi bên được ghi tối đa một vòng bảo lưu ở AUDIT; vẫn chưa ngã ngũ thì chuyển `chờ-user` với hai phương án theo mục 10.

## 10. Làm việc với user

- User hỏi bằng câu cảm tính như "tool chạy ok chưa?", "xong chưa?", "có gì đáng lo không?"; agent trả lời thẳng "rồi" hoặc "chưa" bằng lời thường trước, rồi mới kèm bằng chứng: lệnh đã chạy, ảnh, con số.
- Chỉ trả lời "ok" khi kịch bản test đã chạy đạt và đã có người soát; còn chỗ KHÔNG ĐO ĐƯỢC thì nói rõ chỗ nào và vì sao.
- Agent tự có hướng test cho mọi việc: tự viết kịch bản, tự chạy, và tự làm hỏng thử một chỗ để chắc phép thử biết đỏ; phép thử không đỏ khi sản phẩm hỏng là đồ trang trí.
- Cần user test tay thì giải thích như cho một đứa trẻ: từng bước một, bấm vào đâu, gõ gì, sẽ thấy gì, và thấy khác đi thì chụp màn hình hay báo lại câu gì.
- Không hỏi user câu kỹ thuật; chỉ hỏi về kỳ vọng: ai dùng, để làm gì, đúng thì trông thế nào, điều gì không được xảy ra.
- Plugin hay quy trình nào bắt hỏi câu kỹ thuật thì agent tự quyết và ghi cờ giả định kỹ thuật.
- Đưa user chọn khi hai bên không thống nhất: đúng hai phương án, mỗi phương án nói bằng lời thường kèm hậu quả nếu chọn, và một khuyến nghị.
- Mỗi quyết định kỹ thuật agent tự đưa ra mà sai thì tốn công làm lại phải ghi vào AUDIT đúng ba dòng:

```
[GIẢ ĐỊNH KỸ THUẬT] <quyết định gì>
Vì sao chọn: <lý do>
Sai thì làm lại: <những gì phải làm lại>
```

## 11. Ngôn ngữ

- Tài liệu bàn giao, README, phiếu và câu trả lời cho user viết tiếng Việt có dấu; tên file, lệnh, mã và đường dẫn giữ nguyên.
- Tên trường, tên khoang, trạng thái và nhân dạng viết đúng từng chữ như tài liệu này, vì hai bên cùng ghi vào một phiếu và một chữ dịch khác là một chỗ gãy.
- Ba nhân dạng duy nhất là `user`, `claude`, `codex`; người đặt hướng đi luôn gọi là user, không dùng tên vai nào khác cho cùng một người.
- Từ và luật của bản cũ còn sót trong repo — như `chairman`, `Chỉ huy`, quyền ký theo vai — là lỗi chuẩn, sửa theo mục 12.
# B. Luật riêng của repo

## Phòng bàn giao

- Mạch hiện có: `BX` (SQL BulkEx).
- Repo không phải repo agentic (runner chạy theo luật cố định, không có tác nhân AI chạy vòng lặp bên trong), nên không có `memory/`, không có `CLAUDE.md`, không áp mục 14 của chuẩn.
- Chuyển hoặc xoá file lớn hơn 5 KB, hoặc hơn 10 file một lần: ghi "Ghi chú trước thao tác" (việc gì, lý do, phạm vi ảnh hưởng, cách lùi lại) vào AUDIT của phiếu trước khi làm.
- File cũ (mã hoặc tài liệu) không tận dụng được thì chuyển vào `handoff/archive/`, không xoá; user tự xoá tay thư mục này (quyết định của user ngày 2026-10-19). `archive/` có thể trống bất cứ lúc nào.
- Trước khi xoá một file với lý do "lịch sử còn trong git", kiểm file đó có thật sự được git theo dõi (`git ls-files`); file bị `.gitignore` loại thì chuyển vào `archive/`, không xoá.

## Phiên chạy từ môi trường Linux lên thư mục Windows

- Đọc git bằng `git --no-optional-locks`, không commit từ đó.
- So khớp file Windows từ Linux phải bỏ qua ký tự CR trước khi kết luận file khác hay hỏng.
- Kết luận về Task Scheduler, `CAI-DAT.bat`, OneDrive (`attrib +P / -P +U`) và việc trang ghi thẳng vào thư mục chỉ máy Windows thật phán được; từ Linux thì gắn `[RUNTIME UNVERIFIED]`.

## Luật sản phẩm còn hiệu lực

- Mọi câu SQL dựng bằng `psycopg2.sql` (Identifier cho tên bảng, tên cột; tham số cho giá trị). Không bao giờ ghép chuỗi SQL từ nội dung người dùng gửi lên.
- Tên trường và phép so sánh từ request phải nằm trong danh mục đã quét; ngoài danh mục thì từ chối.
- Runner chạy nền không bao giờ hỏi mật khẩu bằng bàn phím: đọc YAML, rồi `.password`, không có thì thoát với log rõ ràng.
- Đọc `.password` bằng `utf-8-sig` (PowerShell có thể ghi BOM).
- Mọi entry point in tiếng Việt ra console phải gọi `configure_stdio()` trước khi in.
- Workbook mở bằng `openpyxl.load_workbook(..., read_only=True)` phải đóng trong `finally` trước khi chuyển hoặc xoá file đó (Windows khoá file đang mở).
- Tham số mặc định trỏ tới hằng đường dẫn của module phải là `None` và resolve lúc gọi hàm.
- Config tiêm vào để test phải kiểm bằng `is None`; `{}` có thể là giá trị cố ý.
- Không commit gì trong `config/` trừ `config/connection.example.yaml`: `.password`, `connection.yaml`, `bulkex.yaml`, `values.json` là cấu hình riêng từng máy.
- Trước khi dùng một API thư viện chưa từng dùng trong repo (ví dụ named range của openpyxl), kiểm phiên bản đã cài, không đoán.
- Lệnh kiểm: `python -B -m pytest -q`; phép thử PostgreSQL cần biến môi trường `BULKEX_TEST_PG` (ví dụ `host=localhost user=postgres password=secret port=5432`), thiếu thì cả 45 phép thử bị bỏ qua chứ không đạt.
