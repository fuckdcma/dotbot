# Quy tắc Việt hóa GTA 6

## Phạm vi độc lập
- Chỉ dịch từ nội dung nguồn trong `source/` của repo này và dữ liệu bổ sung do Tung trực tiếp đưa vào repo này. Không nhập, đọc để tham chiếu, hoặc sao chép bản dịch, glossary, hồ sơ và quy tắc từ repo khác hay từ công việc trước đó. Không mở các bản dịch đã bị xóa trong lịch sử repo để làm mẫu.
- Bảo toàn nguồn. Chỉ điền cột `Vietnamese` trong bản xuất `translated/`; giữ thứ tự, Key, English, Actor, Context, số cột, header nếu có, dòng trống, encoding và kiểu xuống dòng.
- Nguồn mỗi patch có thể không có header; không mặc định dòng đầu là header hoặc mỗi patch có đúng 500 dòng dữ liệu.
- Giữ nguyên biến, mã thời gian như `~sl:0:2.41~`, thẻ điều khiển, mã bộ đàm và số hiệu; bám ý từng đoạn trước/sau thẻ. Kiểm tra theo thứ tự, không chỉ đếm.
- Đọc `GLOSSARY.tsv` và `CHARACTERS.tsv` trước mỗi patch. Chỉ cập nhật quyết định có bằng chứng trong nguồn; ghi key, phạm vi và mức độ chắc chắn. Không dùng một nghĩa cho mọi cách dùng của từ.
- Lời bộ đàm: ngắn, rõ, nhất quán. Mệnh lệnh tại hiện trường: tự nhiên; giữ mức độ gay gắt của câu gốc. Không suy quan hệ hoặc tuổi từ tên hay mã giọng. Ưu tiên lược đại từ khi vẫn rõ nghĩa.
- Ghi riêng mục có xung đột hoặc thật sự thiếu ngữ cảnh; không chèn nhãn QA vào nội dung game. Có thể bàn giao phương án trung tính với ghi chú, nhưng không tuyên bố đã kiểm trong game.
- Trước khi commit: đối chiếu dòng/ID, bốn cột nguồn, mã điều khiển, giá trị số và câu trống; rà nghĩa, xưng hô và thuật ngữ theo ngữ cảnh. Sau commit, đọc lại đúng file đã ghi.
