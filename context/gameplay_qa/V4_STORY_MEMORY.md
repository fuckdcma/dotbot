# Story Memory · Gameplay v4

Các mốc tính trong từng file. Đây là ghi chú ngữ cảnh và bằng chứng phụ đề nhìn thấy, không phải transcript đầy đủ hay xác nhận mọi lời chồng tiếng. Tra bản ghi, biến thể và trạng thái qua [V4_PROGRESS.json](V4_PROGRESS.json).

| Clip · mốc | Quan sát | Hệ quả QA |
|---|---|---|
| 00000 · 02:35; 03:01–04:20 | “Cop” ở dòng sáng; lời đáp mờ tách riêng. Nhãn “Stranger” xuất hiện với hai màu trong phần mở đầu. | Giữ hai lớp phụ đề. Không biến nhãn “Stranger” thành tên cố định và không gán dòng mờ cho “Cop”. |
| 00000 · 10:40; 11:30 | Ronda và Tera có hai tag riêng cùng màn hình; “CO Wilson” được hiển thị trong hành lang. | Ưu tiên nhãn nhìn thấy của từng câu; nhóm vai động trong SQLite không thay thế tag này. |
| 00002 · 02:30; 03:30; 08:30 | Kingfishers và Jason có phụ đề riêng; cùng nhãn Kingfishers có thể xuất hiện ở hai màu. Khi Donnie gọi Jason lên máy bay có cả mục tiêu game và đồ họa stream. | Không đồng nhất NPC trong cùng phe. Tách phụ đề game, HUD và lớp stream. |
| 00003 · 06:34–08:34 | Cuộc gọi từ trại giam có nhãn Prison Recording, tên liên hệ trên HUD lại là Unknown. Lucia nói về khả năng sắp được ra theo chương trình; Jason hỏi về thằng bé. | Giữ mức chắc chắn về ngày ra, không biến tin nhắn/cuộc gọi thành một giọng duy nhất. |
| 00004–00005 | Andrew và Joey có tag riêng trong lời thoại; nội dung menu/cảnh sửa xe không phải một lượt nói. | Phân biệt nhân vật với nhãn giao diện. Câu Joey ở 00005 · 04:58 nói máy chạy êm, không nói đến bơ. |
| 00007 · 06:10; 10:34–11:22 → 00008 | “Thanks son” là tin nhắn của Brian, không đủ xác lập quan hệ cha con. Mandy nói với Bert ở ngoài, rồi cô và Jason đổi lượt khi nói về bồn rửa. | Không kéo cách xưng hô sang người nghe khác. Mục tiêu sửa bồn rửa là HUD, không phải lời Mandy/Jason. |
| 00009 · 04:58–05:22 | Cal nói lấy xe của mình; Jason đi đến chiếc bán tải, sau đó thấy thùng xe phía sau. | Trong cảnh này truck là xe bán tải. Không áp cứng cách dịch lên các truck khác. |
| 00010 · 08:57–09:21; 10:10 | Brian gọi về cuộc gặp Arnold; Jason chen lượt đáp khi HUD vẫn mang tên Brian. Sau đó có tin nhắn riêng về giờ gặp. | Phụ đề của từng người, tên người gọi trên HUD và tin nhắn là ba nguồn khác nhau. |
| 00011 · 01:46, 08:10, 09:46 | NAIL/SCREW/ROLL là nút thao tác trong cảnh đóng đinh, vặn vít và lăn sơn. | Đổi hai khóa UI duy nhất đã đối chiếu. “Roll” có nhiều khóa nên chưa sửa đồng loạt. |
| 00012–00013 · 10:34 (00012), 00:05–00:21 (00013) | “Shirley” ban đầu là tên trên nút tương tác; sau đó mới là tag lời thoại. Shirley kể mình suýt mất bình tĩnh, Jason nhắc lại ý đó. | Làm rõ nghĩa của snap và giữ liên kết hai lượt. |
| 00014 · 04:58–05:22 | ARUGULA xuất hiện cạnh lệnh PET khi Jason tương tác với một chú chó. | Giữ tên riêng Arugula, không dịch thành tên rau và không điền vào cột nhãn thoại. |
| 00015–00016 · 04:58 (00016) | Cuộc gặp Arnold dẫn đến một lựa chọn trong game; đoạn sau chỉ chứng minh trình tự xảy ra ở clip này. Ở 06:34, Lori có tag trên dòng sáng, lời đáp mờ không có tag riêng. | Không áp kết cục chung cho các nhánh và không gán lời cảm ơn cho Lori. |
| 00018 · 04:10–10:34 | Trong chuyến lặn, Kenton nhắc Juliana vừa đi qua và có thể làm bật vài vật. Mẩu báo `final:898:877` gọi rõ Hurricane Juliana. Kyle, Kenton và Dobbs có các lượt nói riêng. | Juliana ở đây là tên bão, không phải một phụ nữ. Giữ ý nhân hóa. Hai biến thể trùng câu được sửa nghĩa nhưng không tự gán tag. |
| 00019–00020 · cảnh lặn và lên bờ | Kyle, Jeremy, Dobbs và Kenton có các tag riêng; còn lời đáp mờ dưới câu đòi hoàn tiền của Dobbs chưa xác minh. Khi lên bờ, Dobbs reo vì được trở lại đất liền rồi nói chuyện với nó như một người. | Không dịch lời Dobbs thành lời nói với phụ nữ. Todd là nhãn hiển thị, dù hồ sơ ghi Todd Bancroft. |
| 00021 · 05:46 | Stylist hỏi Jason trong menu làm tóc; thao tác chọn tóc và râu là giao diện. | “Wing it” là đề nghị để thợ tự chọn kiểu. Không nhầm “Stylist” với tên riêng. |
| 00022–00023 | Cal kê lại TV/ghế và nói về lối đi trong phòng. Các đoạn The Man và Zoe nằm trong minigame riêng. Lúc Lucia gọi, “Hamlet Correctional” chỉ là tên hiển thị trên điện thoại. | “Flow” của căn phòng không phải luồng khí. Không gộp nhân vật minigame với cảnh chính, hoặc biến tên liên hệ thành người nói. |
| 00024 · 04:10–04:34; 09:46–10:34 | Cuộc điện thoại hiện Unknown, sau đó Andy nhắn về việc lấy quần áo từ xe cô ấy. Trong cuộc gặp, Andy nói về bạn thân lâu năm. | Không gọi Andy là người bán quần áo; không suy “my girl” là quan hệ tình cảm. |
