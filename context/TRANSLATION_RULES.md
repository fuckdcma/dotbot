# Quy tắc Việt hóa GTA 6

## Phạm vi độc lập
- Chỉ dịch từ nội dung nguồn trong `source/` của repo này và dữ liệu bổ sung do Tung trực tiếp đưa vào repo này. Không nhập, đọc để tham chiếu, hoặc sao chép bản dịch, glossary, hồ sơ và quy tắc từ repo khác hay từ công việc trước đó. Không mở các bản dịch đã bị xóa trong lịch sử repo để làm mẫu.
- Bảo toàn nguồn. Chỉ điền cột `Vietnamese` trong bản xuất `translated/`; giữ thứ tự, Key, English, Actor, Context, số cột, header nếu có, dòng trống, encoding và kiểu xuống dòng.
- Nguồn mỗi patch có thể không có header; không mặc định dòng đầu là header hoặc mỗi patch có đúng 500 dòng dữ liệu.
- Giữ nguyên biến, mã thời gian như `~sl:0:2.41~`, thẻ điều khiển, mã bộ đàm và số hiệu; bám ý từng đoạn trước/sau thẻ. Kiểm tra theo thứ tự, không chỉ đếm.
- Ghi hồ sơ mới vào `CHARACTERS.tsv` đúng 7 cột: Actor, Role, Name, Addressee, Vietnamese register, Evidence, Status. Để trống ô chưa có căn cứ, không bỏ cột. Kiểm tra đủ 7 cột trước khi commit.
- Đọc `GLOSSARY.tsv` và `CHARACTERS.tsv` trước mỗi patch. Chỉ cập nhật quyết định có bằng chứng trong nguồn; ghi key, phạm vi và mức độ chắc chắn. Không dùng một nghĩa cho mọi cách dùng của từ.
- Lời bộ đàm: ngắn, rõ, nhất quán. Mệnh lệnh tại hiện trường: tự nhiên; giữ mức độ gay gắt của câu gốc. Không suy quan hệ hoặc tuổi từ tên hay mã giọng. Ưu tiên lược đại từ khi vẫn rõ nghĩa.
- Ghi riêng mục có xung đột hoặc thật sự thiếu ngữ cảnh; không chèn nhãn QA vào nội dung game. Có thể bàn giao phương án trung tính với ghi chú, nhưng không tuyên bố đã kiểm trong game.
- Trước khi commit: đối chiếu dòng/ID, bốn cột nguồn, mã điều khiển, giá trị số và câu trống; rà nghĩa, xưng hô và thuật ngữ theo ngữ cảnh. Sau commit, đọc lại đúng file đã ghi.

## Đọc ngữ cảnh lũy tiến và sửa lại bản đã commit
- Đọc các câu trước/sau trong nguồn, kể cả qua ranh giới patch, và tìm lại theo Key, Actor, context, group, variant. Ưu tiên game/cảnh/nhánh hoặc chuỗi trao đáp có bằng chứng. Một Actor giống nhau, hai dòng đứng cạnh nhau, hoặc cùng group chưa đủ để kết luận là cùng một lượt đối thoại.
- Tách đoạn trao đáp khỏi các phương án thay thế. Ví dụ: 001 `0xD5078774` và 002 `0xE1F12147` cùng `context=0xA5C3DF1F`, `group=final_0_c0023`, nhưng variant 1 và 2. Dùng để đối chiếu giọng hoặc phạm vi; không dựng một cuộc đối thoại nối tiếp từ chúng.
- Khi câu mới xác nhận người nghe, vai vế, nghĩa của thuật ngữ hoặc tình tiết, tìm theo các khóa đã dùng và xem lại đúng bản Việt chịu tác động ở các patch trước. Nếu chỉ có suy luận, giữ trung tính hoặc ghi cần kiểm tra, không tự đổi hàng loạt.
- Nếu bằng chứng cho thấy bản Việt cũ không phù hợp, sửa đúng cột Vietnamese của đúng dòng trong patch cũ; lấy SHA mới nhất trước khi sửa, giữ nguyên mọi dòng khác. Ghi key, bản trước/sau, lý do và nguồn bằng chứng trong commit hoặc ghi chú, chạy lại cả QA nghĩa và kỹ thuật rồi đọc lại file đã commit. Không dịch lại toàn bộ patch.

## Chửi thề và tiếng lóng Việt Nam
- Đọc thêm `context/VI_PROFANITY.tsv`, bộ ví dụ do Tung cung cấp trực tiếp. Dùng để chọn câu tự nhiên khi phù hợp giọng, vùng, đối tượng và lực câu gốc; không thay theo bảng máy móc hoặc cố dùng hết danh sách.
- Tách chửi bộc phát với chửi thẳng người nghe; không thêm xúc phạm gia đình, hạ nhục, kích động hay đe dọa nếu câu gốc không có. Lời thoại dân thường, bộ đàm và giang hồ không mặc định cùng mức tục. Không sửa hàng loạt những câu đã đạt chỉ vì có từ mới.

## QA cuối từ đầu: khẩu ngữ chửi Việt (Tung, 17/12/2026)

- Rà lại từ patch 001, giữ những sửa nghĩa đúng làm nền, không sao chép quyết định của lượt cũ. Nguồn chính vẫn là English, metadata SQLite, cue cảnh và bảng từ Tung đã cung cấp.
- Không xuất các từ/cụm này trong phần dịch tiếng Việt: **Địt, Lồn, Buồi, Cặc, Đậu xanh**. Kiểm cả chữ hoa/thường và khi nằm trong cụm, có dấu câu, hoặc bị biến tấu để né. Không sửa nguyên văn tiếng Anh, ID, tag và mã điều khiển để đáp ứng kiểm tra này.
- Không dịch từng tiếng chửi một cách đối xứng. **Không dùng “đồ chó má” làm câu thế mặc định**: Tung thấy cụm này máy móc, thô cứng. Đôi khi lược danh xưng và để câu chính tự mang độ gắt (chẳng hạn “Mày kiếm chuyện à?”); lúc nhân vật bực bật ra có thể dùng “Con mẹ nó”, “Đụ má”, “Vãi thật”, “Tổ sư” nếu đúng giọng; khi thật sự mắng người đối diện chọn câu cụ thể như “Mày bị ngu à?”, “Câm mồm”, “Cút mẹ mày đi” nếu đúng ý. Không áp một cách nói cho tất cả các vùng/nhân vật. Tiếng chửi đệm, hằn học, trêu thân, đuổi, mỉa và chửi thẳng phải nghe khác nhau; không tăng thành lời chửi gia đình, miệt thị hay giới tính nếu nguồn không có. Không tự nhận quan hệ/giới từ đuôi câu hoặc giọng không rõ.

## Thuật ngữ bộ đàm: Dispatch (Tung, 17/12/2026)

- Khi gọi hoặc nhắc đến đầu mối trực bộ đàm, dịch **Dispatch** là **Tổng đài**: “Tổng đài, cần chi viện”, “615 gọi tổng đài”, “Rõ, tổng đài”. Viết hoa đầu câu, không mặc định viết hoa giữa câu.
- Nếu là động từ (dispatch a unit / dispatch EMS), dịch **điều** hoặc diễn đạt hành động điều động; không thay nguyên cụm ‘điều phối’ mù. Nếu tiếng Anh không có nội dung gọi Tổng đài, đừng bổ sung.
