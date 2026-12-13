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

## File 00003–00004

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00003 · 00:00–05:20 | Jason và Donnie về bến của Brian bằng thủy phi cơ. Brian hỏi về lô hàng, gọi cả Donnie lẫn Jason. | “She” ở 01:00 là chiếc máy bay (0xD44F3E91). Không lấy lời của người báo cáo làm sự thật toàn bộ; không gán Jason nói vì camera đang theo Jason. |
| 00003 · 09:40–11:53 | Jason nói điện thoại từ nhà, Lucia nghe tại trại. Họ bàn chuyện Lucia có chỗ ở khi ra ngoài và lo người kia đổi ý. | “Let you go” ở 11:37 là cúp máy (0xB947A66A), không phải cho ra trại. Đoạn này là bằng chứng mạch quan hệ, không ấn định đại từ toàn game. |
| 00003 · 12:40–13:06 | Brian nhờ Jason đi thu tiền. Jason chào Brian rồi quay vào nhà; câu đáp gọi Jason vang lên ngoài khung sau lời chào. | 0x522D512F không thuộc cuộc gọi của Lucia ngay trước đó. Sửa sắc thái thân tình không lãng mạn; chưa có hình khẩu hình người đáp ở đúng câu. |
| 00003 · 16:20 → 00004 · 00:20 | Jason gọi Andrew, tự giới thiệu tên Duval, rồi gặp người bán tại quầy ở file sau. | Nhận dạng Andrew có căn cứ từ lời gọi và giao diện; không lấy tên để gán tiếng khách nền. |
| 00004 · 04:00–10:20 | Donnie gọi khi Jason đang lái xe. Sau đó Jason gọi Brian và tới chỗ thu tiền thuê; tin Jason gửi sau khi cất đồ vào kho. | Người nhận tiền thuê là Brian, người đi thu là Jason (0xA508642A). Tin sau đó nói đồ lấy từ cửa hàng đã được gửi, không phải mua rồi bỏ lại (0xB38565FC). |

Nguồn mốc: [cảnh 00003–00004](v2_00003-00004_scene_anchors.tsv).

## File 00005–00006

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00005 · 00:20–04:00 | Joey tự giới thiệu qua tin nhắn của Coastal Auto Care, sau đó gặp Jason tại xưởng. Brian gọi riêng về tiền thuê Mandy đang giữ. | Tách Joey và Brian; “her” trong lời thợ sửa nói về chiếc xe, không phải nhân vật nữ. |
| 00005 · 06:20–10:25 | Mandy yêu cầu sửa bồn rửa trước khi trả tiền thuê; Jason sửa bồn. Mandy chuyển sang hỏi chuyện hẹn hò. | Câu 0x2AE1FF21 hỏi Jason đang hẹn hò với ai. Mandy thuật lại chuyện bạn gái cũ theo lời người pha chế, còn Jason bảo chuyện phức tạp; không suy họ đã chính thức quay lại từ lời đồn. |
| 00005 · 13:00 → 00006 · 01:20 | Sau đoạn cạnh người câu cá có mạch đi xe mang tên Cal, cuộc nói chuyện về chiếc xe và chuyện làm bảo vệ. | “Could kiss you” trong lời cảm ơn vì được giúp, không phải bằng chứng tình cảm. Chỉ ghi Merryweather là tên được hỏi và tên nhóm liên quan được đề cập, không tự gán quá khứ cho mọi câu. |
| 00006 · 02:00–11:06 | Jason tìm Phoenix; sau cuộc gọi có HUD ghi Brian, xe được đưa tới xưởng trong mạch nhiệm vụ. Cuối đoạn có tin Cal rồi cuộc gọi Paradise Taxi. | Phân biệt mục tiêu/hướng dẫn giao diện, tin nhắn, lời radio và tổng đài. Lời chào của tổng đài có nhiều key giống nhau, chưa chốt biến thể. |

Nguồn mốc: [cảnh 00005-00006](v2_00005-00006_scene_anchors.tsv).
