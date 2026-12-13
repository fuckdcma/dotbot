# Story Memory · Gameplay v2

Nhật ký ngữ cảnh cho bản Việt hóa dotbot. Nguồn: video Gameplay v2 do anh Tung cung cấp, đối chiếu với câu gốc và metadata trong repo này. Không nhập dữ liệu từ bản Việt hóa hay pipeline khác. Các mốc là phút:giây **trong từng file**, không phải mốc tuyệt đối của toàn bộ video.

**Quy ước:** Đã xác minh = hình, phụ đề hoặc nguồn chữ đủ chứng cứ để dùng đúng trong cảnh đó. Chưa rõ = lời kể, câu chồng tiếng, mặt ngoài khung hoặc chưa chắc nhánh/đối tượng. Không đổi đại từ cả game dựa vào một dòng. Ghi chú chi tiết và hàng đợi nghe lại ở các báo cáo QA; tiến độ nằm trong [V2_PROGRESS.json](V2_PROGRESS.json).

## File 00001–00002

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00001 · 00:28–01:20 | Lucia đi cùng Jason. Ở khoảng 01:08, Lucia nói với cảnh sát rằng Jason là bạn trai. Câu 00:28 nằm trên màn tiêu đề, chưa đủ thấy người nói. | Câu gọi bạn trai là lời Lucia trong chính tình huống đó, không đủ để gán cách xưng anh–em xuyên game. Cue 0x750FA324 xác nhận lời dặn làm theo; 0xE75AFFD2 còn mở người nói. |
| 00001 · 06:54–08:40 | Xung đột giữa các phạm nhân; Lucia đi ngang, sau đó nói chuyện với Stefanie trong phòng. | 0xC0FA1AC3 và 0x21AFDC2D là lời thách đánh nhau, không phải rủ đi. Stefanie gọi Lucia là “cô” trong cảnh phỏng vấn; chưa phân biệt mọi key phụ đề trùng. |
| 00001 · 09:40–14:20 | Lời kể của Lucia trong buổi nói chuyện đan xen với hồi tưởng ở quán và lúc bị bắt; có lời chêm tiếng Tây Ban Nha. | Không ghép câu ở hồi tưởng với lời đang nói trong phòng; giữ lời chen/chồng tiếng chưa phân giải ở hàng đợi QA. |
| 00001 · 15:00–20:43 → 00002 · 00:00 | Cảnh Just Like Paradise: Jason đi cùng người áo hoa trên thuyền, có đối thoại và radio xen nhau, rồi nhìn về bến qua ống nhòm. | 18:20: lời đáp chơi chữ numero dos với chuyện đi nặng sau khi lên bờ (0x7010E47D); hai phụ đề thuộc hai luồng thoại, không gộp. Tên/hô hiệu giữ theo bằng chứng. |
| 00002 · 02:00–10:42 | Jason đi vào khu trại tìm Donnie; một phần hiện dấu hiệu chơi lại. Jason và người áo tím ra tới chỗ thủy phi cơ; đoạn máy bay còn nối. | Phân tách lời ngoài hình, radio và mục tiêu giao diện; 0x3597C67F là mục tiêu lấy Zombix, không dùng như tên người trong cảnh. |

Nguồn mốc: [cảnh 00001–00002](v2_00001-00002_scene_anchors.tsv), [hai câu đã hiệu đính](v2_00001_verified_fixes.tsv).
