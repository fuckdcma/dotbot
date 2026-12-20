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

## File 00007–00008

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00007 · 03:40–07:20 | Shirley nhờ Jason lấy một chai Salty Squid ở Three Sheets rồi kể chuyện con chó. Jason tới nói với người bán thay Shirley. | Bản Việt dùng “cháu” khi Shirley gọi Jason ở cảnh này; không áp sang nhân vật khác. Chai đồ uống và khoản ghi nợ đều thuộc lời nhờ của Shirley. Hình ví dây chun đứt nối vào câu đáp của Jason, không phải tên đồ vật HUD. |
| 00007 · 11:40–16:44 → 00008 đầu file | Jason về nhà. HUD nói hành động có thể vun đắp quan hệ với Lucia; sau đó xen TV, điện thoại và sinh hoạt ở nhà. | Đây là chỉ dẫn cơ chế, không xác nhận giai đoạn tình cảm hay cách xưng hô. Không gán lời TV/bài đăng mạng cho người đang đứng trong khung. |
| 00008 · 08:00–11:40 | Brian kể chuyện cuộc hẹn bị lỡ tại bàn ngoài trời; sau đó Jason đi cùng Brian, tìm Arnold. Brian gọi Cal trong xe. | Tách điều Brian suy đoán, lời Cal và mục tiêu HUD. So sánh với chuyện hẹn hò ở 11:20 chỉ là phép ví. |
| 00008 · 12:20–14:16 | Nhóm gặp Arnold. Một lời đe dọa hướng vào Brian được nói từ người ở cửa xe; mạch chuyển sang đuổi theo Arnold. | “Bri” là tên gọi Brian trong câu 0x7767B51B. Ngữ cảnh là đe dọa báo khắp giới, không phải lời Jason hay lời trung lập. |

Nguồn mốc: [cảnh 00007-00008](v2_00007-00008_scene_anchors.tsv).

## File 00009–00010

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00009 · 02:48–04:45 | Brian xin Lori chờ để nói với Jason rồi giới thiệu Kenton Rees, còn gọi Kenny. Brian kể hai người từng làm cùng; Jason làm cho Brian vài tháng. | “Cưng” ở 0x0622C2E3 là Brian gọi Lori trong chính cảnh này. Tên Kenton lấy từ thoại nguồn/đối chiếu hình, không dùng cách ASR đoán. Mốc quá khứ là lời Brian kể. |
| 00009 · 12:40–13:30 | Shirley và Peggy nói qua lại về con chó và chiếc xe điện của Peggy. Sau đó Shirley quay sang Jason, nói Peggy là bạn thân kiêm oan gia. | Chữ “she” về tính hay sủa chỉ con chó; “scooter” chỉ xe hỗ trợ Peggy đang ngồi (0x2BF7FBF7). Không dùng xưng hô của Shirley với Peggy cho lúc Shirley nói với Jason. |
| 00010 · 01:40–06:40 | Jason gặp Kenton trước khi đi tàu với một nhóm khách lặn. Trên boong Kenton dặn nhóm nghe Jason và ở cạnh người được ghép cặp. | Buddy là bạn lặn (0xEACBF2C1), không hàm ý quan hệ thân thiết. Tách lời hướng dẫn trong cảnh khỏi HUD. |
| 00010 · 11:20–16:56 | Dobbs được gọi tên trong đoạn lặn; sau đó nhóm quay lên boong, về bến. Cuối file có tin của Cal và cuộc gọi của Kenton vừa bắt đầu. | Cảnh 13:00 có hai lời riêng về giữ cặp và mắc kẹt (0x073B633B). Không gộp thành một người nói; giữ luồng cuộc gọi nối file 00011. |

Nguồn mốc: [cảnh 00009-00010](v2_00009-00010_scene_anchors.tsv).

## File 00011

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00010 cuối file → 00011 · 00:00–00:25 | Kenton gọi Jason sau chuyến lặn, mời xem thêm xác tàu. Jason có thuyền nhưng chưa có đồ lặn. | Kenton đề nghị cho Jason dùng đồ của mình; *gear* trong cuộc gọi là đồ lặn. Cuối file 00011 tin Kenton báo đã để đồ trên thuyền Jason. |
| 00011 · 00:40–06:40 | Cal và Jason sắp lại phòng khách ở nhà Jason. Cal nói đến phong thủy và cách để khách thấy thoải mái. | *Flow* trong lời Cal nói về cách bày đồ, không phải thông gió. Jason nói cô ấy cắt liên lạc khi anh đi xa; không gán nguyên nhân cho phong thủy. |
| 00011 · 07:00–18:40 | Jason và Cal chơi Tenebrae Lux rồi Street Trash III Dezombifier trên JoySystem. | Phân biệt lời nhân vật trong trò với Jason và Cal. Lát sau Cal nói hai người là anh em trong lời thân tình, không đủ chứng minh quan hệ ruột thịt. |
| 00011 · 21:20–22:20 | Lucia gọi từ Hamlet Correctional cho Jason. Cô nói có thể được thả ngày mai, nhờ nếu Jason rảnh lấy giúp đồ Andy cho mượn. Jason đồng ý đón khi biết giờ. | Tách lời tổng đài khỏi Lucia; 'ngày mai' là dự kiến của Lucia. Người nói/người nghe có căn cứ, nhưng xưng hô đang lẫn trong bản dịch và cần rà cả cuộc gọi, không suy sang cảnh sau. |

Nguồn mốc: [cảnh 00011](v2_00011-00011_scene_anchors.tsv).

## File 00012–00013

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00012 · 04:00–05:20 | Jason nói với người bán ở khu Wonder Whale rằng đang chọn quà cho bạn gái sắp ra tù, rồi chọn hoa hồng. | Khi nối với lời Lucia ở 00011, đây là bằng chứng về cách Jason giới thiệu mối quan hệ ở thời điểm đó. Chưa xác nhận đại từ hai người dùng khi gặp trực tiếp. |
| 00012 · 06:34–08:20 → 00013 · 00:20–02:40 | Andy gọi Jason rồi hẹn gặp tại Manatee's Rest, giao quần áo cho Lucia. Andy nói mình và Lucia là bạn thân lâu năm và có thể giới thiệu Lucia xin việc nếu đầu việc mới tiến triển. | Người trên điện thoại là Andy qua lời gọi tên và tin nhắn, dù HUD ban đầu ghi Unknown. Giữ ranh giới giữa cuộc gọi đó với cảnh riêng tại tiệm trang sức The Siren's Chest. |
| 00013 · 04:00–08:40 | Shirley nói mình lo cho Peggy và đổ lỗi cho chiếc xe điện của bà. Sau đoạn liên quan xe Peggy, Shirley cho Jason dùng chiếc Penumbra của mình. | Xe điện hỗ trợ của Peggy không phải chiếc ô tô của Shirley. Đó là ý kiến Shirley về bạn mình, không phải kết luận về sức khỏe hay động cơ của Peggy. |
| 00013 · 09:00–11:23 | Andy nhắn Jason vì lo cho Lucia; Jason chuyển thực phẩm và quần áo về nhà. | Tách lời nhận xét của Andy khỏi sự kiện đã thấy. Kết thúc file Jason còn ở sân dưới nhà, chưa thấy cảnh đón Lucia. |

Nguồn mốc: [cảnh 00012–00013](v2_00012-00013_scene_anchors.tsv).

## File 00014

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00014 · 08:20–10:20 | Jason đọc tin Lucia gửi từ số lưu là Lucia (Yolanda phone). Lucia nói muốn gặp Jason, chấp nhận nếu anh còn do dự và dặn đừng nhắn lại số này. | Lời trong luồng tin là của Lucia, không gán cho Yolanda. Cùng các cảnh 00011–00013, đây là bằng chứng cho giọng thân mật ngay trước lúc ra tù, không phải quy tắc toàn game. |
| 00014 · 12:06–12:20 | Lucia gọi báo thủ tục sắp xong và hỏi Jason có đến đón. Jason xác nhận sẽ tới. | Đối chiếu cả bốn câu và chọn anh–em trong nhánh đã khớp c0401; chưa đổi bản trùng ở nhóm khác. |
| 00014 · 14:00–17:49 → 00015 | Nhiệm vụ đưa Jason tới Hamlet Correctional. Jason tự giới thiệu ở quầy và hỏi đón Lucia Caminos; chưa gặp Lucia trong phần này. | Đừng gộp cách Jason nói ở quầy với giọng khi gọi Lucia. Câu nhân viên hỏi có gặp trước đây không vẫn là câu hỏi, không phải xác nhận. |

Nguồn mốc: [cảnh 00014](v2_00014-00014_scene_anchors.tsv).

## File 00015

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00015 · 00:08–02:35 | Sau quầy tiếp nhận, cảnh cắt về cuộc gọi trước đó từ Hamlet. Jason nói đã gọi/nhắn nhiều lần và không nghĩ hai người từng chia tay; Lucia xem chuyện đó là chia tay. Lucia nói Jason là bố Thomas và dì mình đang chăm bé. | Xưng hô anh–em trong cuộc gọi đã đối chiếu; sửa chiều của lời trách mất liên lạc ở 0x7A5C5F46. Ghi nhận việc ai chăm Thomas theo lời Lucia; không nhập hồi tưởng vào cảnh đón hiện tại. |
| 00015 · 02:40–06:35 | Jason gặp Lucia ở cổng Hamlet. Trên xe họ nói về Thomas, thu xếp chỗ ở, tiền và công việc. | Đây là đoàn tụ sau khi Lucia ra trại; những gì hai người tính làm vẫn là kế hoạch. |
| 00015 · 06:40–21:11 | Hai người tới Rusty Anchor; có cảnh nói riêng, gặp Lori/Brian/Cal và nhảy cùng nhau. Lori tự gọi mình là dì không chính thức của Jason. | Không gán họ hàng ruột thịt cho Lori và Jason. Donnie chêm tiếng Tây Ban Nha, người khác chêm tiếng Ý; đừng trộn các lượt nói đủ giọng thành lời Jason/Lucia. Cuối file vẫn đang nhảy. |

Nguồn mốc: [cảnh 00015](v2_00015-00015_scene_anchors.tsv).

## File 00016–00017

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00016 · 00:00–02:50 | Jason và Lucia nhảy tiếp ở Rusty Anchor, rồi Andy tới. Trong quán có một tương tác riêng với một người đang mang thai. | Đừng nhập em bé được nhắc ở quán vào chuyện Thomas ở file 00015; tách người đang nói khỏi người được điều khiển. |
| 00016 · 15:00–18:40 | Jason và Lucia nói riêng sau khi về nhà; câu về chỗ ở như một khởi đầu nhấn tương lai của cả hai. | Giữ 'hai đứa mình' trong 0x9D8D966C; không dùng giọng khách quán cho cảnh riêng. |
| 00016 · 22:20 → 00017 đầu file | Jason đọc tin Lucia than mệt và gửi ảnh áo phản quang. Lựa chọn trả lời khen vẻ ngoài của Lucia. | Câu 0x9DCF79F3 hướng tới Lucia, không phải khen trang phục nói chung. |
| 00017 · 06:57–07:33 | Lucia nói cán bộ giám sát giục mở tài khoản nhận tiền. Jason đáp Brian trả anh bằng tiền mặt và anh không phải trả tiền thuê nhà; Lucia hẹn anh ở Fleeca. | Cuộc gọi có bằng chứng cho nhóm c0286, dùng anh–em ở các câu đã khớp. Không sửa key trùng ở nhóm khác. |
| 00017 · 08:10–11:18 | Jason gọi Cal rồi gặp người câu cá ở bến. Cuối file Jason vẫn ở bến. | Tách thoại Cal qua điện thoại khỏi người trên bến, HUD và tiếng vùng đầm; nối file 00018. |

Nguồn mốc: [cảnh 00016–00017](v2_00016-00017_scene_anchors.tsv).

## File 00018

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00018 · 08:40–11:45 | Jason đến Fleeca theo lời hẹn ở 00017, rồi Lucia tới. Họ hỏi mở tài khoản và vay để mua nhà; người quản lý chỉ đề nghị BuckMe. | 'Move to Fleeca' là chuyển ngân hàng; 'mortgages' là các gói vay mua nhà trong cảnh này. Giữ riêng giọng giao dịch viên, quản lý và lời riêng giữa cặp đôi. |
| 00018 · 12:00–13:02 | Về nhà, hai người nhắc Tommy, bàn hỏi thăm dì Lucia và nói tới khoản tiết kiệm chung để dành cho con. | 'Little man' ở đây chỉ con của hai người. Chuyện tài khoản chung/số tiền để dành vẫn là đề xuất, không ghi thành việc đã làm; lời trò chuyện tiếp sang 00019. |

Nguồn mốc: [cảnh 00018](v2_00018-00018_scene_anchors.tsv).

## File 00019

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00:00–01:25 | Nối cảnh gia đình ở 00018. Giao diện BuckMe cho thấy Jason chuyển $100 sang Tiết kiệm Gia đình trong lượt chơi này. | Phân biệt khoản đã chuyển với ý định tiết kiệm ở phần trước; không nhập lời quảng cáo app vào thoại Jason–Lucia. |
| 01:25–07:40 | Jason và Lucia ở nhà, lời TV xen trò chuyện; bàn về ca làm, xem Snapmatic của Kat, rồi sáng hôm sau gặp nhau trong bếp. | Không gán phát ngôn trên TV cho hai người; cue ngoài khung hoặc chồng tiếng vẫn cần kiểm. |
| 14:20–22:53 | Brian giao việc tại bến; Lucia tới và đi cùng Jason. Tại 18:13–18:23, Jason dặn Lucia nghe lời anh, cô đùa đáp lại. Hai người lên thủy phi cơ, cảnh tiếp sang 00020. | Áp dụng anh–em cho ba cue đã đối chiếu trong đoạn dặn dò, không suy cho mọi nhánh. Giữ radio và lời trên tàu riêng. |

Nguồn mốc: [cảnh 00019](v2_00019-00019_scene_anchors.tsv), [bốn câu đã hiệu đính](v2_00019-00019_verified_fixes.tsv).

## File 00020

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00:00–05:08 | Nối chuyến thủy phi cơ 00019. Jason và Lucia nói trực tiếp, xen radio và tin Jason nhắn Brian. Vòng giám sát của Lucia báo động khi hai người trên đường về. | Chỉ gán người nghe khi có bằng chứng như tiếng gọi “Lu”; không gộp lời radio và tin nhắn vào hội thoại trong khoang. |
| 05:08–08:28 | Joe kiểm tra Lucia, hỏi về lần báo vị trí và nhắc hồ sơ xin quyền nuôi Tomás. Anh ta nói lần này sẽ bỏ qua; không có phán quyết về quyền nuôi. | Joe gọi Lucia là “cô”; phân biệt còng tay với vòng giám sát. Việc Jason/Lucia kể cho Joe không phải diễn biến đã xác nhận. |
| 09:55–14:25 | Trong bếp, Lucia nhắc dì Lorena và muốn đợi khi lo được cho Tommy mới liên lạc. Sau đó Lucia gợi ý Jason thử thiền. | Giữ anh–em trong đối thoại riêng đã khớp; tách lời rủ thiền khỏi suy nghĩ và giao diện. |

Nguồn mốc: [cảnh 00020](v2_00020-00020_scene_anchors.tsv), [bốn câu đã hiệu đính](v2_00020-00020_verified_fixes.tsv).

## File 00021–00022

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00021 · 04:22–08:18 | Brian gặp Jason ở Tiki Bar, sau đó nói với Donnie về lời phàn nàn hàng giao không đủ; Donnie phản bác. | Giữ giọng Brian với cấp dưới và ghi đây là lời báo, không phải kết luận về Donnie. |
| 00021 · 08:18–15:43 → 00022 · 00:00–05:21 | Jason và Donnie đi thủy phi cơ, có phi công Pete và radio xen lời. Sau cuộc gặp tại nhà chứa máy bay, Donnie hứa sẽ xử lý sự việc. | Phân biệt lời radio, lời trực tiếp và giao diện. Company vehicle chỉ chiếc thủy phi cơ ở cảnh này. |
| 00022 · 05:21–10:52 | Jason và Lucia cùng lắp bàn ở nhà. Jason nói đây cũng là nhà của Lucia; sau đó là chuỗi cảnh sinh hoạt. | Hai cue đã khớp dùng giọng thân mật; lời về nhà chung không phải xác nhận quyền sở hữu. |
| 00022 · 12:20–17:57 | Lucia nhận cuộc gọi của cán bộ giám sát, rồi Jason chở cô đi làm ở trung tâm cộng đồng. Lucia bàn về một việc làm có giấy tờ và muốn hỏi trước để tránh ảnh hưởng chuyện Tommy. | Không lẫn lời điện thoại với lời nói riêng giữa hai người; chưa có việc làm hay thay đổi quyền nuôi con được xác nhận. |

Nguồn mốc: [cảnh](v2_00021-00022_scene_anchors.tsv), [câu đã hiệu đính](v2_00021-00022_verified_fixes.tsv).

## File 00023–00024

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00023 · 03:30–08:45 | Jason ghé tiệm rượu theo manh mối Strange Noises. Có thoại lặp quanh lồng chim, rồi hiện giao dịch BuckMe. | Tách lời lặp, lời Jason hỏi và chữ giao diện; không suy người nói theo mỗi caption lân cận. |
| 00023 · 11:48–13:07 → 00024 · 00:00–00:25 | Một người phụ nữ đứng cạnh xe hỏng đang gọi điện khi Jason tới; tương tác đi qua ranh giới file. | “I gotta go” là cúp máy, không phải bỏ đi. Đại từ ở cuộc gọi không tự áp cho lời nói với Jason. |
| 00024 · 02:14–10:54 | Jason gặp Lucia ở quán sau ca làm, hai người đi cùng nhóm bạn ra du thuyền. Có lo lắng về việc giám sát; đoạn mô tô nước tiếp ở 00025. | Jason khen Lucia bằng xưng hô thân mật tại quán; giữ riêng giọng bạn bè, lời khoe về thuyền và các câu ngoài khung chưa rõ người nói. |

Nguồn mốc: [cảnh](v2_00023-00024_scene_anchors.tsv), [câu đã hiệu đính](v2_00023-00024_verified_fixes.tsv).

## File 00025–00026

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00025 · 00:00–08:55 | Từ mô tô nước trở lại du thuyền, Lucia thay váy mượn trước khi quay lại với Jason. | “Salty” nói về muối biển trên người; câu về chai rượu đùa nối với hoạt động vừa diễn ra. |
| 00025 · 08:55–16:08 → 00026 · 00:00–03:30 | Cả nhóm đi Nine1Nine. “Jay” là lời gọi Jason khi nhảy, rồi Lucia đi tìm anh; sau chuyển cảnh nhóm bàn công việc trên du thuyền. | Tách thoại ngoài hình/nhiều người, nhạc và tiếng Ý. Không coi việc được đề nghị là đã làm xong. |
| 00026 · 03:30–06:25 | Jason nhận cuộc gọi Brian rồi nói riêng với Lucia về Mattia. Jason nghi ngờ, Lucia không đồng tình. | Xưng anh–em cho câu gọi Lu đã khớp; nghi ngờ không phải sự thật về Mattia. |
| 00026 · 06:25–14:10 | Jason gặp Brian và Lori, nhắc chuyện Donnie và đi tìm anh ta; tình huống chưa kết thúc trong file. | Không áp một cặp đại từ cho cả Brian, Jason và Lori. Giữ lời chêm và mốc ngoài khung trong hàng đợi rà lại. |

Nguồn mốc: [cảnh](v2_00025-00026_scene_anchors.tsv), [câu đã hiệu đính](v2_00025-00026_verified_fixes.tsv).

## File 00027–00028

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00027 · 00:00–09:40 | Jason và Brian đi tìm Donnie, sau đó tìm Lori khi cuộc gặp đổ vỡ. | Tách lời gọi nhân vật, lời ngoài hình và chữ mục tiêu; không gán các câu chồng tiếng theo vị trí dòng. |
| 00027 · 09:40–11:14 | Brian nói Donnie đã chết và tuyên bố rút lui. Lori hỏi chuyện nghỉ hưu; Jason nói riêng với Cal sau đó. | Câu hỏi của Lori hướng tới Brian. Ghi lời tuyên bố của Brian, không suy công việc đã chính thức chấm dứt. |
| 00027 · 11:14–13:39 → 00028 · 00:00–02:30 | Lucia kể Andy nhắc tới luật sư có thể giúp chuyện Tommy; Lucia cũng để lại lời nhắn riêng cho Kat hỏi việc làm. Chưa có kết quả của cả hai việc. | Giữ anh–em khi Lucia nói với Jason; giọng “bà ơi” khi gọi Kat. Phân biệt hai đầu mối và tin nhắn Brian. |
| 00028 · 02:30–10:38 | Jason đi thuyền tới khu nhà đã cháy. Chủ yếu là tuyến đi, địa danh và mục tiêu trên màn hình; cuối cảnh còn nối. | Không biến chữ giao diện hay ứng viên nhận dạng mơ hồ thành lời thoại. |

Nguồn mốc: [cảnh](v2_00027-00028_scene_anchors.tsv), [câu đã hiệu đính](v2_00027-00028_verified_fixes.tsv).

## File 00029–00030

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00029 · 00:00–05:15 | Jason đi khỏi khu nhà cháy nối từ file 00028 và gặp Rainbow Ripple trên bãi. | Lời trêu hướng về Jason; giữ tên Snapmatic và không tự suy quan hệ. |
| 00029 · 09:58 → 00030 · 07:15 | Brian gọi Jason về Donnie. Jason vào nhà di động; có lời chào hộp thư thoại, lời nhắn riêng, lịch bay và nhóm người bên ngoài. Sau nhiệm vụ, Brian kể đã quen Donnie hơn hai mươi năm. | Tách thoại điện thoại trực tiếp với bản ghi âm, chữ nhiệm vụ và lời bên ngoài. Không tự chọn giữa các key trùng ở 00029. |
| 00030 · 10:39–11:20 | Lucia gọi Jason đang đi thuyền, hỏi về Cal và kể người nhà Cal đến tìm Jason. Jason trấn an Lucia và nhắc vụ Donnie. | Dùng anh–em cho đúng nhóm thoại đã khớp. Câu trấn an không xác nhận Cal đã ổn. |

Nguồn mốc: [cảnh](v2_00029-00030_scene_anchors.tsv), [câu đã hiệu đính](v2_00029-00030_verified_fixes.tsv).

## File 00031–00032

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00031 · 00:00–12:00 | Jason ở ngoài khơi, xem BuckMe rồi lặn lấy đồ từ hai điểm xác tàu; Brian nhắn đã trả tiền cho số túi trước đó. | Tách giao diện chuyển tiền, tin nhắn và thông báo đồ tìm được. |
| 00031 · 12:03 → 00032 · 01:15 | Thuyền gắn nhãn Sir Todd Bancroft gọi sang chỗ Jason đứng một mình; có nhắc Cameron. Jason gọi Kenton, sau đó mang đồ về cửa hàng cho Kenton xem. | Giữ lời gọi đầu không đánh dấu số người; không gán mọi biến thể cảnh cáo cho cùng một người. Cleared nói về đồ trục vớt. |
| 00032 · 06:42–11:41 | Jason và Lucia bàn chuyện Cal, định rủ đi câu cho khuây khỏa; ghé mua bia rồi đến gần nhà Cal. Có nhắc lại lời kể đã nói cho Cal về Donnie. | Tách lời trấn an và câu chuyện kể cho Cal khỏi điều xác nhận trên hình; chưa biết Cal sẽ phản ứng ra sao. |

Nguồn mốc: [cảnh](v2_00031-00032_scene_anchors.tsv), [câu đã hiệu đính](v2_00031-00032_verified_fixes.tsv).

## File 00033–00034

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00033 · 00:00–05:10 | Jason và Lucia rủ Cal đi câu. Trên thuyền, nhóm bàn về Donnie rồi nói rõ hơn với Cal; không có cảnh trực tiếp xác minh lời kể về cái chết. | Tách giả thuyết của Cal và lời trần thuật của nhóm; không dùng đại từ giống nhau cho cả ba. |
| 00033 · 05:10–13:04 | Cal hỏi Lu chuyện ra tù; cô nói vẫn đeo vòng. Cả nhóm làm cá ở bến, Cal hỏi Jason tính gì khi Brian giảm việc. Lucia rời bàn trước. | Tách lời về cá và lời về người; không biến ra tù thành đã hết giám sát. |
| 00034 · 00:00–03:40 | Jason theo Lucia ra trước nhà Cal. Lucia muốn về nghỉ, rồi nói Jason xứng đáng có công việc tốt hơn. Sau chuyển cảnh, Jason nhận cuộc gọi nhắc việc của Kat. | Chốt anh–em trong hai cue đã khớp; câu về công việc hướng tới Jason. |
| 00034 · 03:40–13:46 | Jason xem mục mua mồi câu, đi mua rồi ra khơi. Cal nhắn về món cá. | Tách tin nhắn, lời ở quầy và giao diện. Nối 00035 khi Jason còn trên thuyền. |

Nguồn mốc: [cảnh](v2_00033-00034_scene_anchors.tsv), [câu đã hiệu đính](v2_00033-00034_verified_fixes.tsv).

## File 00035–00036

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00035 · 02:45–03:45 | Kenton gọi Jason sau lần lặn, muốn xem đồ để định giá; tiếp đó gửi tin nhắn về áo. | Tách hai kênh liên lạc. Câu nói về khoản có thể thu được, chưa chốt tiền. |
| 00035 · 04:50 → 00036 · 01:40 | Jason cho WizzyJ!z đi nhờ thuyền. Wizzy nói xen với Jason và người xem livestream, rồi hứa trả tiền ở bến. 00036 hiện giao dịch BuckMe. | Phân biệt Jason với chat; your boy here là Wizzy tự xưng. Tách lời hứa và thông báo giao dịch. |
| 00036 · 02:45–11:24 | Jason ghé nhà sàn rồi tiếp tục lặn và trở lại bến gần cửa hàng đồ lặn. | Giữ lời nền, giọng ngoài hình và tiếng qua radio chưa khóa trong nhật ký QA. |

Nguồn mốc: [cảnh](v2_00035-00036_scene_anchors.tsv), [câu đã hiệu đính](v2_00035-00036_verified_fixes.tsv).

## File 00037–00038

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00037 · 00:00–05:00 | Jason trở lại Island Dreams mang đồ cho Kenton. Kenton định tìm khách mua, nói về giá ước tính. Todd và người đi cùng ghé tiệm. | Tách giá ước tính, tiền công tìm đồ và tiền thưởng; không ghép lời của cả nhóm thành lời Kenton. |
| 00037 · 06:44 → 00038 · 01:20 | Alan Coleman nhờ Jason chở đi tìm vợ là Janet. Họ hỏi ở Cheeky Mutineer và La Medusa; Alan kể chuyện Las Venturas rồi gọi điện lần nữa. | Tách chuyện kể và lời Alan lo có đòi tiền chuộc khỏi sự kiện đã xác nhận. Lời trả công ở ranh 2 file thuộc cùng một cue. |
| 00038 · 01:20–04:20 | Gặp Janet ở hồ bơi cạnh biển giữa nhiều người nói xen. Alan gọi Jason là người giúp cả hai rồi giục Janet rời đi. | Alan nói với vợ; freakin' nhấn lòng biết ơn Jason chứ không phải lời mắng. Không gán những câu chen ngang chưa rõ. |
| 00038 · 05:20–15:17 | Jason thao tác mục tiền gia đình, nhận cuộc gọi của Kenton và quay về nhà; cuối đoạn đứng cùng Lucia ở lan can. | Tách HUD, tin kho hàng, radio và thoại trực tiếp. Stick together là nhắc sát cánh trong chuyện khó; giữ cảnh mở sang 00039. |

Nguồn mốc: [cảnh](v2_00037-00038_scene_anchors.tsv), [câu đã hiệu đính](v2_00037-00038_verified_fixes.tsv).

## File 00039

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00039 · 00:00–01:25 | Câu Jason nhắc Lucia sát cánh nối nguyên từ lan can cuối 00038; sau chuyển cảnh hai người thức dậy ở nhà, nhắc Tommy, chuẩn bị việc và tháo vòng giám sát của Lucia. | Xác nhận cùng một cue ở ranh clip. Giữ anh–em cho thoại riêng đã khớp; tách giọng khách tới nhà và lời từ TV. |
| 00039 · 01:25–08:58 | Jason và Lucia đổi diện mạo, lấy túi ở trung tâm khách Grassrivers rồi bị giữ và hỏi cung. Có mã đổi tiếng Ý; phụ đề gọi Sergeant Galecki. | Tách chỉ dẫn giao diện, lời cặp đôi, người thẩm vấn và đồng nghiệp nói với nhau. Lời đe dọa nhắm cả Jason và Lucia. |
| 00039 · 08:58–16:40 | Góc chơi sang Lucia; Jason bị thương, gọi Lu đỡ dậy. Lucia lái thuyền và gọi Cal sau khi Jason nhờ đưa tới chỗ Cal. | Giữ đúng người gọi/người được nhắc; chưa truyền xưng hô sang các key lời thoại trùng mà chưa xác định biến thể. |
| 00039 · 16:40–21:14 | Cal giúp đưa Jason đi; Lucia quay về lấy đồ. Sau cảnh nhà cháy, cô thoát ra và gọi Andy ở cuối clip. | Phân biệt cuộc gọi Cal, lời Lucia xin người khác tới đón, tiếng ngoài hình và lần gọi Andy có tên xác nhận trên HUD. Nối clip 00040 ở lượt sau. |

Nguồn mốc: [cảnh](v2_00039-00039_scene_anchors.tsv), [câu đã hiệu đính](v2_00039-00039_verified_fixes.tsv).

## File 00040

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00040 · 00:00–04:43 | Andy trả lời cuộc gọi nối từ 00039 và đón Lucia. Lucia nói Jason đang ở viện, chưa muốn kéo bạn vào chuyện của hai người. Andy chở tới nơi và cho mượn đồ. | Lời từ chối nhờ thêm là cảm ơn Andy, không phải nói bạn làm đủ rồi với giọng trách. |
| 00040 · 04:43–17:25 | Cal chỉ chỗ Jason nằm. Lucia thấy thông báo của Cal về viện phí và BuckMe, vào ICU rồi đưa Jason rời viện. Jason biết mình kiệt sức và gọi Lu trực tiếp. | Tách tin Cal gửi khỏi lời Jason–Lucia; không mặc định tài khoản riêng. Giữ anh–em ở câu gọi Lu và lời Lucia kể chuyện ở nhà. |
| 00040 · 17:25–21:45 | Jason dưỡng thương ở chỗ trọ. TV đưa tin Grassrivers và bệnh viện nhưng chưa chốt liên hệ. Hai người mở túi, thấy tượng và vật trông như ổ cứng. | Tách bản tin và chuyện được kể khi nhận phòng khỏi sự kiện tận mắt; câu khắc trên tượng khác key lời đọc. |
| 00040 · 21:45–26:49 | Linda đổi người đối thoại từ Chester sang Lucia, đòi tiền thuê cộng 10% và giữ dây chuyền. Lucia ghé cửa hàng ALPHA rồi đi bộ ở Gellhorn. | Thêm 10% vì phiền phức là khoản thu thêm, không phải tiền công. Dây chuyền là đồ giữ làm tin. Nối 00041 theo Lucia. |

Nguồn mốc: [cảnh](v2_00040-00040_scene_anchors.tsv), [câu đã hiệu đính](v2_00040-00040_verified_fixes.tsv).

## File 00041–00042

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00041 · 00:00–06:12 | Lucia về phòng, thấy Jason vẫn đau và hỏi người ở trọ tìm thuốc mạnh hơn. Vicki lúc đầu nói mỉa vì tưởng cô là cảnh sát; sau đó Lucia nói rõ bạn trai bị thương. | Anh–em trong phòng; tách đối thoại hai người mới gặp ngoài cửa. Officer không phải cấp bậc. |
| 00041 · 06:12–15:46 | Vicki dẫn Lucia tới Delights, nói chuyện với Frankie, rồi giữ lời dẫn đi tìm Dunk. Lucia nhắc mình cũng có con và gọi Tommy. | Phân biệt lời trên sân khấu, lời quầy và vai người nói trong tranh cãi. Không suy nguyên nhân hay quan hệ từ câu nghe loáng thoáng. |
| 00042 · 00:00–01:39 | Hai người đi từ xưởng tàu tới tiệm rửa xe. Vicki kể muốn đón Jordy về ở hẳn. Lucia nói Tómas không ở cùng họ và đang được dì chăm. | Không dịch đại từ của Tómas thành người trưởng thành. Giữ đoạn Vicki hiểu lầm rồi Lucia giải thích. Câu về vai trò của Jason có lời dè dặt, không tự kết luận huyết thống. |
| 00042 · 01:39–13:27 | Sau các cuộc gặp ở tiệm rửa xe và xe kéo, Dunk hứa sẽ giúp. Vicki giới thiệu đầu mối Mo Watkins, Lucia nhờ cho xuống thị trấn rồi ghé Pearl Hair Salon. | Chưa coi lời hứa là giao thuốc. Tách thoại Vicki–Lucia, gợi ý bản đồ, nhãn chọn tóc và giọng người qua đường. |

Nguồn mốc: [cảnh](v2_00041-00042_scene_anchors.tsv), [câu đã hiệu đính](v2_00041-00042_verified_fixes.tsv).

## File 00043–00044

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00043 · 01:37–08:10 | Lucia tới Watkins Auto Parts theo lời Vicki. Người trong gara sửa cách gọi Moe thành Moses. Hai người bàn về xe; Moses cảnh báo không muốn bị để ý, rồi Lucia có xe cá nhân và ứng dụng Scooter Bros. | Giữ Moses khi ông sửa tên; heat trong cảnh là sự chú ý của cảnh sát. Tách lời nhân vật, thông báo, mô tả dịch vụ và tên app. |
| 00043 · 09:40–15:35 | Lucia để lại lời nhắn cho Jason về tiền thuê, chiếc xe và dự định kiếm thêm tiền. Cô ghé Bargain World rồi đến Eager Beaver. | Tin nhắn thoại xác nhận người nhận là Jason; giữ anh–em và phần khoản nợ chung. Linda đính chính chữ MORE của tin gửi trước. |
| 00044 · 00:00–03:38 | Cảnh Eager Beaver nối từ cuối 00043. Trên đường, Linda nhắn về chỗ cho vay ở Port Gellhorn. | Không gán tin nhắn Linda cho nhân viên Eager Beaver hay lời ngoài hình. |
| 00044 · 03:38–10:14 | Lucia tới nhà kho có xe cứu thương, sau đó là cảnh rượt đuổi. Cuối đoạn Lucia rời khu vực, mở bản đồ và quét xe ở bãi đỗ. | Chưa xác định hết ai nói câu nào khi xe di chuyển; tách gợi ý giao diện, lời hô và tiếng nền. |

Nguồn mốc: [cảnh](v2_00043-00044_scene_anchors.tsv), [câu đã hiệu đính](v2_00043-00044_verified_fixes.tsv).

## File 00045–00046

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00045 · 03:45–08:42 | Lucia tìm Tootsie trong vườn. Chủ bò gọi Tootsie là bò thi sắc đẹp, nói sẽ đăng chuyện và nhắc tới fan của nó. | Chủ đang khoe với Lucia về mình và con bò, không phải nói lời kính ngữ. Chỉ ghi lựa chọn đã thấy, không khái quát nhánh khác. |
| 00045 · 10:20–12:41 | Lucia về Starlet Motel trả tiền, đòi lại sợi dây chuyền Linda giữ làm tin từ 00040, rồi trở vào chăm Jason. | Dây chuyền là đồ phải trả lại. Đổi register từ Lucia–Linda ở quầy sang anh–em trong phòng. |
| 00045 · 12:41–15:03 | Lucia hỏi dì về Tommy và nhờ đừng cho người khác biết cô ở đâu. Sau đó cô gọi Dunk, hỏi ông đã kiếm được thuốc cho Jason chưa. | Dì–con chỉ áp dụng cuộc gọi gia đình đã khớp; Dunk dùng sis thân mật chứ không nói cùng huyết thống. |
| 00046 · 00:00–04:55 | Lucia ra bãi trọ, gặp Wyman và giúp thử chiếc xe đời 1967. Wyman gọi chiếc xe là cục cưng. Sau khi nhắc Linda là quản lý, Wyman bảo Lucia có thể nói rằng ông đứng về phía cô. | Câu về tới ngưỡng là thử vòng tua; không gán girlie cho Lucia. Tách phép gọi xe như người khỏi đại từ nói với Lucia. Cô ấy trong lời mỉa kế tiếp là Linda, không phải chiếc xe. |
| 00046 · 04:55–12:38 | Vicki nhắn hỏi về Dunk; Lucia đổi tóc ở Pearl Hair Salon, có thông báo BuckMe tên Wyman, rồi tiếp tục bằng Penumbra đỏ. | Tin hỏi không xác nhận đã có thuốc; tách tin nhắn, giao dịch, giọng NPC và menu. |

Nguồn mốc: [cảnh](v2_00045-00046_scene_anchors.tsv), [câu đã hiệu đính](v2_00045-00046_verified_fixes.tsv).

### 00047–00048 · Thử ATV, Rodgers Ranch và công việc của Moses

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00047 · 03:20–05:12 | Hai tay lái thách Lucia phóng ATV qua nhà bán đồ ăn; một người cho mượn xe của Sketch và định gỡ tiền bằng cách cược Sketch thua. | Lời thách và lời chịu thua mang giọng xóc, giữ cùng mức xưng hô trong cảnh này. Phân biệt lời của người ra kèo, Sketch và chữ hướng dẫn trên HUD. |
| 00047 · 08:00 đến 00048 · 04:46 | Từ quán ăn tới Rodgers Ranch; Lucia xem giấy miễn trừ, dùng ATM rồi tập ở trường bắn. | Chữ món ăn, gửi tiền và thông báo trường bắn là UI. Đừng gán thoại nền cho Lucia. |
| 00048 · 05:00–09:45 | Lucia tìm Crawler và giao Moses. Ông bảo giữ điện thoại để nhận tin khi có mối; về sau nhắn cho dùng gara ở phía bắc chỗ ông. | Tách thoại đối mặt ở xưởng và tin nhắn. Lời nói về Ron ngoài bãi chưa xác minh người nghe; hai biến thể câu giữ điện thoại chưa tách theo key. |
| 00048 · 09:45–14:09 | Lucia ghé Freedom Tattoo; cuối clip đang đi xe trắng lúc chạng vạng. | Cảnh nối 00049 theo hình và thời điểm, không suy diễn nhiệm vụ từ dấu bản đồ. |

Nguồn mốc: [cảnh](v2_00047-00048_scene_anchors.tsv), [câu đã hiệu đính](v2_00047-00048_verified_fixes.tsv).

### 00049 · Yosemite, Starlet Motel và cuộc hẹn của Dunk

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00049 · 00:40–03:20 | Lucia đối đáp với người lái xe kéo trước chiếc Yosemite vàng, sau đó tới Watkins. HUD có cuộc gọi Dunk. | Lời mất tiền là của người lái xe kéo nói với Lucia; không gọi cô là “anh”. Không gộp với biến thể khác. |
| 00049 · 06:02–13:20 | Lucia nghe lời chào thu sẵn của Dunk, đổi đồ ở Bargain World, rồi đi RydeMe về Starlet Motel. | Không dịch man trong lời chào thành cách Dunk xưng hô trực tiếp với Lucia. Thoại tài xế tách khỏi UI RydeMe. |
| 00049 · 13:40–15:45 | Jason khen diện mạo Lucia trong phòng 06. Ra hành lang, Lucia gặp Zach; hắn biết tên hai người nhờ nghe qua vách. | Giữ anh–em trong phòng, không kéo sang cuộc đối đáp với Zach. Câu đuổi Zach phản ứng hành vi rình nghe, không quy động cơ xa hơn. |
| 00049 · 20:55–22:03 | Hôm sau Lucia gặp Dunk, nhắc ông giúp và đi theo ông; hỏi nơi gặp “Bill with the Pill”. | Tiếp 00050 ở giữa cuộc trò chuyện; chưa ghi việc gặp Bill hay nhận thuốc trong 00049. |

Nguồn mốc: [cảnh](v2_00049_scene_anchors.tsv), [câu đã hiệu đính](v2_00049_verified_fixes.tsv).

### 00050–00051 · Bill, thuốc cho Jason và Howe Farm

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00050 · 00:00–03:40 | Nối 00049, Dunk đưa Lucia tới cửa hàng gặp bác sĩ Bill. Dunk nhận ra con chó và bảo Lucia tỏ vẻ bình thường. | Dr. B, Dr. Bill và Bill with the Pill được dùng trong cùng mạch gặp Bill; không tự gán cho tên khác ngoài cảnh. |
| 00050 · 03:40–17:20 | Chuyến xe có Bill và Dunk dẫn tới vụ lộn xộn. Lucia và Dunk rời đi với thuốc; Lucia đưa Dunk về nhà lưu động. | Giữ riêng giọng người trong xe và tiếng chồng ngoài hình. Câu hết pin giao tiếp là trò đùa của Dunk, không nói về điện thoại. |
| 00050 · 17:35–20:14 | Lucia mang thuốc về Starlet Motel cho Jason. Jason nói thuốc bắt đầu có tác dụng. Lucia rời phòng và sau đó lái Penumbra đỏ. | Anh–em ở giường bệnh; lời trên TV về Grassrivers không phải của Jason hay Lucia. Các câu trùng ở hai nhóm phụ giữ nguyên nếu chưa khóa được. |
| 00051 · 00:00–06:55 | Lucia gặp người lái máy kéo ở Howe Farm; lời kể về Stacy dẫn tới việc rải phân trước nhà. | Ở câu Let her rip, thao tác là rải phân. Không suy diễn lời kể của người lái thành sự kiện đã xác minh độc lập. |
| 00051 · 07:05–09:36 | Dunk gọi; Lucia cho biết Jason đã đỡ hơn. Dunk nói về số thuốc và phần tiền. Kết clip Lucia lại chạy Penumbra đỏ. | HUD xác nhận ai đang gọi. Không lẫn tên người được nhắc đến trong cuộc gọi với người đang nói. |

Nguồn mốc: [cảnh](v2_00050-00051_scene_anchors.tsv), [câu đã hiệu đính](v2_00050-00051_verified_fixes.tsv).

### 00052–00053 · Kyle McKittrick, tiền để dành và Lost Vista

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00052 · 00:40–05:20 | Kyle McKittrick bó tay, thuê Lucia lái máy bay phun phần ruộng còn lại. Ông nói về dâu, xin số và chuyển tiền. | Kyle đang nói với Lucia, không gọi “anh/ông bạn”. Người làm trước bỏ ngang; không phải anh ta làm Kyle gãy tay. |
| 00052 · 06:20–08:45 | Lucia xem khoản chuyển và tin nhắn; HUD xác nhận cuộc gọi cho Jason. Cô muốn anh khỏi hẳn rồi giúp lo việc. | Câu 0x13CD345A dùng anh–em tại đây; không gán xưng hô này cho NPC hoặc tin còn thiếu người gửi. |
| 00052 · 09:20–12:05 → 00053 · 00:00–04:20 | Lucia đi vào khu kho sau siêu thị rồi chạy về điểm nhận đồ của Dunk. | Các mô tả về tiền, đồ và điểm nhận là UI. Không gán cho Dunk những đoạn tiếng ngoài khung. |
| 00053 · 04:20–10:32 | Gợi ý trên bản đồ dẫn đến khu nhà lưu động Lost Vista. Lucia lấy vật phẩm Pills rồi về gần nhà Dunk; cuối đoạn xuất hiện tin nhắn gửi Dunk. | Khu nhà lưu động không phải bãi đỗ xe. Không kết luận vật phẩm giống thuốc đã đưa Jason. Biến thể The Lost Vista và lời NPC nền chưa khóa. |

Nguồn mốc: [cảnh](v2_00052-00053_scene_anchors.tsv), [câu đã hiệu đính](v2_00052-00053_verified_fixes.tsv).

### 00054–00055 · Jason hồi phục, Vicki và Thrillbilly Mud Club

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00054 · 02:37–05:00 | Tại Starlet, Lucia dìu Jason còn đau về giường. Sau một chuyển cảnh, hai người xem dữ liệu đã mã hóa và bàn giá trị của nó. | Anh–em trong phòng, câu chạy trốn/chạy thật là lời Lucia trêu Jason; dữ liệu có giá trị, không phải tiền sẵn trong thiết bị. |
| 00054 · 05:00–15:09 | Hai người nói về các lựa chọn kiếm tiền; đoạn Hank’s Waffles nối các cảnh ở nhiều cửa hàng. Sau hành trình buổi tối, cắt về cảnh thân mật trong phòng. | Trong xe lúc 13:00 giữ giọng trêu thân mật nhưng chưa gán giới người nói từ khung quay ngoài xe. Tiếng NPC và radio còn nhiều câu không khớp chắc. |
| 00055 · 00:00–01:45 | Hai người bàn chuyện đón con về. Vicki ghé phòng, nhắc Frankie và nói bóng gió về người bên trong. | Lucia nhìn Vicki và hỏi lại, không hỏi Jason đứng phía sau. Xưng hô chị ở riêng câu này; không suy vai trò huyết thống. |
| 00055 · 01:45–06:25 | Đi tới nhà ăn cùng Lucia, gặp Wyman. Jason tự nói là bạn trai cô; hai người bàn ổ cứng, Vice City và các lựa chọn trên bản đồ. | Nhà ăn ở cùng mặt sân. Hướng dẫn nắm tay là UI; cách Jason tự giới thiệu chỉ là bằng chứng theo cảnh. |
| 00055 · 06:25–15:35 | Dre’Quan gọi Jason; hai người tới Thrillbilly Mud Club, mua đồ, gặp nhóm lái xe địa hình và thuê xe. Kết lúc đang chạy xe máy đường đất. | Trêu về chuyện chia tay là lời Dre’Quan, không phải xác nhận sự kiện. Tên trên bảng là Thrillbilly Mud Club. Biến thể thoại nhóm đầu đường đua chưa khóa. |

Nguồn mốc: [cảnh](v2_00054-00055_scene_anchors.tsv), [câu đã hiệu đính](v2_00054-00055_verified_fixes.tsv).

### 00056–00057 · Sau cuộc đua Thrillbilly và lời hỏi thăm vết thương

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00056 · 00:00–04:30 | Lucia và Jason đăng ký tại Thrillbilly, đua hai vòng và gặp lại Billy sau đó. | Đùa xem hai người có về đích nguyên vẹn không; không gán gãy xe hay gãy xương. Lời khen đua có các key trùng chưa khóa. |
| 00056 · 08:15–10:15 | Linda từ Starlet gọi khi hai người đang đi xe. Sau đó Jason và Lucia theo mạch đám buôn thuốc tới một tòa nhà cũ. | Lời Linda nói với Lucia về Jason khác với lời hai người đùa Pilates/yoga. Đó không phải nơi họ đi tới. |
| 00056 · 10:20–11:19 | Bên cốp, Lucia hỏi vết thương; Jason nói mình còn may, Lucia trêu rồi động viên anh. Tin nhắn Kyle xuất hiện riêng trước lúc vào cầu thang. | Anh–em ở đoạn này; không đọc thông báo Kyle như lời đối thoại. |
| 00057 · 00:00–11:42 | Nối đúng cầu thang. Hai người qua các phòng tòa nhà; về sau xuất hiện lại cạnh xe đỏ và một căn khác. | Hướng dẫn chuyển túi là UI. Radio và nhiều lời ngoài hình còn mơ hồ, không gán người nói theo ASR lặp. |
| 00057 · 11:42–14:19 | Lucia đọc trang sổ Brooks. Cuối clip cắt lúc xe bán tải cam đang chạy khi trời chạng vạng. | Ghi chú viết tay là văn bản nhặt được, không phải lời NPC. Giữ dấu gạch sửa, định dạng xuống dòng và ký hiệu; tiếp clip 00058 từ cảnh xe. |

Nguồn mốc: [cảnh](v2_00056-00057_scene_anchors.tsv), [câu đã hiệu đính](v2_00056-00057_verified_fixes.tsv).

### 00058 · Avery Pawn, cuộc gọi của Vicki và Dunk’s Trailer

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00058 · 00:00–08:20 | Tiếp cảnh xe bán tải cam; về sau Dunk gọi đến và mục gặp Billy xuất hiện. | Không gán lời nói ngoài hình cho Dunk chỉ vì HUD báo cuộc gọi; tin nhắn và mục nhiệm vụ là hai loại thông tin riêng. |
| 00058 · 08:53–12:18 | Jason và Lucia ghé Avery Pawn. Lucia nhờ Jason lái; sau đó hai người bàn về Buck’s. | Anh–em đã xác minh ở câu nhờ lái; Buck’s mới là điểm dự định. |
| 00058 · 14:10–15:47 | Vicki gọi chung; sau đó Lucia nói với Jason Jordy là con gái Vicki và ít nhất nghiêm túc về chuyện tiền. | Chưa khóa các biến thể giống nhau trong cuộc gọi, cũng chưa kết luận hai người đồng ý. |
| 00058 · 17:00–17:42 | UI chuyển đồ gần Dunk’s Trailer; kết trên xe xám ban đêm. | Tiếp 00059 từ điểm này; không mặc định là mốc cốt truyện toàn game. |

Nguồn mốc: [cảnh](v2_00058_scene_anchors.tsv), [câu đã hiệu đính](v2_00058_verified_fixes.tsv).

### 00059–00060 · Đêm Quý cô tại Delights và cuộc gặp ở bến

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00059 · 00:00–03:05 | Từ xe xám, Lucia và Jason tới Delights. Lucia được vào, nói với Vicki ở quầy rồi liên lạc Jason. | Mục Gặp Billy trên bản đồ là nhánh riêng. Câu Đêm Quý cô có bản trùng; không đồng nhất key. |
| 00059 · 03:05–12:40 | Jason đến hậu trường rồi lên sân khấu. Có lời giới thiệu nhắc Mario; nhạc và đám đông xen với thoại. | Tách lời nhân vật trên sân khấu, lời hô dành cho khách và thoại riêng. Người biểu diễn phàn nàn vì không có người diễn thay khi có người quá liều. |
| 00059 · 12:40–20:12 | Hai người rời Delights, sau đó Jason thay đồ, gặp lại Lucia và nói đùa về màn diễn. Clip kết trên đường ban ngày. | Câu trêu về Mario nối bối cảnh sang 00060; không gộp với lời hô trong quán. |
| 00060 · 00:00–03:19 | Gặp một phụ nữ ở bến ven nước, nói về tiền; khi chỉ còn hai người, Lucia trêu Jason diễn riêng cho mình. | Anh–em có căn cứ ở câu đùa này; không áp xưng hô đó cho NPC ở bến. |
| 00060 · 03:19–11:21 | Jason chọn đồ ở sân bán đồ, qua Burnout Scooters rồi tới khu nhà thấp. Clip kết tại cửa căn bếp hồng. | Người bán nói về nhà nghỉ dưỡng, không phải nhà nghỉ. Tách UI thẻ sưu tầm khỏi thoại; câu nền cuối clip còn mở. |

Nguồn mốc: [cảnh](v2_00059-00060_scene_anchors.tsv), [câu đã hiệu đính](v2_00059-00060_verified_fixes.tsv).

### 00061–00062 · Tin nhắn Vicki, Brooks Boatworks và cây xăng 247

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00061 · 00:00–03:07 | Nối cảnh khu nhà, sau đó ghé khu bãi tạm giữ. Vicki nhắn cho cả Jason và Lucia về phần chia. Hai người bàn về nhóm buôn thuốc và kể chuyện hàng xóm cũ. | Đây là nhắn nhóm; không dùng đại từ số ít ở câu gửi phần. The cook thuộc hồi tưởng về chỗ nấu đá. |
| 00061 · 03:07–11:13 | Jason và Lucia tới Brooks Boatworks, xem tin Cal gửi, nhắc Ambrosia và Mattia. Clip kết bên bàn bi-a. | Nhận định về vụ việc là suy đoán của các nhân vật. Không khóa bản trùng từ một phụ đề. |
| 00062 · 00:00–08:35 | Nối trong xưởng, sau đó ra lại khu xe bán tải cam. | Tách giao diện khỏi tiếng ngoài khung; ASR không đủ xác nhận nhiều cue. |
| 00062 · 08:35–14:18 | Mở bản đồ ở Emerald Springs, tới cây xăng 247 rồi đi tiếp. Cuối clip, SUV tối chạy ban ngày. | Thẻ tin của Dunk phải giữ mức nghe đồn. Câu That's everything xác nhận đã lấy đủ, không phải chỗ đó trống. |

Nguồn mốc: [cảnh](v2_00061-00062_scene_anchors.tsv), [câu đã hiệu đính](v2_00061-00062_verified_fixes.tsv).

### 00063–00064 · Ổ cứng, Billy và cảnh trả phòng

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00063 · 00:00–04:12 | Từ SUV tối qua xe nhà di động của Dunk; sau đó Jason và Lucia nói bên xe về ổ cứng. Jason xin tự xử lý việc tiếp theo và Lucia đồng ý. | Thông báo BuckMe là UI. “Kế hoạch về hưu” là nói đùa; cặp cue `0x55F07A1C` / `0xE1C103E6` xác nhận anh–em trong riêng cảnh này. |
| 00063 · 04:27–09:52 → 00064 · 00:00–03:16 | Jason gặp Billy, có cảnh mô tô và nhóm nhắc EJ chưa tới. | Câu chấm điểm `0x437EAE80` đùa về tay lái. Chưa xác nhận danh tính một số người nói ngoài khung, không kết luận chuyện của EJ. |
| 00064 · 03:16–07:00 | Chuyển sang Lucia tại nhà nghỉ; có TV, đổi đồ, rồi đối thoại ở cửa về trả phòng. | Tách quảng cáo TV khỏi thoại phòng. Lời mời khách ghé lại `0x97A6A9B8` không dùng “cậu”. Hai key hỏi trả phòng còn trùng. |
| 00064 · 07:00–14:03 | Cảnh ở nhà nghỉ trở nên hỗn loạn; clip kết trên xe mui trần với Lucia và Jason. | Nối 00065 từ câu hỏi tiếp theo làm gì trong xe `0x21912A82`. Câu ngắn chồng tiếng và các biến thể ngoài khung chưa khóa. |

Nguồn mốc: [cảnh](v2_00063-00064_scene_anchors.tsv), [câu đã hiệu đính](v2_00063-00064_verified_fixes.tsv).

### 00065 · Tới Vice City, Jack of Hearts và căn hộ 201

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00065 · 00:00–02:51 | Jason và Lucia đi vào Vice City. Dre’Quan gọi, tự nhận Jack of Hearts là club của mình và mời ghé. | HUD và phụ đề xác nhận người gọi. Giữ câu nhại “hôm nay mệt rồi” và câu đùa về vũ công ở đúng mạch, không làm thành lời của Dre’Quan sau khi đã cúp. |
| 00065 · 02:51–09:10 | Dre’Quan đón hai người, dẫn qua club rồi giới thiệu Boobie. | `0x3357FA44` dẫn sang lời xác nhận Boobie ở trên lầu. “Club của tao” là lời Dre’Quan, không kết luận về quyền sở hữu từ đó. |
| 00065 · 09:10–12:10 | Rời club, tới căn hộ 201. Một người ví chỗ ở sắp tới như cung điện, rồi than chỉ muốn lên giường. | Câu ví là kỳ vọng trước khi thấy phòng; “bro” ở cầu thang là tiếng than thân mật, không dùng “ông bạn/tao”. |
| 00065 · 12:10–18:30 | Buổi sáng ở căn hộ, hai người bàn về tương lai, ổ cứng và chuyện hỗ trợ nhau. | Quảng cáo/phát thanh lẫn trong phòng không phải lời hai người. Tách lời bàn về thành phố khỏi UI, giữ câu đáp thân mật ở bếp. |
| 00065 · 18:30–21:16 | Jason gặp người gần tòa nhà rồi tới Crosstown Cutz. Kết ở giao diện chọn tóc húi cua. | Chưa khóa key trùng trong lời chào hoặc toàn bộ nhóm giọng hàng xóm. Nối 00066 từ tiệm tóc, không áp timeline cho nhánh khác. |

Nguồn mốc: [cảnh](v2_00065_scene_anchors.tsv), [câu đã hiệu đính](v2_00065_verified_fixes.tsv).

### 00066–00067 · Phòng thu, Honeycomb và trở lại căn hộ 201

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00066 · 00:00–07:53 | Nối từ tiệm tóc, Jason mua quần áo rồi quay lại Jack of Hearts. Dre’Quan làm việc với nhóm trong phòng thu. | Tách chữ menu, lời rap, lời góp ý và lựa chọn điệp khúc. Chỉ sửa những lời đã khớp phụ đề–key. |
| 00066 · 07:53–13:15 | Jason cảm ơn Boobie cho ở nhờ, rồi đi cùng Dre’Quan tới khu nhà. Dre’Quan bảo đồ trong căn hộ là của Vanessa và chỉ chỗ gọi là Honeycomb. | “Honeycomb” là biệt danh khu trong câu này; không đổi từ này khi nói về họa tiết. Câu về Vanessa không đủ để kết luận quan hệ pháp lý với căn hộ. |
| 00066 · 13:15–19:07 → 00067 · 00:00–05:40 | Jason gặp thêm người ở khu Honeycomb, về sau đeo ba lô đỏ đi cạnh Dre’Quan áo số 19. | Từng nhóm có giọng khác nhau; lời của người ngoài khung chưa gán, không dùng một cặp đại từ cho mọi người. |
| 00067 · 05:40–10:20 | Cuộc gọi với Lucia rồi trở lại căn hộ 201. Một vị khách đến xem ổ cứng; sau đó Jason nói với Lucia về việc trang trí. | HUD xác nhận cuộc gọi, nhưng câu trên đường về trùng hai key. Phân biệt lời TV với lời nhân vật, giữ sắc thái tự trêu của khách. |
| 00067 · 10:20–13:56 | Nói chuyện ở hành lang rồi ra xe tới Stockyard. Clip kết với Jason đeo túi trên đường có tường vẽ. | Câu hỏi về Boobie là hỏi tính người, không phải có nhìn rõ mặt không. Nối từ đúng hình cuối sang 00068. |

Nguồn mốc: [cảnh](v2_00066-00067_scene_anchors.tsv), [câu đã hiệu đính](v2_00066-00067_verified_fixes.tsv).

### 00068–00069 · Phòng tập, Stock 305 và đi tìm Charles

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00068 · 00:00–10:14 | Từ Stockyard, Jason tới phòng tập và thay đồ; sau đó Lucia dùng tạ và xe tập. | Tách lời NPC, tiếng gắng sức, tiếng bộ đàm và UI. Không gán mọi lời nền cho nhân vật điều khiển. |
| 00068 · 10:14–11:48 | Lucia ở cạnh xe trắng khi Jason nghe điện thoại. Trong xe, anh kể Boobie muốn anh lái xe; Lucia chọc về tay lái và Jason đùa đáp lại. | Các mốc `0x2DCA14B4`, `0x9B947047`, `0x7B4B2FB5` dùng anh–em trong cảnh này. Lời trước đó trên điện thoại là một cuộc trao đổi khác. |
| 00068 · 12:06–17:34 → 00069 · 00:00–01:32 | Đi qua khu tranh tường, chọn quần áo và kính ở Stock 305. Ra phố, Jason khen Lucia; cô kể hồi nhỏ mẹ mặc chung đồ và nhại lời mẹ chối. | Giữ ba vai tách biệt: Jason là người nghe, mẹ là người Lucia nhắc đến và là người xưng “mẹ” trong câu được nhại. Chỉ dùng căn cứ này cho các key của cuộc kể. |
| 00069 · 04:41–10:18 | Sau cảnh trong quán và màn hình nộp tiền, Jason gặp một nhóm trong căn hộ. Họ nhắc Charles và muốn Jason hỏi tin. | Không nhập tiếng nền của quán vào cuộc đối thoại. Lời kể về Charles là lời nhân vật; chưa xác minh hai key mời Jason lại gần. |
| 00069 · 12:45–15:24 | Từ cửa 209, Jason được chỉ xuống hỏi người làm ở tiệm. Cô ấy nói Charles có thể ở trại ven sông La Perle. Clip kết trên đường, Jason lái xe trắng. | Câu `0x2D3846A4` là đùa về nhiều người bị Charles nợ. Nối 00070 theo footage, không xếp vào một lịch chung cho mọi nhánh. |

Nguồn mốc: [cảnh](v2_00068-00069_scene_anchors.tsv), [câu đã hiệu đính](v2_00068-00069_verified_fixes.tsv).

### 00070–00071 · Tìm Charles, ghé chỗ Big Mike và hai cuộc gọi

| Video · mốc | Chuyện diễn ra | Lưu ý khi Việt hóa |
|---|---|---|
| 00070 · 00:00–04:26 | Từ lối có xe buýt, Jason tìm Charles tại tòa nhà dang dở. Anh cố trấn an Charles, rồi báo tình hình và manh mối mèo hồng qua điện thoại. | HUD xác nhận Tyrone. Túi và lọ là hai biến thể khác nhau; dù xác định được câu trong clip là túi, chưa khóa được key trong các bản trùng. |
| 00070 · 06:10–12:30 → 00071 · 00:00–01:36 | Sau cảnh bãi đỗ và club, Jason lái xe đỏ đi cùng Boobie. Boobie nói ghé Big Mike, chỉ Venture Apartments trên đường và trêu Jason về Lucia. | Là thoại giữa Jason và Boobie, không phải Jason–Lucia. Lời Boobie về người khác ghi như lời nhân vật, không dùng làm hồ sơ chung. |
| 00071 · 01:36–06:31 | Big Mike đưa nhóm xem chỗ ven nước còn đang làm. Sau đoạn trên nước, Jason trở lại cạnh xe đỏ. | “Có sân khấu, bàn DJ, cột múa” là mô tả bố trí dự tính. Phụ đề xác nhận hookahs là shisha, khác kết quả nhận dạng âm thanh. |
| 00071 · 06:31–10:18 | Boobie dẫn Jason tới một đầu mối trong cửa hàng. Người này nói có thể mua lại hàng với giá hợp lý. | `0x2B0807A4`: giữ đúng chiều mua bán. Không trộn lời qua lại của Boobie với đề nghị riêng hướng tới Jason. |
| 00071 · 11:09–13:40 | Cal gọi khi Jason ở We Have Shoes. Sau đó Dook gọi lúc Jason vào Little Cuba Souvenirs. | Hai cuộc gọi có HUD và bối cảnh khác nhau. Kết khi Jason còn nghe Dook cạnh giá bưu thiếp; nối 00072 từ đó. |

Nguồn mốc: [cảnh](v2_00070-00071_scene_anchors.tsv), [câu đã hiệu đính](v2_00070-00071_verified_fixes.tsv).

### 00072–00073: Little Cuba, lời hẹn của Brian, và Mia ở Hamlet

| Mốc trong clip | Cảnh và người đối thoại | Lưu ý cho bản dịch |
|---|---|---|
| 00072 · 00:01, 06:32–07:25 | Jason còn nghe Dook ở Little Cuba Souvenirs; sau đó Yasmani gọi nhóm với Jason và Lucia. Boobie đã đưa số. | Lucia vào cuộc gọi, không bước vào tiệm. Yasmani đổi sang tiếng Tây Ban Nha khi chào Lucia; nhãn chuyển ngôn ngữ và biến thể tách riêng. |
| 00073 · 02:51–04:27 | Brian hỏi Jason về Cal và hẹn ăn tối cùng Lori. Cạnh xe ở Furniture Liquidators, Jason kể lại cho Lucia; Lucia nhắc đồ mới của hai người và phòng ngủ chung. | Phân biệt Brian–Jason qua máy với Jason–Lucia trực tiếp. Dùng em và hai đứa mình ở lời Lucia có bằng chứng, không suy rộng sang cảnh khác. |
| 00073 · 07:28–08:46 | Mia gặp con gái Lucia ở quán; Pedro phục vụ. Hai mẹ con nói về Tommy và tấm ảnh dì Lorena gửi. | Mẹ–con trong các câu giữa Mia/Lucia, không dùng vai đó cho Pedro. Khi Pedro mang eCola, Mia xin nói chuyện riêng, Pedro đáp xin lỗi. |
| 00073 · 09:40–16:28 | Xem nhà ở Hamlet, Lucia phụ mẹ dọn chỗ bừa bộn. Khẩu hiệu từ lời quảng bá trên xe được Lucia nhắc lại để động viên Mia. Jason gọi Lucia ở sân. | “Bão Mia” là cách nói đùa về Mia, không phải bão thời tiết. Nối 00074 từ Lucia quanh căn nhà; không coi thứ tự clip là lịch chung của thế giới mở. |

Nguồn mốc: [cảnh](v2_00072-00073_scene_anchors.tsv), [câu đã hiệu đính](v2_00072-00073_verified_fixes.tsv).

### 00074–00075: Căn nhà ở Hamlet, cuộc gọi Lorena và chuẩn bị gặp Brian

| Mốc trong clip | Cảnh và người đối thoại | Lưu ý cho bản dịch |
|---|---|---|
| 00074 · 00:01–02:42 | Lucia báo dọn xong sân trước; Mia đưa con xem hồ bơi và nói thử lời quảng cáo. Hai mẹ con dọn nệm. Mia sau đó mở lời nhắn từ trại giam rồi hỏi Lucia. | Xưng mẹ–con lúc Mia trò chuyện với con; phân biệt lời rao và giọng phát từ điện thoại. “Tree trunks” là cách Mia trêu chân Lucia. |
| 00074 · 02:50–08:36 | Mia tự giới thiệu mình đang rao căn nhà với nhóm người ngoài, sau đó trở lại nói với Lucia ở xe xanh. | Bỏ cách gọi “con” khi Mia nói về buổi dẫn khách với nhóm người ngoài. Nhắc M7 trong đoạn hai mẹ con, không gán tên cho người chỉ xuất hiện trong hình. |
| 00074 · 08:48–09:43 | Lucia nói qua điện thoại với dì Lorena, kể về nghề của Mia, hỏi thăm Tommy và đề nghị gửi tiền. | Lucia xưng cháu với Lorena. Không gộp cuộc gọi này với lời nhắn skunk ape nghe ở đoạn sau. |
| 00075 · 00:10–10:50 | Lucia chọn kiểu tóc, tông trang điểm, sơn móng và hình xăm; đoạn sau chuyển sang Jason, cuộc gọi nhóm Yasmani và Rideout Customs. | Nhãn UI khác lời NPC; tên tông và sơn phải phù hợp danh mục. Các câu Yasmani có bản lặp, không suy variant chỉ từ chữ. |
| 00075 · 11:42–16:33 | Jason–Lucia chuẩn bị đi gặp Brian và Lori trong mạch Meet the Heders. Lucia khoe góc nhìn thành phố và bộ váy hồng. Cuối clip, hai người đang nói chuyện trong xe cam. | Xưng anh–em theo các lượt đã chứng minh ở căn hộ. Ý về tình báo Cộng hòa Dominica là suy đoán theo lời Cal; 00076 nối từ cuộc trò chuyện còn dang dở. |

Nguồn mốc: [cảnh](v2_00074-00075_scene_anchors.tsv), [câu đã hiệu đính](v2_00074-00075_verified_fixes.tsv).

### 00076–00077: Bữa ăn tại Effluvia, cuộc gọi về Pegassi và đường tới Capri

| Mốc trong clip | Cảnh và người đối thoại | Lưu ý cho bản dịch |
|---|---|---|
| 00076 · 00:00–01:12 | Nối chuyến xe cam từ 00075. Jason và Lucia bàn khả năng Brian giúp hai người; tới Effluvia, Lucia nói về taco cá và đoán Jason sẽ gọi bò với hải sản. | Xưng em–anh ở các lượt đã đối chiếu; đoạn taco được nhắc lại trong 00077. “Even before” nhấn mạnh cả trước khi Brian nghỉ hưu. |
| 00076 · 02:10–04:19; 07:57 | Lori chào hai người ở quầy Effluvia, Brian ngắt lời để họ có thời gian thở rồi mời đồ uống. Cả nhóm chuyển tới bàn. Đoạn sau Jason và Brian nói riêng bên lan can. | Giữ riêng giọng nhân viên và khách. Câu “mùa hè” là Brian hồi tưởng, không phải thuyết minh hiện tại. |
| 00076 · 08:45–cuối; 00077 · 00:01–01:20 | Port Vice City, các cảnh ở cảng chuyển sang chiếc Pegassi chạy đêm qua ranh clip. Nhắc Raúl, cuộc gọi không giải thích vì sao chiếc xe đặc biệt. | HUD Unknown và phụ đề trùng không đủ để gán người nói hay khóa biến thể. |
| 00077 · 03:40–04:20 | Lucia gọi Jason, kể chuyện bị ghi hình lúc lấy xe và hỏi Jason có lấy phần taco mang về cho mình không. Jason đáp có thể gọi món cho cô. | HUD Jason xác nhận cuộc gọi. Nguồn hình là phỏng đoán của Lucia; không ghi thành sự kiện. Taco nối lại chuyện tại Effluvia. |
| 00077 · 05:50–17:00 | HUD kết thúc cuộc gọi Cal xuất hiện ở căn hộ có TV; sau đó có UI laptop. Phần sau hai người đi Capri, cuối clip xe cam tới trước tiệm đồ cổ Evelyn Andrews. | Tách TV, cuộc gọi và đối thoại; nối 00078 ở xe cam sát vỉa hè. Các mốc là thứ tự trong bản quay, không phải trình tự chung của thế giới mở. |

Nguồn mốc: [cảnh](v2_00076-00077_scene_anchors.tsv), [câu đã hiệu đính](v2_00076-00077_verified_fixes.tsv).

### 00078–00079: Halifax giám định tượng, dạo Capri và lời hứa với mẹ Lucia

| Mốc trong clip | Cảnh và người đối thoại | Lưu ý cho bản dịch |
|---|---|---|
| 00078 · 00:01–03:46 | Jason và Lucia mang tượng đến Evelyn Andrews Antiques. Sau khi bị từ chối trong tiệm, Benedict Halifax nói riêng với cả hai ở cầu thang, đề nghị xem tượng đồng và đưa đồng hồ làm bảo chứng. | Giọng lịch sự hướng tới cả hai. Chuyện thừa kế từ chú giàu và giá trị bức tượng chưa được chứng thực. |
| 00078 · 05:10–17:48 | Cả hai thử đồ ở Nola rồi ở Hair by Clair. Ra phố, họ nói về Capri; sau đó Kenton gọi về các món đồ đã gom. Cuối clip hai người đi quanh khu quán. | Tên kiểu/biến thể của áo phân biệt với tên đá trang sức. Tách cuộc gọi Kenton và thoại NPC ngoài đường. |
| 00079 · 00:01–00:13 | Lucia nhắc tin nhắn số lạ, rồi phàn nàn bị quay; Jason đang ăn cùng cô. | Nối lời Lucia về việc bị ghi hình ở 00077. Raúl là suy đoán trong lời họ, không phải danh tính đã xác nhận của số lạ. |
| 00079 · 00:56–01:17 | Cạnh chiếc Schafter S cam trước Captain Bean, Jason nói với Lucia rằng anh muốn được mẹ cô chấp nhận, và hiểu vì sao mẹ lo cho con gái. | “She” và “your mom” trong lượt Jason là Mia. Xưng anh–em ở chuỗi trao đáp này; “hai đứa” chỉ Jason và Lucia. |
| 00079 · 07:20–11:33 | Sau gara Downtown, đoạn quay qua tiệm nữ trang rồi trở lại xe cam. Cuối clip HUD hiện tin nhắn Yasmani. | Không gộp tin nhắn của Yasmani với số lạ lúc đầu. Nối 00080 từ chiếc xe và HUD này. |

Nguồn mốc: [cảnh](v2_00078-00079_scene_anchors.tsv), [câu đã hiệu đính](v2_00078-00079_verified_fixes.tsv).

### 00080–00081: Chuyện nuôi Tommy, cuộc đua Yago và cuộc gặp Chase

| Mốc trong clip | Cảnh và người đối thoại | Lưu ý cho bản dịch |
|---|---|---|
| 00080 · 00:01–03:51 | Nối xe cam sau tin Yasmani; Jason tới gặp Yasmani trong tiệm. | Có cuộc trao đổi và món Yasmani tặng, không gộp tên món quà với vật phẩm Jason mang đến. |
| 00080 · 05:00–05:43 | Trên xe, Lucia hỏi Jason về khả năng mua nhà cạnh dì ở Liberty City để nuôi Tommy. Jason cho rằng vẫn quá gần. | Xưng anh–em cho các lượt đã xác nhận; đây là phương án đang cân nhắc, chưa phải quyết định. |
| 00080 · 06:10–10:54 | Hai người tới chỗ tụ xe, sau đó đua đêm và gặp Yago. Yago hỏi chuyện rồi nói muốn học lái. | Phân biệt lời đùa nhắm vào Jason hay Lucia và câu có nhãn tiếng Tây Ban Nha. Cùng lời không đủ chốt mọi biến thể. |
| 00080 · 12:45–cuối; 00081 · 00:01–01:17 | Lucia gặp Chase mặc bộ cáo; hai người tiếp tục trên xe màu sáng qua ranh clip. Chase nói về nhóm furry và Pest Control. | “Diệt Thú Hại” là tên gọi đơn vị hư cấu, không phải công ty diệt côn trùng; phân biệt lời kể của Chase với giọng loa cảnh sát. |
| 00081 · 01:49–09:10 | Chase và Lucia gặp Apex, Spirit và nhóm ở bãi xe. Chase giải thích Lucia đã giúp mình; nhóm gọi cô là Skinny. Họ nói chuyện về Shadow rồi cảm ơn Lucia khi tới nơi trú. | Nhánh có “she/her” và hình Lucia khóa c0042 lúc giới thiệu, không áp giọng này lên bản Jason. Skinny là cách gọi trong cảnh, Shadow vẫn là người họ nhắc đến. |
| 00081 · 13:20–16:58 | Mạch riêng sang tin nhắn số ẩn và Lucia ở xưởng xe. Kết clip trong xưởng cạnh cửa phòng sáng và tủ trên tường. | Nối 00082 từ cảnh này; giữ lời NPC ngoài hình và bộ đàm ở trạng thái chưa gán khi thiếu căn cứ. |

Nguồn mốc: [cảnh](v2_00080-00081_scene_anchors.tsv), [câu đã hiệu đính](v2_00080-00081_verified_fixes.tsv).

## File 00082–00083

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00082 · 03:30–05:08 | Lucia giao xe và gặp Randy lần đầu. Randy mời đồ uống và nói đã quen Raul từ lâu. | Randy gọi Lucia là cô trong cảnh này (836). Không đồng nhất Randy, Raul và các tin nhắn nặc danh khác. |
| 00082 · 08:50–10:30 | Đã đổi sang Jason; NPC cạnh xe cháy phàn nàn về Sahara, xin Jason ủng hộ. | Giữ giọng biện bạch, không nhảy từ tôi sang tao; đó là lời NPC, không phải sự kiện xác nhận (956). |
| 00083 · 00:20–00:48 | HUD Dook gọi Jason; Dook đang ở cùng Ty, hỏi về cơ sở vừa ngừng hoạt động. Jason nhắc Spin On This. | Tiệm giặt chỉ **bị nghi** là bình phong. Chỉ đối chiếu cụm khớp c0218; không đổi các nhánh khác. |
| 00083 · 02:37–17:16 | Jack of Hearts: Jason/Lucia đi tìm Dre; tách lời trong hậu trường khỏi nhạc. Sau đó Lucia gọi món, cả nhóm ăn rồi tới tiệc tối. | Câu phòng thay đồ trùng key; tiếng chồng chưa gán. Nối 00084 ở sân tiệc, Lucia áo xanh và Jason áo trắng. |

## File 00084–00085

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00084 · 00:00–05:15 | Tiếp cảnh tiệc tối; lúc Lucia vào nhà, TV, nhạc và khách nói chồng nhau. | Phụ đề 02:10 là “door”; nghe máy nhầm “dope”. Không gán lời nền theo người đứng gần. |
| 00084 · 05:30–06:45 | Jason và Lucia uống cà phê; Dre’Quan, thời ở Ambrosia, việc đón Tommy về và chuyện làm nhạc. | Bản nói rõ Tommy khác bản “thoát khỏi đời này”; đón Tommy về, không phải “có được” một đứa trẻ (753). |
| 00084 · 17:38–18:25 | Lucia gọi Jay trong câu về gấu bông và hỏi chuyện Boobie. Andy nhắn báo có nhà. | Không biến câu hỏi về Boobie thành sự kiện đã biết; không nhập tin Andy vào lời trong xe. |
| 00085 · 00:13–01:00 | Randy gọi Lucia, nhắc Jason ở ngôi ba. Họ nói đùa về CV; Randy khoe “mở cửa” theo nghĩa có quan hệ. | Dùng tôi–cô cho lời Randy với Lucia ở cảnh này; “hai người” trong lời nhận cả hai về phía mình. |
| 00085 · 01:48–11:19 | Lucia chọn lái xe, bàn riêng với Jason về ổ cứng, sau đó gặp Raul. Kết clip đang chở Raul trên xe van đỏ. | Lời thân mật Jason/Lucia khác lời với Randy/Raul. Tách biến thể cùng câu hỏi ở đầu cảnh; nối 86 từ xe van. |

## File 00086–00087

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00086 · 00:00–02:30 | Raul ở cùng Lucia và Jason trên xe van từ clip 85, sau đó cả ba nói chuyện ở điểm dừng. | Raul nói với hai người, không mặc định chỉ một người (1106). Tách lời Team Decoy và lời đáp của Jason/Lucia. |
| 00086 · 03:28–04:35 | Hai người bàn chuyện tin Raul tới đâu và chưa nên tiết lộ ổ cứng. Sau đó chuyển sang cảnh đua. | “Put the brakes on” là ẩn dụ, không phải thao tác lái xe (1093). Tách câu đời thường khỏi UI đua. |
| 00087 · 00:31–02:24 | Dre’Quan gọi về bài nhạc và chuyện Snapmatic; cuộc gọi Raul sau đó nêu Courtyard Bar, Stockyard. | Phụ đề đối chứng c0271, không đổi c0098. Không gộp tên và lời hai cuộc gọi. |
| 00087 · 07:10–11:31 | Jason đưa dây chuyền ở quầy, nghe giới thiệu Nico; sau đó cắt qua Raul–Lucia ở quán và Jason–Karim ở bãi thuyền. | Nico được nhắc tới, không phải người nói tại quầy. Tách các cảnh song song; tiếp clip 88 tại tuyến Jason–Karim, đối chiếu lại khi cắt sang quán. |

## File 00088–00089

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00088 · 00:50–01:15 | Raul hỏi Lucia về Liberty City, việc hai mẹ con chuyển nơi ở và khả năng nói tiếng Tây Ban Nha. | Raul xưng tôi, gọi Lucia là cô. “She” trong lời đoán chỉ mẹ Lucia; đừng biến phỏng đoán của Raul thành tiểu sử (1104). |
| 00088 · 02:10–14:45 | Cắt giữa Jason và Lucia, đoạn tàu và nước; sau đó Lucia cầm điện thoại khi HUD hiện Andy. | Giữ nhãn chuyển tiếng và phân biệt HUD, lời ngoài hình, người nghe tại chỗ và người nói trên điện thoại. |
| 00088 · 17:25 → 00089 · 00:29 | Jason và Lucia nói đùa về dơi và gián, xen ký ức lớn lên ở nơi đầy gián. | Bám hai con vật, không lẫn “rat” nghĩa kẻ chỉ điểm ở đoạn khác; tránh tự gán đại từ khi khung hình đã rời người nói. |
| 00089 · 01:28–14:36 | Tiệm tóc Au Courant, thử đồ Slinger, quầy kem Milk King, rồi sang khu công nghiệp. | Tách tiêu đề UI khỏi câu thoại. Giữ “Muy bien” trong câu đổi tiếng. Nối 90 từ Jason đeo túi đỏ trong kho có đèn tím. |

## File 00090–00091

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00090 · 00:00–04:45 | Nối Jason trong kho ánh tím, rồi Jason và Lucia đến ga-ra bằng xe máy. | Mục đăng ký xe và thông báo đồ là UI. |
| 00090 · 05:55–06:57 | Cuộc gọi lại trong lúc hai người đi xe máy; câu về góp ý là châm biếm bên kia đầu dây. | Giọng chửi nhắm vào người gọi, không áp sang hội thoại của cặp đôi. Một số key giống nhau chưa phân nhánh. |
| 00091 · 02:58–03:21 | Hai người nói về nhà thuyền của Raul và đùa về dân ở thuyền tại Key Lento. | Tách câu châm chọc/suy đoán khỏi dữ kiện nhân vật; c0042 và c0043 còn trùng. |
| 00091 · 08:10–10:50 | Raul giới thiệu Andrea và Karim với Jason/Lucia. Andrea phụ trách các vụ lừa; lời về Karim quen người mới sau vài năm là trêu. | “Operators” chỉ người trực tiếp làm việc, không phải vận hành máy. Giữ lượt chào riêng và không gán lời nhóm cho người chỉ hiện trong khung. |
| 00091 · 11:32–12:58 | Jason và Lucia trao đổi, trêu nhau bằng “bro”, cạnh xe vàng và xe bạc ở sân. | Giữ nhịp nhại xưng hô, không coi đây là cách gọi phổ quát. Nối 92 từ sân xe. |

## File 00092–00093

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00092 · 00:00–11:45 | Nối trực tiếp từ sân xe vào chuỗi nhiệm vụ Fleeca, Jason và Lucia còn đi cùng nhau. Câu đùa về lông mi và buồng tắm trại tạm giam là chuyện kể trên xe giữa hai đoạn nhiệm vụ. | Tách lời trên xe, lời qua máy, tiếng nền và HUD; không chọn variant theo ASR đơn lẻ. |
| 00093 · 01:30–04:16 | Về căn hộ; Valentina tự giới thiệu với Jason và Lucia. “Ngân hàng” là biệt danh trong tin nhắn Raul, được nhắc lại khi gặp mặt. Sau khi Valentina đi, Lucia nói đùa thân mật với Jason rằng cuộc sống cùng anh rối ren nhưng không nhàm chán. | Giữ biệt danh bằng ngoặc kép, tránh xưng “cưng” với khách mới gặp. Câu tự trào của Lucia không phải trách Jason làm hỏng việc. |
| 00093 · 04:30–13:25 | Căn hộ có tiếng TV và thông báo điện thoại. Sau đó hai người ra ngoài, lên xe vàng, ghé cửa hàng; có giao diện chuyển tiền. | Tách âm TV, hội thoại trực tiếp, tin nhắn và UI. |
| 00093 · 13:48–14:00 | Trên xe vàng, cặp đôi nói về việc Tommy ở nơi an toàn, có người thương; một người bày tỏ đồng tình và sẵn sàng giúp. | Nối câu điều kiện giữa patch 866 và 868 theo c0451. Không áp sang biến thể c0104. |
| 00093 · 14:10–14:54 | Kết ở cảnh xe vàng ngoài phố; điểm nối kiểm lại ngay đầu 00094. | Không coi số thứ tự file là mốc thời gian của thế giới mở. |

## File 00094–00095

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00094 · 00:00–05:25 | Nối từ xe vàng cuối 00093, rồi theo Lucia ở xưởng ven nước. | Phân biệt tiếng NPC, HUD và âm thanh nền; không dùng nhận dạng tự động để gán tên. |
| 00094 · 10:25–12:06 → 00095 · 00:00–00:48 | Hai người ghé cửa hàng trước khi Randy gọi. Đầu 95, Lucia cầm máy, Jason đứng trước mặt nhưng không phải giọng đầu dây. | Duy trì danh tính Randy qua đoạn cắt; các nhóm có câu giống nhau vẫn chưa chốt biến thể. |
| 00095 · 01:44–01:53 và 12:47–12:58 | Benedict Halifax chào qua hộp thư thoại; lời chào lặp lại. | Giữ nhịp bông đùa của cách đánh vần, không tách thành nhân vật khác hay cuộc nói chuyện trực tiếp. |
| 00095 · 02:48–02:58 | Jason và Lucia nói đùa trong xe vàng; hai lượt “chút” dẫn đến một túi. | Giữ nhịp đối đáp và hình ảnh cái túi, không tự đổi sang cặp xưng hô xa cách. |
| 00095 · 09:55–10:25 | Tại ga-ra, câu về cột đèn là lời chọc; sau đó nhóm xem bảng WANTED ghi tên xe. | Diễn đạt thành đâm xe vào cột đèn và xác định “board” là bảng danh sách xe. |
| 00095 · 13:10–13:48 | Hai người qua dãy quầy; có giao diện bản đồ cuối clip. | Đối chiếu đầu 00096 trước khi nối thêm thoại; không suy thành mốc cốt truyện cố định. |

## File 00096–00097

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00096 · 00:00–02:58 | Nối khu quầy mua sắm; Lucia thử kính râm, rồi cả hai thử tóc tại Bellissima. | Phân biệt nhãn phụ kiện, kiểu tóc và lời nền; thống nhất kính râm gọng chữ nhật. |
| 00096 · 03:10–09:10 | Top Fun Drones là một hoạt động đua trong game; sau đó người chơi mở bản đồ và nhận cuộc gọi Yasmani. | “Meet Dre’Quan” là mục tiêu trong menu, không phải lời thoại. Giữ dấu chuyển tiếng Tây Ban Nha theo phụ đề. |
| 00096 · 11:32–13:12 | Jason đang chờ; điện thoại phát video TMi, trong đó Vypertec-100 tự xưng The Rage God. Sau video mới trở về nhóm ở ngoài đường. | Tách người trong video khỏi người đang đứng cạnh Jason. Không coi âm thanh phát lại là trao đáp trực tiếp. |
| 00096 · 14:45–16:28 → 00097 · 00:00–01:26 | Jason ở sự kiện giày ERIS/DWNPLY; lời khách, người giới thiệu hàng và nhạc cùng vang. Sau đó hỏi mua đôi giày Work Forever từ người cầm túi. | Giữ tên mẫu, nhận sắc thái chào mời/khoe hàng, không mặc định tao–mày khi người bán chưa đối đầu. Watermark không phải tên của NPC. |
| 00097 · 02:28–11:00 | Từ lời rủ xin chữ ký sang cảnh lounge Jaguar rồi xe tím. Lời qua điện thoại căng thẳng, xen thoại trong xe. | Mức tục phụ thuộc người nghe và nhánh; không áp lời chửi qua điện thoại cho cuộc đối thoại với Jason. |
| 00097 · 12:50–17:35 | Jason thử mẫu xăm, mở bản đồ, rồi ra đường ban đêm. Kết trong bãi đỗ. | Loaded Dice và Five-Flower Bunch là nhãn mẫu xăm; nối 00098 từ hình ảnh đầu clip, không mặc định liền mạch. |

## File 00098

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00:00–03:59 | Nối Jason trong bãi đỗ ban đêm cuối 00097. | Tách radio, chữ nhiệm vụ và người đang được điều khiển. |
| 04:10–04:34 | Jason gặp Randy trực tiếp ở ga-ra; Randy thanh toán, nói xe chỉ xước nhẹ rồi trả lời cộc về bảng xe. | “My guys” là thợ bên Randy; câu đáp không phải lời nhờ vả. Không lẫn với cuộc gọi Randy–Lucia ở 00095. |
| 06:26–07:11 | HUD xác nhận Lorena gọi Lucia. Lorena biết ơn phần giúp đỡ, kể chú Diego có thêm vài ca và Tommy được chơi với các trẻ khác. Lucia nhờ dì hôn Tommy hộ. | Dì–con trong nhóm c0585. “A few” là vài ca làm; người luôn cười là Tommy. Không gán chuyện vợ chồng qua quảng cáo cho gia đình này. |
| 07:30–17:32 | Lucia thử đồ ở Suburban; sau đó gặp Jason trong sảnh SNB. | Nhãn áo/màu là UI, không phải tên người hay lời nói. Nhiều lượt nói song song ở sảnh còn chờ xác minh. |
| 17:40–19:36 | Cặp đôi trong xe vàng, sau đó xuống ở khu dân cư. Cuối clip Lucia ở gần cửa. | Nối hình ở đầu 00099 trước khi gom các lượt thoại; số thứ tự clip không phải thời tuyến thế giới mở. |

## File 00099

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00:00–02:35 | Nối từ căn nhà cuối 00098; Lucia nói chuyện với Nicole Park, người phản ứng vì bị bất ngờ. | Tên Nicole có trong thoại và mục tiêu. Câu đầu phòng có biến thể gần nhau; không tự chốt bằng một bản ASR. |
| 03:14–04:34 | Jason và Lucia nói riêng trong xe vàng về lòng tin rồi nhắc mốc Tommy đi mẫu giáo. | Lời dè dặt vì từng tin nhầm; mốc gia đình là điều hai người hẹn nhau, không phải việc đã xảy ra. |
| 05:08–07:55 | Nicole nói chuyện với nhóm; lời nhận xét tóc muối tiêu nhắm vào người trước mặt. Câu ‘I like breathing’ là lời đáp khô về giữ mạng. | Giữ giọng Nicole sắc nhưng không mặc định thân mật; tách thoại ngoài khung. |
| 08:10–13:25 | Sau cuộc gặp, có bản đồ/mạng xã hội và hội thoại trên xe. Câu về Hank’s Waffles là hồi tưởng của cặp đôi. | Không gán lời của Jason/Lucia cho video hay bài đăng mở trên điện thoại. |
| 13:40–15:42 | Cuộc gọi Raul, rồi Jason gặp người áo ba lỗ ở quán. | Hai nguồn thoại riêng. |
| 16:10–19:45 | Trò chuyện về đua xe, vào Euroform Automotive và xem xe đã đổi ngoại hình. | ‘Looks’ nói về tem và kiểu xe; phân biệt màn hình cấu hình xe với lời thoại. |
| 20:32–22:56 | Người đi cùng kể đã mất hai anh em, sau đó có một khoản tiền; cuối clip đang đua. | Giữ lời kể theo nhân vật, không nói rõ nguồn tiền hay thứ bậc anh em; nối 00100 từ cuộc đua nếu hình đầu xác nhận. |

### Gameplay v2 · 00100
- **00:00–07:08 | Cuộc đua và lời sau cuộc đua:** Mở đúng từ xe đua có tem và đèn gầm cuối 00099. Người đi cùng kể về hai anh em và nói đua xe giúp mình có việc làm. Khi đã đứng cạnh xe, anh ta coi một lần phối hợp ăn ý là gắn bó cả đời; Jason nhắc mới quen. Câu “slow down” là bảo bớt làm quá, không phải bảo giảm tốc (813:0x3909CAB8; 812:0xA1BFA1C6).
- **13:50–19:40 | Jason và Kirk:** Kirk áo đỏ nói về Mr. Mangrove (một Skunk Ape, theo lời Kirk), rồi cùng Jason vào rừng tìm dấu vết. Jason kể đã thấy thứ gì đó ăn thịt hươu sống bên đường; câu không xác nhận con hươu còn sống (826:0x098A9A86). Đừng xem các giả thuyết của Kirk là sự kiện đã kiểm chứng. Cuối clip cả hai còn ở cạnh cây có dấu hiệu; đối chiếu đầu 00101.

### Gameplay v2 · 00101–00102
- **00101 · 00:00–03:00 | Jason và Kirk:** Nối đúng cảnh trong rừng. Kirk gọi Jason tỉnh lại rồi nói cần trấn tĩnh, nghĩ lại và sẽ liên lạc (826:0x4B74AC40). Lời về Mr. Mangrove vẫn là lời nhân vật kể.
- **00101 · 06:54–08:24 | Skeeter’s:** Brian nói với cả Jason và Lucia. Chi tiết ly mojito không cồn là câu đáp mỉa; Brian nói mình đã đứng ra giúp cả hai rồi tự chuốc rắc rối (685:0x5C57A3F7 và 0xDC2E239E). Brian nhắc Raul và Pilot Pete. Cảnh sau ở sân bay có nhiều giọng chồng, không gán chỉ từ vị trí dòng.
- **00101 cuối → 00102 · 00:04 | Lucia và Felipe:** Nối cảnh gara cạnh xe. Felipe tự giới thiệu là tài xế; cách nói “baby” không đủ để xác định quan hệ. Giữ phân biệt với cuộc gọi Raul sau đó.
- **00102 · 02:37–04:16 | Lucia gọi Raul:** HUD hiện tên Raul. Lucia hỏi phần cho cả hai; Raul nói 15%, không phải 50% như một lượt nhận dạng tự động. Nhiều dòng nguồn trùng nhau, chưa cập nhật xưng hô hàng loạt.
- **00102 · 12:10–18:16 | Jason ở điểm đua:** “New route” là cung đường đua mới; “rides you can use, not for free” là xe cho dùng có phí (655:0xEAD767AB, 0x7B4FB426). Cuối clip xe cam sọc đen ra bãi cỏ, kiểm điểm nối 00103.

### Gameplay v2 · 00103–00104
- **00103 · 01:30–02:28 | Nhân viên Sahara và Jason:** Mở ở bãi cỏ nơi 00102 kết thúc. Nhân viên bực vì xe giao hàng gặp trục trặc, nhờ Jason chuyển ba gói cuối rồi chụp ảnh xác nhận. Lời nhân viên nói với Jason và giọng quản lý tự động của app là hai nguồn riêng (945:0x5FA1D431; 946:0x14BC7A69).
- **00103 · 07:40 | Cửa nhà:** Người ở trong nhà thấy Jason không mặc đồng phục Sahara nên nghi anh giả làm người giao hàng (946:0x002C3850). Lời nói về tần suất qua nhà là lời nhân vật kể, không phải quy luật của trò chơi. 00104 mở tiếp ở sân căn nhà tường vàng khác, nơi Jason dừng cuối 00103.
- **00104 · 02:25–03:34 | Giao hàng xong:** Nhân viên gọi cảm ơn vì ảnh cuối giúp giữ việc. “Saved my ass” là thoát nguy cơ bị sa thải, không phải được cứu mạng. Các dòng c0023/c0024 trùng lời nên chưa gán một key riêng.
- **00104 · 07:46–08:52 | Boobie gọi Jason:** HUD xác nhận Boobie, không phải người ngoài cửa hàng. Họ nói về tiền và công việc; “real money” là kiếm được khoản đáng kể (870:0xA637BDF0). Cuối clip Jason đi bộ gần bờ nước, đối chiếu đầu 00105.

### Gameplay v2 · 00105–00106
- **00105 · 00:00–02:40 | Tiệm đồ lặn và trên thuyền:** Jason hỏi Kenton. Đoạn kẹo gừng đặt ngay trước lời giải thích thấy nôn nao, không phải mất thăng bằng vật lý. Cameron hỏi trợ cấp thôi việc; người kia nhắc đến di sản, rồi có câu đùa lấy di sản trả tiền nhà (819:0xDE0E0547, 0xFEF74719, 0x05B27AF9; 820:0xA2A30E72).
- **00105 · 20:16–21:13 | Kenton gọi:** HUD và phụ đề xác nhận Kenton gọi cảm ơn Jason rồi mời ghé tiệm (819:0x058A3853). Clip kết ở xe mui trần trắng lúc chạng vạng và 00106 nối đúng cảnh đó.
- **00106 · 01:25–02:54 | Nicole với Jason và Lucia:** Trong chỗ làm việc, Nicole nhận xét về việc quen chỗ mới, không phải hòa nhập một cộng đồng (694:0x6D464B44). Đoạn Jason/Lucia trêu nhau sau đó ở trong xe; không áp xưng hô sang thoại của Nicole hay Kareem.
- **00106 · 09:18–12:36 | Liza và đoàn quay cạnh hồ bơi:** Câu hỏi ban đầu nghe như hỏi người trông hồ bơi; sau đó Jason đứng trong cảnh quay (694:0xB1AE1370, 0x6F5788FF). Samantha và Rodney là tên trong phần diễn, không tự gán sang người ngoài cảnh quay. Đoạn kết Jason vẫn cạnh hồ bơi; đối chiếu đầu 00107.

### Gameplay v2 · 00107–00108
- **00107 · 00:00–03:14 | Đoàn quay cạnh hồ bơi:** Nối 00106. Lời chỉ đạo máy quay và diễn xuất không phải lời của vai diễn (694:0x5DA80767, 0xCEEF4AFB; 695:0x293DA9E9).
- **00107 · 08:28–13:26 | Nicole:** Câu hỏi chen lời hướng tới Gil trên điện thoại, không phải Jason đang ở cạnh (695:0xFE3DA8E2). Khi gọi xong Nicole mới nói trực tiếp với Lucia.
- **00107 · 15:46–16:28 | Lorena và Lucia:** HUD Lorena, không phải Mia. Dùng dì–con khi nói về tiền gửi, cuộc gọi của ngân hàng và lời nhắn thương thằng bé (865:0x8D62167C, 0xA4C61A3B; 868:0x7E7A78AD). Không lấy “trúng số” trong lời Lorena kể làm sự kiện đã kiểm chứng trong cốt truyện.
- **00108 | Từ cửa hàng tới buổi quay đêm:** Nối cửa hàng quần áo 00107; sau Clip & Fade, đổi sang Jason. Ở điểm hẹn, lời “be a fan” là vế chế giễu đối phương (758:0xC277026C). Khi giao diện phát trực tiếp xuất hiện, tách bình luận khỏi thoại nhóm và phụ đề. Cuối clip nhóm đứng gần xe trong đêm; đối chiếu đầu 00109.

### Gameplay v2 · 00109
- **00:00–00:45 | Nhóm bên xe tím:** Nối đoạn cuối 00108; lời nhiều người nói chồng. Không suy danh tính từ giọng ngắn hoặc phụ đề gần nhau.
- **03:12–03:50 | Mia gọi Lucia:** HUD xác nhận Mia, không phải Lorena như ở 00107. Lucia hỏi mẹ có cần con phụ tiền thuê văn phòng; Mia rủ ghé để hai mẹ con làm gì đó cùng nhau và nói về nghề môi giới (865:0x7DD726F5; 870:0xC4B4B4AB; 871:0xD6F0D923).
- **07:35–17:10 | Evelyn Andrews Antiques và motel:** Jason/Lucia tìm Halifax về pho tượng từng đem cho ông xem. Bên ngoài phòng, Halifax nói đã định giá tượng nhưng chưa có gì chứng minh nó từ đâu mà ra (679:0x62F5ACB4), không nói tượng là đồ giả. Lời về người mua và người đang giữ tượng là lời Halifax, chưa xác nhận trong cảnh.
- **Cuối 00109:** Jason áo sáng và Lucia đứng ở hiên gỗ cạnh nhà ven rừng ban đêm; kiểm điểm nối 00110.

### Gameplay v2 · 00110
- **00:00–01:30:** Jason áo xanh sáng, cầu gỗ và mặt nước tối nối cảnh ven rừng.
- **01:44–04:10:** Thiền ở bến nến, HUD nút bấm. Trong đó có lời về việc đã qua và lời xưng hô trang trọng với cô Caminos. Người hiện hình không mặc định là người nói. (769:0x5977F1D7;770:0x7C8C06C0,0xB0A66EF4,0x9E69CA7B)
- **04:30–06:40:** HUD thiền chuyển sang Jason; sau đó Bandito là tên xe hiển thị riêng trong bản đồ/mục tiêu, không phải người. (835:0x48F75FFD)
- **16:20–16:42:** Moses nói đùa với người giao xe trong xưởng; bên ngoài Lucia hỏi Jason đã đem xe qua chưa, Jason xác nhận Moses đã nhận xe. Tách thông báo BuckMe mang tên Moses khỏi thoại. (792:0x4C94EA61;1021:0xB1C09995;990:0x22BDBF39)
- **23:07–25:43:** Chuyển quyền điều khiển sang Lucia trong khu nhà; cuối clip ở cạnh hàng rào ngoài sân. Kiểm điểm nối 00111.

### Gameplay v2 · 00111–00112
- **00111 · 03:54–04:50:** Boobie gọi Lucia, tự xưng Mr. Dream Maker. Lucia nhại biệt hiệu; lời mời là tới CLB nhảy, không phải lời mời tuyển Cellerica ở cảnh sau.
- **00111 · 08:19–10:46:** Andy giới thiệu Bailey với Lucia và giải thích Pillar là người dìu dắt. Lucia đến giúp giao hàng, không đồng ý gia nhập. Manifestick là tên sản phẩm; các công dụng do nhân vật quảng cáo.
- **00111 · 11:45–12:55:** HUD Jason trên điện thoại khi Lucia kể chuyện nhà Andy và việc giao hàng. Jason nói đùa đừng mời chào mình. Chưa chọn variant nếu câu giống nhau và không có khóa phân biệt.
- **00111 · 13:16–14:38:** Lucia giao thùng Cellerica cho nhóm đọc sách. Shiela và chuyện vợ truyền thống là nội dung họ đang bàn, không phải nhân vật nhận hàng.
- **00111 · 15:20–17:09:** Chuyển sang Jason; đến khu bến rồi rời bờ bằng tàu mui xanh.
- **00112 · 00:00–07:20:** Jason trên cùng tàu. HUD dưới nước cho thấy Urca de Santa Sierra và trạng thái Complete; giữ nguyên tên riêng, không gán một key UI từ hình đơn lẻ.
- **00112 · 08:10–13:39:** Trở lại tàu, có giao diện tin nhắn riêng, rồi lặn lần nữa; cuối clip vẫn dưới nước. Không tính nhận dạng âm thanh thưa là kiểm hết chữ HUD.

### Gameplay v2 · 00113–00114
- **00113 · 02:02–02:19:** HUD Andy; hỏi nhóm đọc sách đã nhận hàng thế nào rồi nhờ Lucia giúp thêm. Không gộp với câu Jason nói ngoài cuộc gọi.
- **00113 · 08:41–10:36:** Jason và Lucia trên tàu nhắc nhà cũ, cũi Tommy và chuyện Mattia; tưởng tượng sống trên thuyền và dạy Tommy câu cá. Không coi đó là kế hoạch đã thực hiện.
- **00113 · 12:14–13:13:** Lucia tự giới thiệu với Kenton tại Island Dreams. Kenton nhận đồ tìm được, rồi kể chuyện quái vật biển; Lucia đáp trêu, không khẳng định chuyện kể là thật.
- **00114 · 00:24–01:10:** Lucia nói với Jason trên đường cạnh quán, sau đó hai người tách việc. Không suy từ hai bản trùng để chọn định danh.
- **00114 · 04:45–05:55:** Màn hình ốp điện thoại là UI; cuộc gọi có tên Mia, hẹn Lucia gặp ở nhà.
- **00114 · 07:50–10:55:** Lucia tìm mẹ, gọi họ tên Mia lúc lo và bực. Sau đó nói chuyện trực tiếp với Mia; giữ quan hệ mẹ–con trong cảnh này.
- **00114 · 11:00–13:04:** Cảnh cạnh hàng rào; đối thoại về khu dân cư được phân cấp để phát triển đô thị. Giữ đó là lời nhân vật, không xác nhận đã giải phóng mặt bằng. Kiểm điểm nối 00115.

### Gameplay v2 · 00115–00116
- **00115 · 00:00–01:20:** Nối cảnh sân bên hàng rào của 00114. Mia đổi sang tiếng Tây Ban Nha, nói người cộng sự trước không cởi mở với đề xuất. Không gán câu chồng tiếng lân cận cho Mia.
- **00115 · 01:20–04:30:** Mia và Lucia đi xe mui trần xanh cùng khách xem nhà. Mia nói Caminos Associates với Lucia; đó là tên cơ sở môi giới, không phải tên riêng của khách.
- **00115 · 04:54–08:40:** Trong nhà Mia chuyển sang giọng môi giới; đồ chủ để lại là vật dụng, và phòng tắm cho khách hiện rõ bồn. Khi Lucia nói riêng với Mia ở sân, giữ mẹ–con. Không áp xưng hô với khách.
- **00115 · 12:10–15:55:** Lucia trở lại bên Mia ở căn nhà, Mia tiếp tục nói về giao dịch rồi có cuộc gọi riêng. Lucia đến Layin’ Ink; giao diện xăm ở đầu 00116 nối đúng chỗ này.
- **00116 · 00:00–01:45:** Menu Layin’ Ink: lựa chọn mẫu và vị trí hình xăm là giao diện, không phải lời người thợ.
- **00116 · 03:50–04:34:** Cảnh phụ ở gara: phụ đề và nguồn xác nhận cát vệ sinh cho mèo và nến thơm, không phải vật ASR đọc nhầm. Tách lời đồn của nhân vật khỏi những gì cảnh xác nhận.
- **00116 · 05:48–06:36:** The Missing Link: Andrea tự dùng tên Maria và giao Lucia vai Izzy, đưa túi quần áo. Quan hệ họ hàng là nội dung vai diễn, không đưa vào hồ sơ gia đình thật.
- **00116 · 08:08–15:05:** Khu tụ tập rồi gặp Monty. Xưng hô mami trong lời chào ở đây không có nghĩa mẹ; giữ dấu tiếng Tây Ban Nha và tách lời chào nền, đối thoại chính, nút chụp ảnh.
- **00116 · 17:50–18:33:** Lucia trở ra sân khu nhà kho cạnh xe đen. Kiểm đầu 00117, chưa suy kết quả nhánh này từ mốc cắt.

### Gameplay v2 · 00117–00118
- **00117 · 00:00–01:30:** Xe đen nối cuối 00116. Trong xe, nhận xét về engagement là lượt tương tác của nội dung mạng xã hội, không nói đến quan hệ.
- **00117 · 01:56–03:15:** Phân biệt cuộc gọi cho Jason nhờ báo Raul với lời trò chuyện trong xe về chuyện làm việc cho Raul. Them đáp lại lời hỏi No complaints, không phải chỉ đồ vật.
- **00117 · 03:22–09:52:** Chuyển sang Jason ở công trình có hồ bơi. Monty là người nhóm gặp trước đó. Chỗ nhiều giọng, chữ mục tiêu và hội thoại chưa đủ chứng cứ để gán từng câu; không ghi số từ ASR làm dữ liệu chuẩn.
- **00117 · 10:05–16:35:** Jason và Lucia tại chỗ ở; lời bàn về người lái xe của Raul tách khỏi TV, tin nhắn và màn hình tủ đồ.
- **00117 · 17:25–19:42:** Crosstown Cutz rồi cửa hàng Urban Legends; menu tóc và quần áo là UI, không phải thoại. 00118 bắt đầu ngay trong cửa hàng.
- **00118 · 00:05–01:12:** Save Found Eyewear là cất kính đã nhặt vào tủ để không mất. Hai khóa là tiêu đề và chú thích cùng một hộp thoại.
- **00118 · 06:30–07:37:** HUD Pete xác nhận Pete gọi Jason, tự xưng Pilot Pete và nhắc Bri. Không gộp với đối thoại tại salon hoặc xác định vai anh/em từ brother.
- **00118 · 07:50–10:35:** Hair by Clair và quầy đồ uống: màn hình trang điểm, món nước và giá là UI. Giữ tên Rainé.
- **00118 · 11:42–13:13:** Quay lại việc đồ cổ. Người ở cửa hàng nói đồ có giá trị đã bị mang đi với lý do thẩm định và sợ bê bối nếu báo cảnh sát. Mục tiêu sau đó ghi đến nhà Maryam; không gán Maryam là người nói trong cửa hàng.
- **00118 · 14:20–20:04:** Đến nhà ven nước; các đoạn sau chuyển giữa Jason và Lucia, bao gồm cuộc gọi có HUD Jason khi Lucia tìm anh. Cuối clip Lucia đang đạp xe ban đêm; kiểm đầu 00119.

### Gameplay v2 · 00119
- **00:00–01:38:** Lucia đi xe đạp nối 00118; tại cầu gỗ Halifax nói về pho tượng và chửi cả Lucia lẫn Jason. Câu chê gu và văn hóa, không nói về học vấn.
- **01:45–02:58:** Phần trong phòng nhỏ tiếp tục câu chuyện tượng. Lucia gọi Jason là Jay; chưa khóa key trùng của câu mang đồ về an toàn hoặc mỗi lời chen ngắn.
- **04:10–05:22:** HUD Boobie gọi Lucia. Boobie nói nhóm mình cần chỗ riêng, Lucia lịch sự từ chối. Tách với cuộc gọi mời nhảy ở 00111.
- **05:30–10:50:** Cpt. Starlings Barber, xem mẫu tóc rồi đến khu phố khác. Tách bài đăng, mục bản đồ và WhatUp khỏi câu nói trong xe.
- **11:25–13:15:** Andy quay nội dung quảng cáo Manifestick và nói về Vitality; đoạn sau mới quay sang nhờ Lucia giao hộp trên quầy bếp, rồi nhắn vị trí. Lời nói về tác dụng là quảng cáo trong cảnh.
- **15:20–16:14:** Lucia giao hàng; Jenna hỏi Lucia có phải thành viên chính thức không. Không suy Lucia đã gia nhập chỉ vì cô giúp Andy.
- **18:12–20:00:** Gặp lại Jason ở trạm RON, đổi sang cảnh di chuyển; nhiều tiếng nền và thông báo xen vào.
- **20:04–23:32:** Lucia vào phòng tập. REPS và RERACK là số lần tập và lệnh đặt tạ lại giá, không phải thoại. Kết ở bài đẩy tạ nằm; kiểm đầu 00120.

### 00120–00121 · Ổ cứng, Brother to Brother và Guardias

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00120 · 00:00–02:18 | Lucia tiếp tục tập từ 00119, chuyển từ đẩy tạ sang máy chạy. | Tách thông báo hoàn thành bài tập và nghỉ phục hồi khỏi lời thoại. |
| 00120 · 10:50–12:50 | Lucia và Jason nói với người ngồi trước laptop về ổ cứng. Jason nói bạn mình là Cal đã xem qua. Lucia nói cả hai muốn bắt đầu lại; người kia nhắc đến Valentina. | Giữ đúng người nói và đối tượng; Cal không có mặt trong cuộc nói chuyện, chưa có bằng chứng họ đọc được dữ liệu. |
| 00121 · 10:50–12:34 | Brother to Brother: người mặc áo khoác xanh mời Jason bánh mì Cubano. Khi ngồi cùng xe, người này kể chuyện các anh em ruột ưu tiên Guardias hơn mình. | Cubano là món bánh mì; lời về ngã rẽ sai là ẩn dụ về cuộc đời. Guardias là tên riêng. |
| 00121 · 13:15–14:06 | Gặp nhóm Manuel/Yago, có thoại chuyển sang tiếng Tây Ban Nha. | Giữ dấu chuyển ngôn ngữ; chưa gán biệt danh cho người nghe cụ thể khi thiếu chứng cứ. Kiểm tra nối đầu 00122 theo cảnh, không theo thứ tự nhiệm vụ. |

### 00122–00123 · Yago, Venture Apartments và cuộc nói chuyện riêng

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00122 · 00:00–07:50 | Tiếp 00121 ở khu chợ đêm. Jason sốt ruột khi nói với nhóm đối diện. Sau đó HUD nhận diện Yago ở cảnh tai nạn xe. | Không mặc định một người nghe hoặc kéo cách xưng hô qua cảnh mới. |
| 00122 · 12:32–16:56 | Lucia xuất hiện khi Boobie nhắc chuyện trước đó. Cảnh sau là Jason và Lucia nói riêng rồi gặp một nhóm khác ở Venture Apartments. Phụ đề nhắc tên Raymond. | Tách cách hai người nói với nhau khỏi register với Boobie hoặc NPC. |
| 00123 · 00:00–09:15 | Nối hành lang Venture Apartments. Sau cảnh trong căn hộ, Jason và Lucia bàn về Boobie trên xe rồi nói về chỗ giữ đồ. | Boobie được nhắc tới, không phải người đang có mặt. Câu về ổ cứng và chỗ ở thuộc cuộc trò chuyện riêng. |
| 00123 · 15:00–18:42 | Lucia ở phòng gym, HUD báo mở mẫu hình xăm dùng tại tiệm xăm. Sau đó chuyển sang đường phố và xe bán tải đỏ. | Phần báo mở khóa là UI. Kiểm tra mở đầu 00124 theo xe và bối cảnh, không suy thứ tự nhiệm vụ. |

Đối chiếu lũy tiến: đã khóa key lời về ổ cứng cất kỹ ở 00120 và hai câu về bánh mì Cubano/ngã rẽ đời người ở 00121. Không đổi Guardias thành từ thường hoặc đoán người được gọi bằng biệt danh.

### 00124–00125 · The Cartel Heist và cuộc gọi Raul

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00124 · 00:01–03:01 | Từ xe bán tải đỏ ở 00123, Lucia vào gặp nhóm. Phụ đề xác nhận Karim, Nicole, Andrea, Felipe. Lời nói về tiền và khả năng thành bạn cùng buồng giam đối đáp mỉa nhau. | Giữ đúng tên và sắc thái mỉa; không ghi chuyện buồng giam như việc đã xảy ra. |
| 00124–00125 · The Cartel Heist | Góc nhìn và nguồn lời thay đổi giữa Jason, Lucia, các thành viên khác và bộ đàm. Có lời nói tiếng Tây Ban Nha và cách gọi Mamita. | Không đồng nhất người đang được điều khiển với người nói hoặc người nghe. Biến thể trùng chưa khóa. |
| 00125 · 17:17–17:49 | Jason và Lucia cùng ngồi khi Raul gọi. Sau hỏi thăm cánh tay, Raul nói đã ứng một khoản cho cả hai. Jason hỏi bao giờ nhận nốt. | The rest chỉ phần tiền còn lại, không phải người đến muộn. Câu hỏi cánh tay có nhiều biến thể nên chưa khóa key. |
| 00125 · 21:07–21:40 | Trên xe, Lucia nhớ thời chỉ có cô và Tommy. Jason nói chưa hỏi không phải vì không quan tâm và ước đã có mặt để giúp. | Dùng anh–em theo cảnh riêng này. Kiểm nối đầu 00126 từ chiếc xe hoa văn và câu đáp của Lucia. |

### 00126–00127 · Valentina, hồi tưởng của Lucia và khách sạn

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00126 · 00:00–03:34 | Nối 00125 trên xe; đến khách sạn, Valentina nói với Jason và Lucia về Tommy, giới thiệu Santino và nhắc đến cuộc hẹn với Abraham Gonzalez. | Valentina xưng tôi, gọi anh chị theo cảnh; lời về Tommy không phải Jason nói. Tên Walker là cách gọi trong cảnh khách sạn. |
| 00126 · 09:10–13:50 | Hồi tưởng Lucia chăm bé, HUD ghi Tomás. Trong cuộc gọi có tên Mia trên HUD, Mia nhắc phần tiền điện Lucia đã hứa góp. | Phân biệt Mia xưng mẹ gọi con, Lucia nói với bé và tổng đài vô nhân xưng. Không nhập dòng hồi tưởng vào thời điểm ở khách sạn. |
| 00127 · 00:00–07:32 | Eddie Acosta khoe về tiệc crypto với Jason. Sau đó Jason và Lucia nói riêng ở hồ bơi; Lucia kể giấc mơ về Tommy khi ra bãi biển. | Lời quảng bá chỉ là thoại nhân vật; câu đùa sugar daddy không phải họ hàng. Xưng anh–em theo riêng cảnh kể giấc mơ. |
| 00127 · 12:17–14:52 | Celine tự giới thiệu cạnh Lucia tại Zenith Fitness Club. Cuối clip Lucia đi trong hành lang ghi Hotel × Zenith. | Không gán thoại Celine cho nhân viên. So hình mở đầu 00128 trước khi nối cảnh. |

### 00128–00129 · Zenith, lễ tân Y và Status Auto Imports

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00128 · 00:00–06:50 | Lucia tiếp tục từ hành lang Hotel × Zenith, thay đồ, tập rồi nói với nhân viên quầy về Celine. | Nhận xét về Celine là của nhân viên, không phải của Celine; nói trực tiếp với Lucia. |
| 00128 · 11:26 | Lucia mở bảng màu trang điểm Oomph!. | Gold Highlights là mục bắt sáng vàng kim. |
| 00128 · 21:03 → 00129 · 00:42 | Cuộc nói chuyện về xe tiếp tục ở cùng quầy Y. Người đối diện lễ tân là Lucia; Mr. Walker sẽ được báo sau. | Không dùng “anh chị” cho lời nói riêng với Lucia ở cue 0x591C6C12; không chốt các câu trùng key chỉ từ chữ. |
| 00129 · 01:35–03:10 | Rob nhận ra Jason và Lucia rồi giới thiệu xe ở Status Auto Imports. | Comet Retro và Baller là mẫu xe. Không áp cách xưng hô ở quầy lễ tân cho Rob. |

### 00130–00131 · Ocean Beach, Lucretia Law Group và Big House Storage

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00130 · 00:01–01:44 | Nối xe khách sạn. Tại Ocean Beach, Jason đi cùng Lucia và kể về thời còn trong quân đội. Lucia hỏi Jason về quyền tự quyết; anh nói chọn cô và Tommy. | Xưng anh–em trong cảnh này. Đây là chuyện của Jason, khác với hồi tưởng Lucia nuôi bé. |
| 00131 · 01:15–04:45 | Tại Lucretia Law Group, lễ tân hướng dẫn gặp Sandy, sau đó cả hai lên gặp Abe. Abe nói giọng khoa trương trước cả hai rồi hỏi riêng Lucia liệu cô có chịu tố Jason không. | Lời đề nghị chưa được Lucia chấp nhận. Không dịch “give him up” như giao người theo nghĩa đen; phân biệt lúc Abe nói với cả hai và lúc chỉ nói với Lucia. |
| 00131 · 08:10–14:00 | Họ trở lại kho Big House Storage vì ổ cứng, sau đó bàn chuyện gặp Raul. Cuối clip chuyển sang cuộc nói chuyện trên thuyền. | Phân biệt thoại về ổ cứng với giao diện BuckMe. Kiểm người nói và cảnh nối ở 00132. |

### 00132–00133 · Cuộc nói chuyện trên thuyền, Ajax Gym và cuộc gọi Karim

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00132 · 00:01–00:30 | Cuộc nói chuyện trên thuyền tiếp diễn. Lucia phản bác khi vấn đề của cô bị gọi là nhỏ. | “From where I’m sitting” là góc nhìn của Lucia; phần gọi Mami thuộc lượt đáp sau. |
| 00132 · 04:10–05:50 | Jason do người chơi điều khiển tại Ajax Gym; một người tập dẫn đi xem. | Giữ nghĩa từ vựng thể hình; lời nền chưa đủ để chốt mọi người nói. |
| 00132 · 18:27 → 00133 · 00:54 | Cảnh xe chạy đêm nối clip. Jason và Lucia nói họ đã giao ổ cứng đi; điện thoại hiện Karim, sau đó lời thoại nhắc Mattia Tauro và việc Kat từng ở tù cùng Lu. | “Off our hands” là giao ổ cứng, không phải bán/vứt; Karim nói với hai người, không gọi “mấy ông”. |
| 00133 · 13:20–13:50 | HUD ghi Valentina, báo việc liên quan Megamundo và Andrés de León. | Đây là cuộc gọi khác cuộc gọi Karim. “Nửa làm vệ sĩ, nửa làm cảnh” đúng nghĩa; các biến thể trùng chữ chưa gán key. |

### 00134–00136 · AudaCity, nhóm Billy và cuộc gặp Felipe

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00134 · 00:01–03:45 | Lucia gặp người quảng bá ở quầy AudaCity sau đoạn công viên. Quầy có cả video quảng cáo lẫn người trực tiếp nói với cô. | “Hype rocket” là ví von làm dậy sóng quảng bá; không dùng như tên vật phẩm. |
| 00135 · 00:22–11:25 | Lucia gặp nhóm Billy, Sam, Ian; ở cuối clip giao diện điện thoại của Lucia hiện tin từ Jason. | Không lẫn tin nhắn với thoại đang phát. Jason hỏi Lucia còn khó chịu sau khi uống rượu không. |
| 00136 · 00:50–02:30 | Lucia rồi Jason dùng dịch vụ ở Fabiola’s Unisex Salon. | Tách nhãn trang điểm khỏi tên kiểu tóc; tên UI gặp ở hơn một key không mặc định cùng nhánh. |
| 00136 · 09:03–10:51 | Trước quán Lucia bảo Jason đợi ngoài, Jason đáp đùa. Cuối clip HUD xác định Felipe. | Hai câu đầu dùng anh–em đúng chiều. Giữ lựa chọn với Felipe ở trạng thái chưa biết, đợi hình 00137. |

### 00137–00138 · Tiền dành cho Tommy và buổi tiệc Megamundo

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00137 · 00:08–00:45 | Jason và Lucia tiếp tục cảnh ngoài đường từ cuối 00136. Khi họ lên xe, HUD hiện cuộc gọi Andrea; cô nói sẽ gửi tiền cho họ. | Khoản Andrea nhắc và thao tác chuyển vào Family Savings sau đó là hai việc khác nhau. Hai key lời Andrea trùng chữ, không tự chọn. |
| 00137 · 02:24–02:44 | Jason và Lucia bàn để dành tiền cho Tommy. Jason không muốn cậu thành cậu ấm sống dựa vào tiền nhà; Lucia nói mình nghiêm và muốn có khoản dự phòng nếu rắc rối của hai người ảnh hưởng đến con. | Anh–em theo từng lượt. “Catch up with him” ở đây là hậu quả vạ lây, không phải có người đuổi theo Tommy. |
| 00137 · 07:10–08:50, 15:40 | Valentina nói rõ việc liên quan Andrés de León, rồi giới thiệu anh với Jason và Lucia ở sân bay. Tại Megamundo, Petra muốn Andrés có mặt lúc phát biểu. | Cảnh sân bay có phụ đề kép: “Total smokeshow, huh?” và “Well…” là hai lượt, không gán cả hai cho cùng người. |
| 00137 · 12:30 | Trên đường tới Megamundo, lời thoại gọi một món uống trong thực đơn bí mật là The Purge. | Giữ đây là tên món trong game, không đọc như tên nhiệm vụ hay sự kiện. |
| 00138 · 03:24–03:32, 05:58 | Lucia nói móc một người đàn ông về đôi giày; sau đó cô hỏi Jason đã gặp Andrés chưa. | “Them” là đôi giày, không phải vật vô danh; câu với Jason vẫn là anh–em. |
| 00138 · 14:58–15:40 | Sau sự cố ở buổi tiệc, các nhân vật nhắc FAP; phụ đề ghi tên đầy đủ Fuerzas Armadas Populares. | Giữ tên riêng và viết tắt. Câu hỏi và câu đáp đậm/mờ là hai lượt. Ghi nhận đây là lời xác định của nhân vật trong cảnh. |
| 00138 · 21:05–21:28 | Cuối clip Lucia ở menu Makeup của Oomph!, có mục Smoky White Gold. | Đây là màu trang điểm, không phải màu nhuộm tóc. Kiểm hình mở 00139 trước khi nối cảnh. |

### 00139–00140 · Zenith, khách sạn Y và Dimez

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00139 · 00:12–04:10 | Nối menu Oomph! của Lucia rồi tới menu tóc của Jason và Zenith. Lucia gặp Celine ở khu tập. | Tách thoại khách khỏi nhân viên, UI và tiếng phát trong phòng tập. Câu than về công giữ dáng không mặc định do Lucia nói chỉ vì đang điều khiển cô. |
| 00139 · 16:55–17:58 | Jason kể riêng với Lucia về chú Sean: người vừa khiến anh vướng chuyện vừa đối xử tử tế với anh. | Hai câu dùng ngôi anh với Lucia; không gọi Sean là cậu đồng trang lứa. “Net neutral” là hai mặt bù nhau. |
| 00139 · 18:18–19:14 → 00140 · 00:22 | Nhân viên nhắc ông Ye ngủ ở sảnh; Lucia trêu Jason về việc ngủ say. Tại cùng khách sạn, lễ tân sắp xếp xe. | Giữ tên Ye theo phụ đề. Lễ tân và tài xế là hai người; xe sẽ đợi ông bà Walker, không dùng “họ” như nhiều tài xế. |
| 00140 · 03:49–07:10 | Dre’Quan nói về chụp Dimez; phần sau có UI Take Photo. | ‘Shots’ là ảnh chụp; ‘money shot’ là cảnh chụp ăn tiền. Giữ Dimez là tên nhóm. |
| 00140 · 16:54–17:10 | Lucia nói với Jason về D và Bae-Luxe, rồi cảnh chuyển sang hai người ở hẻm dưới cầu. | Ghi nhận lời đoán của Lucia, không chốt hai người kia là một cặp. Kiểm hình mở 00141 trước khi nối cảnh. |

### 00141–00142 · Cuộc hẹn với D, phí của Abe và Eddie

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00141 · 00:03–00:45 | Nối cảnh Jason và Lucia đi chung xe từ 00140. Thông báo Dre’Quan chuyển tiền xuất hiện; Lucia hỏi Jason khi nào nói chuyện với D. | Hai lượt Lucia–Jason dùng em–anh đúng chiều; D là người được nhắc tới, không phải người đang đối thoại. |
| 00141 · 05:11–06:30 | HUD xuất hiện tên bộ thẻ Right Wing: America's Hero rồi tin nhắn Andrés gửi cho Jason. | Tựa bộ sưu tập và tin nhắn là hai mục UI, không gộp thành thoại nền. |
| 00141 · 13:55–15:07 | Raul hỏi Lucia về luật sư Abe. Lucia lo khoản phí; Raul đáp sẽ gom đủ tiền. | ‘What he wants’ ở đây là số tiền phí. Giữ mamita là cách Raul gọi Lucia trong cảnh, không diễn là quan hệ mẹ con. |
| 00142 · 00:26–00:49 | Jason bảo Lucia đợi trước khi vào gặp Tyrone. HUD ghi Tyrone ở đoạn nhắc Kitty Litter. | Phân biệt Jason nói với Lucia ở hành lang và Tyrone đón Jason bên trong. |
| 00142 · 11:45–14:52 | Jason gọi Eddie tại sảnh rồi gặp anh ở thang máy; Eddie chào hàng Apocrycoin qua cửa sân thượng. | Giá và lời khoa trương là nhánh chào hàng của Eddie trong game, không phải sự thật đã xác nhận. Phụ đề và giá trong UI khớp phương án hai mươi nghìn; giữ BTD. |
| 00142 · 18:10–19:55 | Billy gọi Lucia về Ambrosia. Sau đó BuckMe hiển thị khoản chuyển tới Lucretia Law Group. Cuối clip Lucia xuống xe bạc trước nhà ở khu dân cư. | Không gộp hai cuộc gọi hoặc đánh đồng thông báo chuyển tiền với việc đã nhận giấy tờ. Đối chiếu mở clip 00143. |

### 00143–00144 · Hai cuộc gọi Andy, Sally và lời chào của Raul

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00143 · 01:35–05:11 | Andy nhờ Lucia giao Manifesticks cho Sally; Lucia kể hai người đã chuyển tới Y ở Ocean Beach. Sally nhận hàng và nói về nguy cơ mất nhà nếu không dừng. | Andy gọi điện, Sally là người nhận. Lời về tài chính là điều Sally kể, không phải kết quả đã xảy ra. Hai người nói chuyện thân tình; dò nhánh riêng cho các câu trùng nguyên văn. |
| 00143 · 09:52 | Lucia hỏi Jason về nhóm đi mô tô. HUD xác định Jason là đầu dây bên kia. | Dùng em hỏi anh. Mối liên hệ với vụ việc là nghi vấn, không phải kết luận. |
| 00144 · 06:47–07:06 | Andy bị Bailey thúc giao hàng và vẫn cần giúp; Lucia hứa không để Andy xoay xở một mình. | Andy đáp lại lời hứa, không phải nói Lucia sẽ không giúp. ‘Love you, babe’ là lời chào thân mật giữa bạn bè ở đây. |
| 00144 · 09:17–09:24 | Một người lạ nói trực tiếp với Lucia gần ATM và hỏi mượn năm trăm đô. | Dùng cách gọi không sai giới; lựa chọn hiện trên màn hình không phải lời nhân vật. |
| 00144 · 10:45–10:54 | Raul chuyển từ tiếng Tây Ban Nha sang gọi Lucia lúc cô tới chân cầu thang bên phòng màn hình. | ‘The woman of the hour’ là lời chào pha đùa về người đang được chú ý. Giữ dấu hiệu ngôn ngữ; kiểm đầu 00145 để nối. |

### 00145–00146 · Buổi tập với Nate, Raul và sảnh khách sạn

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00145 · 00:00–01:30 | Nối cảnh phòng màn hình ở cuối 00144. Raul và Andrea trao đổi với Lucia; Lucia hỏi về vỏ bọc trước khi tới phòng tập. | Tách lượt Raul và Andrea. `0x7C3E33B7` là câu Lucia hỏi về vỏ bọc, không phải chuyện kể thông thường. |
| 00145 · 02:50–04:20 | Lucia bắt chuyện ở ghế tập; Nate nhắc cô từng giúp mình ra khỏi giường tắm nắng rồi đề nghị chỉ cách tập. | Mẩu nhắc chuyện cũ không có nghĩa đây là lần gặp đầu tiên. Nhiều biến thể gần giống; bám phụ đề và thời điểm, không sửa theo mỗi cụm “tanning bed”. |
| 00146 · 01:02–01:12 | Raul nhận xét Lucia đã trông hợp vai, Jason nhận xét công tập có kết quả. Raul hỏi Jason về chuyện làm bên âm nhạc. | Giữ mamita là cách gọi. Không dùng lời khen ngoại hình cho câu đánh giá vỏ bọc. Lượt về âm nhạc hướng tới Jason, còn Lucia là người được nhắc tới ở câu liền trước. |
| 00146 · 07:15–08:35 | Ở sảnh, Santino có lượt với Rivera và lượt riêng với Jason/Mr. Walker. | Xác định người nghe theo từng lượt; không lấy một cách xưng hô cho cả đoạn sảnh. |

### 00147–00148 · Buổi hướng dẫn nhận việc ở sân bay

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00147 · 05:40–05:53 | Jason trả lời bảo vệ ở cổng rằng tới dự buổi hướng dẫn nhận việc. | ‘Orientation’ là buổi hướng dẫn cho nhân viên mới, không phải dẫn đường. Jason giữ lịch sự khi nói với người chưa quen. |
| 00147 · 06:55–07:13 | Omar kiểm hồ sơ trước mặt Andrea và Jason; Jason là người có địa chỉ bị điền nhầm. | ‘His’ chỉ Jason ở ngôi ba. Không gán giọng khinh miệt chỉ vì câu có một lời đùa trước đó. |
| 00147 · 08:57–09:48 | Omar tự hào về trách nhiệm của đội bốc xếp. | Giữ đây là lời khoa trương của Omar. ‘Write them up’ ở cuối clip là lập biên bản xử lý vi phạm tại nơi làm việc. |
| 00148 · 03:06–04:18 | Omar bảo cả nhóm dừng lại rồi chất vấn Jason. Một đoạn riêng nói về ca đêm và tiền làm thêm còn nợ. | ‘Everyone’ là cả nhóm, ‘you’ ở câu hỏi nhận việc là Jason. Không gộp lời than của đồng nghiệp vào lời Omar. |
| 00148 · 14:14–14:18 | Jason ở trong phòng có bàn làm việc, HUD có sao. | Chưa gán lời nền hay kết luận nối cảnh trước khi kiểm 00149. |

### 00149–00150 · Cuộc gọi Abe, chuyện đồng hồ và buổi gặp bên tổ chức show

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00149 · 04:15–05:12 | HUD ghi Abe và Group call with Lucia; Abe đùa rằng đã chuẩn bị một bộ hồ sơ dài. | Đây là lời Abe trong cuộc gọi chung. Hai key có nguyên văn trùng nhau; chưa dùng HUD để chốt biến thể. |
| 00149 · 06:05–06:58 | Người ở quầy phân biệt đồng hồ độ đá với món Dre’Quan mang tới; lúc ra ngoài Dre’Quan nói muốn lấy lại tiền hoặc đổi. | Không gộp hai lượt, không coi chất lượng món đồ là kết luận ngoài lời thoại. |
| 00149 · cuối → 00150 · 01:20 | Hai người tới cửa hàng chọn trang phục rồi đi gặp người tổ chức. Dre’Quan nói với Jason về việc kiếm show và chất riêng của dòng rap. | ‘Sauce’ là chất riêng. Câu sau quay về chủ đề ca từ; giữ giọng bỗ bã thay vì dịch sát từng từ. |
| 00150 · 02:25–02:55 | Jason và Dre’Quan tìm KD ở sảnh. | KD là người họ đang tìm, không phải Royce. |
| 00150 · 05:47–05:53 | Câu hỏi về bài nổi nhất ở dòng sáng, ‘Don’t matter’ ở dòng mờ. | Hai lượt trong cùng cue `0x7000C198`; giữ `~n~~m~` và không tự gán người nói câu đáp. |
| 00150 · 06:06–06:42 | Trao đổi ở cạnh hồ bơi chuyển sang chuyện một người nói có bằng chứng. | Receipts là bằng chứng theo lời nhân vật; không khẳng định bằng chứng đã được thấy. |

### 00151–00152 · Cisco, cuộc gọi Cellerica và Nate

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00151 · 00:00–01:35 | Nối từ Lucia ở Ajax sang Jason ở căn hộ. | Người được điều khiển có thể đổi; không gán mọi câu cho nhân vật đang hiện trước máy quay. |
| 00151 · 04:02–04:25 | Lucia kể với Jason rằng cô tình cờ gặp Cisco trước giờ hẹn Raul ở Stockyard. | Dùng em–anh trong cảnh này. Việc Cisco theo dõi và quan hệ với người đi cùng đều chưa được xác nhận. |
| 00151 · 08:00–09:35 | Jason và Lucia chuyển sang kể giấc mơ. | Phần được kể là giấc mơ, không nhập vào diễn biến đã xảy ra; TV là nguồn riêng. |
| 00151 · 17:39–18:14, 22:03–22:07 | Andy nêu phí gia nhập Cellerica; về cuối một thông báo riêng của BuckMe báo đạt mục tiêu tiết kiệm gia đình. | Đủ điều kiện gia nhập không phải đã trả phí. Không gộp lời Andy với thông báo BuckMe. |
| 00152 · 00:00–05:12 | Nối bãi biển với Lucia, xen lời nền và menu quầy kem. | Không nhận người nói từ ASR một mình khi nhiều NPC cùng lên tiếng. |
| 00152 · 06:33–06:42, 09:36–09:55 | Lucia nhắc Nate rằng anh muốn tập. Về sau Nate khoe chiếc Invetero Coquette. | Giữ riêng cuộc nói chuyện Lucia–Nate, giọng bên điện thoại và lời miêu tả tên xe. |

### 00153–00154 · Lucia và Nate, Andrés giới thiệu Rafa, đặt đồ uống qua email

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00153 · 00:06–00:12 | Lucia nói với Nate sẽ hỗ trợ anh; Nate đáp thân tình. | ‘My girl’ là lời hưởng ứng, không suy ra người yêu. Tách lời thoại của mỗi người. |
| 00153 · 03:34–05:08 | Lucia hỏi Nate về tiền và chuyện tập; câu chuyện nối sang Lickety Split. | Giữ đúng tên tiệm, tách lượt nhân viên quầy. |
| 00153 · cuối → 00154 · 00:49 | Jason gặp Andrés bên hồ bơi. Andrés kết thúc cuộc gọi rồi giới thiệu Jason với con trai Rafa. | Dùng bố–con khi Andrés nói với Rafa; Jason là chú được giới thiệu. Dòng mờ ‘Hey’ là lượt riêng; giữ `~n~~m~`. |
| 00154 · 01:10–02:35 | Andrés nói với Jason về nhà đài, rồi hỏi Emelda trông Rafa. | Không gộp thành một người nghe. Chưa gán quan hệ họ hàng cho cụm ‘old man’. |
| 00154 · 12:19–12:44 | Andrés nói sẽ gửi email gọi đồ uống. Jason chuyển lời cho nhân viên quầy, người trả lời sẽ mang đồ tới. | Câu ‘if he mailed it’ nói về email bàn bảy, không phải bưu điện. |

### 00155–00156 · Từ hộp đêm đến buổi gặp ở Ajax

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00155 · 00:00–00:30 | Nối cảnh hộp đêm. Andrés trêu rồi tự giới thiệu với Donatello. | Lời ‘Pardon’ khi đi qua đám đông là lượt riêng; không gộp vào câu giới thiệu. |
| 00155 · 06:15–07:15 | Âm nhạc, lời trên sân khấu, tiếng khách và lời thoại nhiệm vụ cùng xuất hiện. | Không gán lời biểu diễn hoặc thoại nền cho Jason. |
| 00155 · cuối → 00156 · 01:36 | Gia đình trao đổi về Rafa trước hiên. Jason ngỏ lời giúp Andrés; Gustavo cắt lời trước khi Andrés bảo Jason đi. | Câu ‘you’ve done enough’ là lời trách của Gustavo với Jason. Giữ riêng câu chửi tiếng Tây Ban Nha ở dòng mờ cuối 00155. |
| 00156 · 01:50–06:48 | Sau cuộc gọi với Lucia, góc điều khiển chuyển sang Lucia ở Ajax, nơi cô nghe Cisco và Reyna nói chuyện. Sau đó có cuộc gọi về buổi quay. | HUD xác nhận hướng cuộc gọi, không chứng minh người đang hiện là người nói từng câu. Giữ lời kể của Cisco và chuyện quay phim đúng phạm vi cảnh. |
| 00156 · 14:03–14:10 | Francisco khen Lucia trong xe mui trần đỏ. | ‘Get down to business’ là vào việc không vòng vo và câu tiếp theo khen cô diễn thuyết phục. Chỉ sửa biến thể khớp phụ đề. |

### 00157–00158 · Xe ở sảnh Y, Billy và cuộc nói chuyện tại Emerald Springs

| Mốc | Ngữ cảnh và quan hệ | Hệ quả cho bản dịch |
|---|---|---|
| 00157 · 00:00–00:15 | Nối Francisco và Lucia trên xe mui trần đỏ. HUD gọi riêng xe của Francisco. | Câu khen ở cuối 00156 vắt qua điểm cắt; giữ lời thoại riêng với mục tiêu HUD. |
| 00157 · 07:01–07:32 | Lucia nhờ lễ tân gọi xe rồi được tài xế chào là Mrs. Walker. | Lễ tân nói với một người; bỏ ‘ông bà’ ở hai câu dùng chung. Không dùng một lời chào làm bằng chứng về tình trạng hôn nhân. |
| 00157 · cuối → 00158 · đầu | Jason gọi Billy và nêu giả thiết. Lượt đáp gọi Jason là Jay. | Giữ câu điều kiện. Không coi tên trên HUD hay người đang điều khiển là người nói tất cả các lượt. |
| 00158 · 00:35–05:20 | Chuyển giữa lời bình ở trường đua, khách và các lượt của Jason/Lucia. | Phụ đề, giọng nói và HUD phải đối chiếu riêng, không ghép thành một giọng. |
| 00158 · 15:46–16:14 | Jason và Lucia nói riêng về việc Billy đẩy mọi chuyện quá xa, chuyện Ambrosia rồi đùa về ám nhau. | Dùng anh–em đúng chiều; cả khi hình chỉ hiện Jason, lời Lucia vẫn là lượt riêng. Tin Dre’Quan và The Lone Rider không phải thoại. |

### 00159–00160 · Randy nhận xe, Velvet Palm Motel và cuộc gọi của Nate

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00159 · 00:00 | — | Jason lên Albany Primo; nối từ bãi xe gần cửa hàng Emerald Springs ở cuối 00158. Tên xe là HUD. |
| 00159 · 05:54–06:05 | 0x08C146C5; 0x4D84860D; 0x76A2DD6F | Randy nhận chiếc xe đỏ bị trầy. Hai câu đã sửa làm rõ Randy đang nói về xe; câu bãi phế liệu là lượt khác. |
| 00159 · 09:08–10:02 | 0xD6C123ED | Góc điều khiển đã chuyển sang Lucia. Cô từ chối lời khoe khoang ở hành lang; lượt hỏi dịch vụ đưa đón ở sảnh và lời tài xế là các lượt riêng. |
| 00159 · 10:59–12:34 | 0x62E9F354 | Lucia tới gặp nhóm; sau đó tin từ Andrea hiện địa chỉ Velvet Palm Motel. Tách người gửi tin khỏi người đọc thành tiếng. |
| 00159 · 15:56 → 00160 00:00 | — | Lucia đi dọc tường bên ngoài nhà nghỉ; cảnh đi bộ vắt qua chỗ cắt. |
| 00160 · 04:23–04:51 | 0xEA32F0FB; 0x16C64A21 | HUD bảo Jason gặp lại Lucia. Hai người nói riêng sau cảnh nhà nghỉ; câu khen anh diễn thật là Lucia nói với Jason theo phụ đề khớp khóa và SQLite. Lượt nhận xét về cô ấy tiếp theo là riêng. |
| 00160 · 05:34–07:08 | 0x26D2032D; 0x13EB939A (ứng viên) | Nate gọi cho Lucia nhắc chuyện Raina; cảnh hồ bơi là lượt tiếp theo trong clip. Không lấy thoại điện thoại gán cho người đang xuất hiện trên hình. |
| 00160 · 17:18 | 0x94A9697F | Jason đứng cạnh xe đỏ đen và một người khác; câu về chiếc xe tách khỏi mục tiêu HUD. Kiểm cầu nối ở đầu 00161. |

### 00161–00162 · Dre’Quan kể chuyện hãng đĩa, các bản ghi và cuộc gọi nhóm của Abe

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00161 · 00:00–01:25 | 0xA5A21DD5; 0x6D0BC9AC; 0xD3391529 | Nối xe đỏ đen cuối 00160. Dre’Quan kể với Jason về thời gian ngắn ở hãng đĩa, Levi (quản lý của DWNPLY) và Rico. Câu về buổi tiệc là lời đính chính ngập ngừng, không xác nhận đã gặp Dante ở đó. |
| 00161 · 05:59–06:30 | 0x2A9C300C | Hai người đùa về con hổ nổi tiếng hơn Dante. Tách câu đùa khỏi lời dẫn giao diện. |
| 00161 · 14:50 | — | Màn hình phát một bản ghi; lời phát từ bản ghi không nhất thiết do người đứng trước màn hình nói. |
| 00161 · 19:34–19:58 | 0x6841B0A0 | Người phụ nữ trao đổi với Jason và Dre’Quan tại bàn; lời cảm ơn nhắc việc mang các bản ghi tới kín đáo. Không giả định đó là băng vật lý. |
| 00161 · 20:52–21:05 | 0xADE7A5AA | Jason hỏi về sự tin tưởng; Lucia đáp qua điện thoại. Giữ chiều em–anh và nối câu trả lời với câu hỏi, không dịch như lời rủ của người ngoài. |
| 00162 · 00:00–01:11 | — | Nối Jason trên vỉa hè sau cuộc gọi. Thông tin trên điện thoại và mục Nate Will Be In Touch là UI. Sau đó chuyển sang Lucia. |
| 00162 · 01:46–02:16 | 0x676BB263; 0x16761079; 0x2E1D3FC7; 0xE59E2ECA | Abe nói trong cuộc gọi có cả Lucia và Jason. Giữ lời trách, điều kiện và tiếng Tây Ban Nha; bỏ đại từ chỉ một người nếu chưa xác định Abe quay sang ai. |
| 00162 · 02:27–03:30 | — | Lượt nói chuyện ở sân khu nhà tách khỏi cuộc gọi Abe; các cửa hàng có lời khách, nhân viên và thông báo màn hình riêng. |
| 00162 · 07:25–11:10 | — | Có tiếng bộ đàm và lời nền chồng lên gameplay. Cuối clip Lucia ở gần biển Usher, đang trên xe máy; kiểm nối ở 00163. |

### 00163–00164 · Cal ở công viên, Megamundo và đoạn gặp Rafa

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00163 · 00:00–01:10 | — | Nối phần Lucia đi xe máy từ cuối 00162; tên địa điểm và chỉ dẫn trên bản đồ là UI. |
| 00163 · 01:28–01:38 | 0x110ED4FF; 0xD51DDD2A; 0x034DB97D | Cal và Jason ngồi ghế công viên. Cal vừa lo vừa đùa về áo choàng tắm; lời chào ‘Bye, Cal’ bên dưới là Jason, không gộp vào lượt Cal. |
| 00163 · 06:00 | 0x61E67038 / 0xC8406221 / 0x024EA622 (ứng viên) | Jason nói chuyện bên xe với một người khác. Câu đùa ‘chivalry’ có nhiều khóa trùng; chưa chọn biến thể. |
| 00163 · 07:57–08:27 | 0x05C76B43 / 0x61BA245F / 0x1C6B835B (cùng lời) | Jason được đón ở Megamundo. Gustavo xin lỗi về khởi đầu không thuận và khen Jason; đúng cảnh, nhưng ba khóa trùng vẫn chưa phân biệt. |
| 00163 · 10:00–12:10 | — | Tại Megamundo, Andrés gọi tên Gustavo, Max và Alejandro. Sau đó Jason nghe một người trong xe thừa nhận sợ hãi; không coi hình chỉ hiện Jason là bằng chứng anh nói mọi câu. |
| 00163 · 14:23 → 00164 00:00 | 0x0B8C2BD5 | Câu gọi Lu ở cuối 00163 và cùng chiếc xe đầu 00164 là cầu nối; không suy ra lịch chung của các nhiệm vụ thế giới mở. |
| 00164 · 02:30–05:30 | 0xB53C111E; 0x8BCF83A8 | Trong đoạn trao đổi về Rafa, có lời từ xa lúc góc nhìn ở Lucia. Giữ nói lắp và tách lời đối thoại khỏi HUD. |
| 00164 · 06:08–07:10 | 0x1CBC9CC6; 0x550E0D90 | Lucia gặp Rafa trong phòng có đồ chơi. Câu về app và thông báo cập nhật chồng nhau lúc cảnh đổi; metadata gán một số câu cho mã giọng dẫn xuất, chưa đủ để gọi tên người nói theo hình. |
| 00164 · 20:50 | 0x818D97F0 | Tại quán ăn, người đang nói chỉ về Jason và Lucia. ‘These guys’ chỉ đúng hai người, giọng nói đùa; còn lời cười trong mã âm giọng. |
| 00164 · 23:19 | — | Jason mặc áo hoa ở phòng hướng biển, có người ngoài ban công. Kiểm danh tính và mạch cảnh khi mở 00165. |

### 00165–00166 · Ban công Y Hotel, cuộc gọi Nate và kế hoạch mới

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00165 · 00:00–00:22 | 0xABF0E782; 0x00E11165; 0xDC624868; 0xF2F87594 | Nối ban công Y Hotel cuối 00164. Jason nói Lucia trông như ở nhà; Lucia khen cảnh đẹp và trêu về nước nóng; Jason đáp rằng anh tự lắp bình ở nhà cũ. Giữ anh–em đúng chiều. |
| 00165 · 00:23–00:54 | 0x982A6777 (TV) | Bản tin Weazel News về Sir Todd Bancroft phát trên TV. Không gán giọng phóng viên cho Jason hay Lucia. |
| 00165 · 02:34–03:51 | 0xB8662657; 0xA25DFA3F | Lucia nói câu mở đầu và hỏi Nate có đang ở phòng gym không. Nate gọi cô là Juice và nhắc lại lời hứa của cô. HUD ghi Nate là đầu dây kia, không phải chủ thể mọi câu. |
| 00165 · 05:49–06:26 | 0xC86091F4; 0xE5124B5B | Lucia gặp nhóm; thoại tiếng Tây Ban Nha trước cửa tách khỏi trao đổi với Nate. Câu chào ngắn có nhiều biến thể, gồm bản có dòng mờ; chưa quy cùng người nói. |
| 00165 · 07:30–11:50 | 0x626B9F25 | Góc điều khiển chuyển sang Jason tại Vice-Dale Water and Sewer. Lời trao đổi, chữ trên bảng và mục tiêu trên HUD là nguồn riêng. |
| 00165 · 14:44 → 00166 00:00 | — | Cảnh công trường nối qua điểm cắt. Không coi thay đổi góc camera là đổi người nói. |
| 00166 · 08:00–09:00 | 0x65A0E8C5; 0x07F42D81 | Kordell nói với cả nhóm ở Mega Muscle Bootcamp, Francisco đáp. Câu hỏi nhắm nhiều người, không đổi thành lời riêng với Lucia. |
| 00166 · 10:40–10:45 | 0x5CA2ECA5; 0x71D29704 | Andrea được gọi tên; ở câu tiếp theo Jason được nhắc làm việc với Andrea. ‘Sure’ nằm ở dòng mờ, là lượt đáp, không gộp người nói. |
| 00166 · 11:39–11:44 | 0x7D422DF9 | Jason nghe điện thoại ở bàn ngoài trời. Giữ thuật ngữ ‘chuyên viên thẩm định rượu vang’ nhất quán với cảnh trước; người hiện hình không mặc nhiên là người nói. |
| 00166 · 12:10–13:16 | — | Heist Planning là mục giao diện. Cuối clip Jason đi xe sáng màu; đối chiếu đầu 00167. |

### 00167–00168 · Andrea, Karim và cuộc nói chuyện tại bến

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00167 · 00:00–01:30 | — | Tiếp Jason đi xe sáng màu từ cuối 00166; xe và chỉ dẫn đường là bối cảnh hình ảnh/UI. |
| 00167 · 02:12–02:30 | 0x005F157D; 0x9D21B633 | Raul trách cách làm cẩu thả, nói với Andrea; câu dưới mờ là lượt riêng. Sau đó Andrea nói với Jason rằng Lucia tự lo được. Không gộp lời hai người. |
| 00167 · 05:30 | 0x6A1760DC | Nhân viên ở quầy đang thử gọi và nhận xét không ai bắt máy; khác lời của Jason và mục tiêu trên HUD. |
| 00167 · 13:47 → 00168 00:00 | 0x515437C4 | Nối cùng bài đăng trên điện thoại trong xe. Chữ trong ảnh và chú thích bài đăng là văn bản mạng xã hội hư cấu, không phải thoại của tài xế hay Jason. |
| 00168 · 04:10–04:40 | 0x44F7808F; 0xBEDA9D3B | Jason ngồi cùng Karim trong xe. Câu hỏi về ổ cứng sáng, lời đáp mờ; không gán cả hai cho người nói chính trong database. |
| 00168 · 08:40–14:30 | 0x01B2F14E | ‘Quay lại chương trình thường lệ’ là câu nói đùa, không phải thông báo TV. Các lượt nghe từ camera và chỉ dẫn giao diện cần được phân biệt; chưa khóa hết các giọng chồng. |
| 00168 · 15:20–16:10 | 0xDC1AA936; 0x3365D8F7 | Tách lời trong đoạn phim trên laptop khỏi lời nhóm tại bến. Raul nói về thứ có nhiều người nhòm ngó; chuyện người mua là lời của nhân vật. |
| 00168 · 16:56–17:00 | 0xAB417066; 0x18F7CC0D | Jason tưởng Lucia nhắc ca sĩ khác với chính trị gia; Lucia đính chính là cùng một người. SQLite khớp chiều Jason→Lucia rồi Lucia→Jason. |
| 00168 · 17:21 | 0x44BDDD48 | Lucia nhận ra chi nhánh Fleeca mà họ đang tới. Không hiểu ‘our’ là nhóm sở hữu ngân hàng; kiểm cầu nối đầu 00169. |

### 00169–00170 · Kordell, Lucia và Andre

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00169 · 00:00 | — | Mở đầu nối cảnh xe Pfister sáng màu cuối 00168. |
| 00169 · 02:30–02:43 | 0x66017254 | Lucia nói không thích giao du; Kordell đáp mỉa, không thực sự hỏi ý cô. Hai vai được SQLite hỗ trợ. |
| 00169 · 03:35–03:53 | 0x962FB274 | Kordell nhấn lợi ích của việc quen biết rộng; đây là lời khuyên của nhân vật, không phải hệ thống nói. |
| 00169 · 20:17 → 00170 00:00 | — | Lucia mặc áo lưới đi qua cùng hành lang cạnh quầy bar; nối được bằng khung hình. |
| 00170 · 00:42–01:39 | 0xFE44FE56; 0xC821503F | Phân biệt lời tán chuyện, tên thể loại nhạc và lời mời ghé penthouse. Không lấy giờ báo thức trong lời nói làm giờ sự kiện. |
| 00170 · 01:58–02:04 | 0xDAF8575E; 0x53FC0A55 | Nút I'M A TEN là lựa chọn của Lucia khi tương tác với Andre. Andre đáp rằng cô còn tám điểm; giữ nhịp đùa đối đáp. |
| 00170 · 18:54 | — | Cuối clip chuyển sang cảnh Pfister sáng màu trên đường lớn; kiểm cầu nối đầu 00171. |
| 00169 · 12:10–15:35 | — | Ở Riverbank, Kordell và người ngồi đối diện có lời đối đáp từ chuyện cũ; sau đó Lucia gọi Jason và kể lại chuyện gặp Rowan. Phân biệt người đang xuất hiện và người được nhắc trong cuộc gọi. |
| 00170 · 02:54–03:33 | — | Lucia nhận cuộc gọi của Kordell (HUD + khung hình), thay cảnh nói chuyện với Andre ở quầy. Không quy các câu về tiền và chia phần cho Andre. |
| 00170 · 11:10–14:10 | 0xBF011575; 0xA1B6CAF3 | Lời ở quầy và đoạn sau trong phòng có Celine/Andre không phải một lượt thoại. Vẫn để mở những câu chen hoặc lời kể về người thứ ba. |
| 00170 · 15:10–15:30 | — | Menu Makeup ở Bellissima là giao diện, không phải lời nói. |

### 00171–00172 · Câu chuyện làm cha và đêm mở VYB

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00171 · 00:00 | — | Tiếp cảnh Pfister sáng màu trên cao tốc từ cuối 00170; lời nhạc nền tách khỏi người đang lái. |
| 00171 · 05:45–06:35 | 0x6FC135C7; 0xF0B2B7AC | Lucia và Jason đứng cùng ở đoạn chuyển cảnh; có nhiều lượt liên tiếp. Sang cảnh khác, Jason nói chuyện với Raul. Không gán loạt câu chỉ vì có cùng nhân vật trong hình. |
| 00171 · 06:32 | 0xED0BB1CE | Raul nói Valentina đã đem đồ tới; Valentina được nhắc tới, không phải người nói. |
| 00171 · 08:55–10:33 | 0x34FE64DD; 0x9C433389; 0xBC3E75A7 | Raul kể về con trai và nói trẻ nhỏ học theo người lớn; Jason dùng thành ngữ đảo để trêu rằng con không giống bố. Sau chuyển cảnh có giọng vang lại, không phải lượt nói mới. |
| 00171 · 11:18–12:12 | 0x166DA738; 0x08200965; 0x436E7EE9 | Jason kể lại cho Lucia. Lucia nghi ngờ động cơ của Raul và trấn an Jason về chuyện làm cha. Ý kiến của Lucia không bác bỏ hay xác nhận Raul có con. |
| 00171 · 18:12 → 00172 00:00 | 0x78C51939 | Cùng hồ bơi và Lucia. Địa chỉ VYB trong Doigt D’or đến từ thông báo tin nhắn mang tên Dre’Quan, không phải khách bên hồ nói. |
| 00172 · 03:39–04:17 | 0xC1D8066D; 0x735EE978; 0x6FEE17E1 | Dre’Quan giới thiệu văn phòng và VYB với Lucia, gọi cô Loony và nói về vai trò tại Only Raw Events. Jay được nhắc tới, không phải người nghe tại chỗ. |
| 00172 · 05:44–06:45 | 0xFCBA77FD | Dre’Quan nói sẽ giới thiệu Royce với Lucia; các lượt nhóm tách khỏi đoạn hai người lên cầu thang. ‘Người nhà’ ở đoạn riêng chỉ sự thân thiết, không phải xác nhận huyết thống. |
| 00172 · 08:10–09:30 | — | Giao diện đèn/sân khấu tách khỏi lời nhóm nhạc và nhân viên. |
| 00172 · 10:34–15:54 | — | Jason xuất hiện trong phần sự kiện VYB. Lời của Dre’Quan, nhóm khách, nhạc nền và thông tin trên thẻ khách là các nguồn khác nhau. Cuối clip HUD hiển thị KD; không tự suy người đang nói từ HUD. |

### 00173–00174 · VYB, cuộc gọi của Nate và Janice

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00173 · 00:00 | 0x3DA6A90E; 0x31566D95 | Mở đầu cùng sàn VYB với cuối 00172. Câu sáng gọi Jay ra phía trước; dòng mờ về quảng bá là lượt khác. Không tự gán cả hai cho KD vì tên trên HUD. |
| 00173 · 02:04–02:14 | 0xF567F98E | Dre’Quan nói về việc khôi phục VYB; phụ đề giữ lối chơi âm vibe–VYB. Người nghe không xác định chỉ từ góc nhìn Jason. |
| 00173 · 04:03–04:36 | — | Đoạn trêu nhau về ngành thu âm diễn ra cùng lúc nhạc/đám đông trên sàn; tin nhắn hiện riêng, không nhập với lời thoại. |
| 00173 · 06:30–08:15 | — | Chuyển giữa khu hậu trường/khách và lời xướng tên DWNPLY; phân biệt lời trên mic với lời nhân vật đứng gần. |
| 00173 · 11:30–13:34 | — | Jason gọi Lucia; ở đoạn hậu trường sau đó nhiều giọng và phụ đề hai dòng. Không chốt người nói cho các câu chen chỉ theo màu dòng. |
| 00173 · 18:28 → 00174 00:00 | 0x3AC88798; 0x487E2303 | Lucia trên ban công, cùng cuộc gọi Nate. Nate khoe; Lucia đáp trêu. Không gán lời qua điện thoại cho người hiện hình. |
| 00174 · 00:10–00:23 | 0x902174EB; 0x21C49833 | Nate nói có quà; Lucia đáp riêng. ‘Swolemates’ là đùa về bạn tập chí cốt, không phải tình cảm đôi lứa. |
| 00174 · 00:37–01:12 | — | Lucia chuyển sang cuộc gọi khác rồi nói trực tiếp với Jason. Thông báo thành tích DWNFALL và tiền từ Dre’Quan là giao diện, không phải lời ai trong phòng. |
| 00174 · 06:50–10:35 | — | Cảnh nhóm rồi chuyển sang Lucia và Nate ở sân bay; giọng nhân viên, lời nhóm và thoại riêng không gộp thành một đoạn. |
| 00174 · 13:10–14:12 | 0xDABDBC03; 0x027167BF; 0xF03BC354 | Nate xưng là Patrick với Janice. Tách tên xưng trong cảnh khỏi danh tính nhân vật; hỏi về Syrah, Janice đáp về vang Côte-Rôtie. Không dùng tên do ASR đoán. |
| 00174 · 19:03 | — | Cuối clip sang cảnh nhân vật áo phản quang; đồng hồ đếm là UI, không phải giờ trong cốt truyện. Kiểm cầu nối đầu 00175. |

### 00175–00176 · Chuyện hầm rượu, cảnh hồ bơi và Tommy

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00175 · 00:00 | — | Nối đúng phân đoạn sân bay cuối 00174; đồng hồ góc màn hình là UI. Phân biệt giọng qua thiết bị với nhân vật hiện hình. |
| 00175 · 02:23–02:55 | 0x9101E29A | Góc theo Lucia trong hành lang. Người đi cùng ví chỗ kín với hầm rượu để trấn an; không phải tên phòng hay mô tả một hầm rượu thật. |
| 00175 · 04:18–04:45 | 0x2CCAE843 | Lucia cầm chai; ‘vintage’ chỉ niên vụ của vang trong màn đối thoại, không phải phong cách đồ cổ. |
| 00175 · 05:30–22:40 | — | Nhiều chuyển góc giữa Jason, Lucia và nhóm phụ; thẻ mục tiêu, lời qua thiết bị và phụ đề là các lớp khác nhau. Chưa xác minh hết các câu chen hoặc ngắn. |
| 00175 · 24:56 → 00176 00:00 | 0x315B509A | Hai clip nối tại cùng cảnh xe sáng màu; Vapid Reclaimer là tên xe trên UI, không phải lời nói. |
| 00176 · 01:40–07:30 | — | Cảnh đổi điểm nhìn Jason/Lucia rồi chuyển bối cảnh ở bến; để mở các lời từ ngoài khung, không lấy nhân vật đang điều khiển làm mặc định. |
| 00176 · 09:04–09:15 | 0xEAD34B50; 0xA118B7D8; 0x12931ACF | Tách lời khách về tấm ảnh khỏi lời nhân viên đưa dừa cho cả Jason và Lucia. Câu đáp mờ ở cue kép là lượt khác. |
| 00176 · 10:40 | 0xDCAA9C46; 0x600962D7 | Jason nói với Lucia về việc đón Tommy nếu cần rời đi. Phương án có điều kiện, không phải đã quyết định. Hai bản cùng lời nguồn, chưa khóa biến thể. |
| 00176 · 12:00–15:05 | 0x47B781BE; 0x196709E7 | Nút nắm tay và màn hình Reminders là UI. Cuối clip hai người ở lối đi cây cọ; kiểm nối đầu 00177. |
| 00176 · 08:50 | — | Thẻ TWO WEEKS LATER xác nhận bước nhảy thời gian giữa hai cảnh này (bến → hồ bơi); không dùng để dựng trục thời gian chung cho các đoạn gameplay khác. |
| 00176 · 14:30–14:55 | — | HUD hiện cuộc gọi nhóm Abe với Jason; Lucia cầm điện thoại. Tách tiếng người gọi và lời đáp, chỉ dùng HUD để nhận diện cuộc gọi. |

### 00177–00178 · Hình xăm, Tomás và lời hứa với Tommy

| Mốc | Mã câu nếu khớp | Ngữ cảnh và lưu ý |
|---|---|---|
| 00177 · 00:00–00:11 | 0xB673CABC; 0xE5C9A97F | Nối cảnh nắm tay cuối 00176. Sau cuộc gọi nhóm, Lucia nói riêng với Jason và chưa muốn tính chuyện đó khi chưa có tin chắc chắn. |
| 00177 · 00:36–01:33 | 0x8EFA7820; 0x1901F8CB; 0x4480D11C | Lucia đề nghị xăm cho Jason và nhắc chuyện từng xăm trong tù. Phân biệt tiếng đáp mờ với câu đang sáng. Cô nói không chắc về gốc tên Tomás/Tommy. |
| 00177 · 02:57–03:18 | 0x6D9C3931; 0xA36FFABD; 0x3CF2ADC0; 0xF40F4619 | Đi cạnh nhau ngoài tiệm, Jason trêu Lucia về chữ sinh đôi và Lucia trêu lại về hai cách gọi Tom/Tomás. Các biến thể cùng nguyên văn và vai; chưa xác định key thực tế ở runtime. |
| 00177 · 03:29–05:35 | 0x48BAC5FB; 0x50F2000B | Valentina được xác nhận qua HUD cuộc gọi. Lời khuyên về thỏa thuận tốt thay vì chốt nhanh là lời của Valentina, không phải người đi cạnh Lucia. |
| 00177 · 06:50–10:36 | — | Y International Hotels và sau đó Ocean Beach Marina là các cảnh khác nhau. Tách cuộc gọi hiển thị trên HUD khỏi lời nói trực tiếp và chữ mục tiêu. |
| 00177 · 11:30–12:50 | — | Jason và Lucia gặp Raul ở bến; không gán câu ngoài khung vào người đang hiện hình. Cuối clip là cảnh trên thuyền, nối 00178. |
| 00178 · 00:00–02:30 | — | Tiếp cảnh thuyền đêm từ 00177; tên thuyền ‘Ships And Giggles’ đọc từ hình, không phải lời thoại. |
| 00178 · 04:10–05:50 | 0xF688F54C; 0xE3FB5031 | Jason trấn an Lucia, hai người sẽ tiếp tục ở bên nhau và đón Tommy. Hai mẩu nguồn nối thành một lời ở đoạn xe cũ; sau đó Lucia gọi Andrea. |
| 00178 · 07:20–10:30 | — | Cuộc gọi Abe và cuộc gặp Andrea ở khu khán đài là hai cảnh. Lời của nhân vật về người khác là lời kể, không tự biến thành xác nhận sự việc. |
| 00178 · 11:10–13:47 | — | Starting From Zero là tên mục trên bản đồ. Cuối đoạn là mô tô nước tím ở bờ đô thị ban ngày, kiểm nối đầu 00179. |

## Gameplay v2 · 00179 · Rà mẫu (chưa QA từng câu)

| Clip · Mốc | Key / ứng viên | Ngữ cảnh |
|---|---|---|
| 00179 · 00:00–02:15 | — | Nối mô tô nước tím tại bến từ cuối 00178. Sau đó hình chuyển sang Lucia đi bộ; tách chữ mục tiêu và HUD khỏi lời ngoài khung. |
| 00179 · 02:19–02:46 | 0xA8674872 | Lucia đọc lời nhắn hẹn ở quầy bar sân thượng Açaí Dreams. Phân biệt người đọc lời nhắn với người viết lời nhắn. |
| 00179 · 02:46–03:19 | 0xF5C650F7; 0x24BC2EDA; 0x87A3F4A8; 0x55891073 | Dòng phụ đề mờ «Oh» là phản ứng riêng. Ngoài High Life Hotel, Jason lo Lucia vào một mình; Lucia đáp lại anh và nói rõ về ổ cứng. Xưng hô anh–em được xác nhận trong cảnh này, không áp cho NPC. |
| 00179 · 03:48–04:55 | 0x696BA3C9 (ứng viên) | Lucia và Jason nói ở cửa thang máy; ở quầy Açaí Dreams nhân viên chỉ Lucia tới buổi tiệc riêng. Hai lượt thoại có người nghe khác nhau. |
| 00179 · 05:15–07:55 | — | Buổi gặp trên sân thượng đổi giữa các góc nhìn của Lucia và Jason. Không gán giọng ngoài khung cho người đang hiện hình. |
| 00179 · 09:10–14:27 | — | Cảnh đối thoại trong phòng rồi chuyển ra ban công. Tên cơ quan National Office of Security Enforcement xuất hiện ở phụ đề; phân biệt lời kể nhân vật với sự kiện đã kiểm chứng. |
| 00179 · 14:30–17:50 | 0xC0DA8094 (ứng viên) | Cảnh nghỉ đêm tiếp sang sáng; lưu dấu In Italian, không lấy ASR tiếng Anh để gán người nói. The Game Archivist là dấu video. |
| 00179 · 18:10–19:50 | 0xDA25795F; 0x2843959A | Vinny và Liz được giới thiệu trước Kevin. Savage Mentality Mindset là tên chương trình; các key lặp ở patch khác cần kiểm ngữ cảnh riêng. |
| 00179 · 20:10–26:16 | — | Chuyển lên trực thăng; tách lời qua tai nghe khỏi chữ giao diện và lời nói trực tiếp. Cuối clip còn ở trên không gần bờ; kiểm điểm nối ở đầu 00180. |

## Gameplay v2 · 00180 · Rà mẫu hai phần nối tiếp (chưa QA từng câu)

| Clip · Mốc theo video nguồn | Key / ứng viên | Ngữ cảnh |
|---|---|---|
| 00180 · 00:00–02:10 | 0x130799C9 | Nối chuyến trực thăng từ cuối 00179; khẩu hiệu của Mindset là lời qua tai nghe, không phải HUD. «G» giữ như phụ đề, không tự mở rộng tên. |
| 00180 · 02:10–15:04 | — | Các cảnh chơi có đổi nhân vật, thoại radio và thoại trực tiếp đan xen. Không lấy góc camera để gán toàn bộ câu cho Jason hoặc Lucia. Hình cuối phần một nối trực tiếp đầu phần hai. |
| 00180 · 15:04–15:45 | 0x146438E9; 0x991A3B7A | Đầu phần hai tiếp cảnh bay, rồi cả nhóm nói chuyện dưới sân. «Birds» chỉ hai trực thăng trong cảnh; «we are back» là trở lại guồng, không phải vừa quay về một địa điểm. |
| 00180 · 15:45–17:15 | 0x74367573 | Taking Liberties hiện dưới dạng tên nhiệm vụ. Jason và Lucia vào căn hộ; dấu In Italian là nhãn ngôn ngữ phụ đề, không phải câu thoại. |
| 00180 · 17:26–17:58 | 0xA11D8DBA; 0xAAE3A146; 0xCC1F6381 | Người đối thoại nhắc con trai và ảnh của bé; Lucia yêu cầu đừng lôi bé vào. Lời hứa về danh tính trong thang máy chỉ là điều nhân vật nói. |
| 00180 · 18:10–21:40 | — | Cuộc họp tách khỏi cuộc đối thoại ngoài hành lang. Giọng chồng và tên riêng cần xác minh, không lấy bản chép tự động làm bằng chứng duy nhất. |
| 00180 · 21:47–23:20 | 0x5904CAF3; 0xBD163D1A | Lucia hỏi Jason về tin nhắn Vinny và nói hai người có lẽ đã đặt cược nhầm người. Tin nhắn Vinny hiện ở HUD, không phải lời đang nói trong phòng tập. |
| 00180 · 25:35–26:52 | 0xD261050A | Lucia nói chuyện với Darden ở khu ghế sát cửa kính; Jason đang ở phía xa. Không hiểu lời mở đầu làm thân là quan hệ vốn thân thiết. |
| 00180 · 27:47–28:59 | 0x8EDB5F37 / 0xE98486B8 (hai key trùng) | Jason lái xe màu cam; cuộc gọi về bệnh viện và sinh con riêng với chỉ dẫn dẫn đường. Chưa xác minh biến thể key cuộc gọi; kiểm nối đầu 00181. |

## Gameplay v2 · 00181 · Rà mẫu và đối chiếu SQLite (chưa QA từng câu)

| Clip · Mốc | Key / ứng viên | Ngữ cảnh |
|---|---|---|
| 00181 · 00:00–00:33 | 0x8EDB5F37 / 0xE98486B8 (hai key trùng) | Nối xe màu cam từ 00180. Jason lái Mattia đến bệnh viện, không phải chở Lucia đi sinh. Tách giọng qua điện thoại, câu tiếng Ý và đồng hồ nhiệm vụ. |
| 00181 · 00:50–01:05 | 0xD04D3E72; 0x9E925AF5; 0xD3CBC56F | Mattia lo bỏ lỡ lúc vợ sinh, Jason trấn an. SQLite khớp lời nguồn và từng vị trí/key; xác định người nghe theo đoạn hội thoại. |
| 00181 · 01:17–02:25 | 0x083AEEB3; 0xDA9C9377 | Cuộc gọi vào St. Vitus Medical Center tách khỏi người đang nói trong xe. HIPAA là chữ trong thoại, không chép theo ASR thành hip-hop. |
| 00181 · 03:00–03:49 | 0xBEF13C93; 0x5E5B6C81 | Tại bệnh viện, Mattia nói với Jason về dự định đưa vợ con rời Vice City. Đó là dự định của Mattia, không phải quyết định đã thực hiện hay lời thoại về Tommy. |
| 00181 · 04:21–05:06 | 0x3614EC8F; 0x68D3520B; 0x7EB67DD1 | Jason kể lại việc sinh con của vợ Mattia; Lucia đáp lại dè dặt và hai người nói về thỏa thuận Giorgio. Đây là hai cuộc trao đổi riêng. |
| 00181 · 06:30–08:15 | — | Vinny nói với cả Jason và Lucia trên sân thượng; sau đó đổi cảnh. Không gộp thoại của nhóm với tiếng ngoài khung. |
| 00181 · 08:15–15:53 | — | Đoạn chơi tập trung vào Lucia trên tàu; lời bộ đàm, phụ đề và chữ nhiệm vụ là các lớp riêng. Tiếng nói trùng và câu không có tag cần nghe lại. |
| 00181 · 16:05–17:32 | — | Jason và Lucia nói tại khu ghế ngoài trời; sau đó sang buổi họp của nhóm trong phòng tối. Kiểm nối tại đầu 00182; không cố định trình tự cho các nhánh thế giới mở. |

## Gameplay v2 · 00182 · Rà mẫu hai phần nối tiếp (chưa QA từng câu)

| Clip · Mốc theo video nguồn | Key / ứng viên | Ngữ cảnh |
|---|---|---|
| 00182 · 00:00–01:35 | 0x6B6D7881; 0x25EC6E60 | Nối cuộc họp cuối 00181. Kevin giơ tay rồi chất vấn về thương hiệu; đây là lời nói với cả nhóm, không phải lời riêng với Jason. Có câu chen ở dòng mờ. |
| 00182 · 00:32–00:35 | 0x3C2F1AE5 (chờ xác minh) | Phụ đề cho thấy Vinny: trong khi nguồn dùng Vinny. và SQLite ghi Jason là speaker VERIFIED. Không tự biến dấu câu thành bằng chứng về tag, không sửa hay xác nhận người nói chỉ dựa vào một nguồn. |
| 00182 · 01:50–05:45 | — | Chuyển ra bờ nước và đi thuyền ban đêm. Mamacita là cách gọi trong từng lượt, không chứng minh quan hệ gia đình. The Game Archivist là dấu video. |
| 00182 · 05:45–15:02 | — | Cảnh chơi quanh tàu hàng luân phiên góc nhìn; tách lời qua bộ đàm, hội thoại nghe trực tiếp và chữ mục tiêu. Phần một kết ở tàu, phần hai tiếp cùng cảnh, không phải một nhiệm vụ mới. |
| 00182 · 15:02–19:20 | — | Tiếp cảnh đêm từ phần một; lượt chơi và cảnh cắt đổi góc nhiều lần. Câu ngắn thiếu phụ đề và lời trùng chưa đủ căn cứ để gán người nói. |
| 00182 · 20:00–21:25 | 0x4AB8E40B; 0x6A3A230D (ứng viên) | Các cue về podcast và Mensroom xuất hiện trong bản nhận dạng và bảng nguồn. Chưa gán chắc người nói qua bộ đàm, không dùng giọng ASR để chọn biến thể. |
| 00182 · 22:20–28:08 | — | Hình tiếp sang cảnh trong nhà, rồi bãi xe ban đêm. HUD và lời nhân vật là các lớp riêng. Cuối clip còn cảnh bãi xe; kiểm nối đầu 00183. |

## Gameplay v2 · 00183 · Rà mẫu và đối chiếu SQLite (chưa QA từng câu)

| Clip · Mốc | Key / ứng viên | Ngữ cảnh |
|---|---|---|
| 00183 · 00:00–02:00 | — | Tiếp phần chơi ban đêm cuối 00182. Cắt giữa hình trong nhà và bãi xe; đừng coi giọng bộ đàm là của nhân vật đang điều khiển. |
| 00183 · 02:00–12:12 | — | Nhiều tiếng hiệu ứng lớn lấn lời; nhận dạng bỏ sót những câu thấy trên hình. Ghi đây là rà mẫu, để mở người nói và biến thể radio. |
| 00183 · 12:16–13:45 | 0xE41005AC; 0x505D5E45; 0x1215E54F; 0x228B863A | Các lượt hỏi về chương trình, than danh tiếng và nói chuyện về nhà diễn ra khi nhóm gặp lại. Không gán người nói theo một khung hình duy nhất. |
| 00183 · 13:45–14:55 | 0xFF03BE27 (ứng viên) | Cảnh chuyển về căn hộ ánh đỏ. «Back on top» nếu khớp câu là nói trở lại thời kỳ đắc thế, không phải quay về tầng trên. |
| 00183 · 14:55–15:22 | 0x15FF5D06; 0x3C5629B3; 0xBF2BAF5C; 0xE0E4F2CE | Giorgio đón cả Jason và Lucia trong văn phòng; chuyển cận Jason không đổi người nghe. Bốn câu đều hướng tới hai người, gồm lời nói đùa về món quà và tự do. |
| 00183 · 15:22–17:55 | 0x88CD1411; 0x7490EB95 | Camila ở đầu bên kia cuộc gọi, khác với hai người ngồi trước bàn. Tách lời hứa của Giorgio khỏi tình trạng đã được xác nhận. |
| 00183 · 20:30–22:10 | 0xE5B9423D; 0x1BD82E7A; 0x20887F93 | Trong xe đỏ, câu chuyện hang động và penthouse là chuyện ví von/đùa. Không coi nghi ngờ về Gigi là sự kiện. Cuối clip Lucia xuống xe trước Lucretia Law Group; kiểm nối đầu 00184. |

## Gameplay v2 · 00184 · Rà mẫu và đối chiếu SQLite (chưa QA từng câu)

| Clip · Mốc | Key / ứng viên | Ngữ cảnh |
|---|---|---|
| 00184 · 00:00–01:29 | 0x15B612BA; 0x7C8ABE1A; 0xCC65DDCF | Nối cửa Lucretia Law Group từ 00183. Tách lễ tân với Abe trong phòng; Abe mỉa cả Jason lẫn Lucia khi nói về Giorgio và Camila. |
| 00184 · 01:35–03:20 | 0xC3EFCA23; 0xCFB5E1AF | Abe nói về thỏa thuận và châm chọc; Lucia nhấn mạnh chỉ cần Tommy, con của họ. Lời nhân vật về ân xá không phải xác nhận đã có kết quả. |
| 00184 · 05:45–06:49 | 0x9A6F13AA | Cuộc gọi Abe qua HUD tách khỏi cảnh thang máy: Lucia nói với Jason là hai người sẽ chăm Tommy dù ra sao. |
| 00184 · 09:30–10:15 | 0x9F5282F9 / 0xDF156204 (lời trùng); 0xDEDBF44A | Trước văn phòng, Lucia hình dung cuộc sống với Tommy: bóng chày và làm bài tập. Chưa chọn key trùng cho câu bỏ đời phạm tội. |
| 00184 · 10:20–13:20 | — | Lượt làm việc với Abe và Sandy khác nhau; các sự kiện quá khứ được kể lại trong hồ sơ, không coi là cảnh đang diễn ra. |
| 00184 · 13:43–15:16 | 0xA92D8A04; 0xDC81F0AC | Trong xe đỏ, Jason trấn an về tiền, Lucia mong con không thiếu những thứ cần thiết. Các địa điểm mới là ý định, chưa phải nơi họ đã chuyển đến. |
| 00184 · 15:42–19:39 | — | Về lại căn hộ và gặp Giorgio bên bàn bi-a. Tách lời qua điện thoại, ví von và giao diện bi-a. Lời khẳng định của Giorgio không xác thực kết quả thỏa thuận. |
| 00184 · 19:43–23:07 | — | Cảnh Jason bên khu bờ nước xen với Lucia trong căn hộ; không để góc máy gán nhầm lời cuộc gọi. Cuối clip còn ở trong căn hộ, cần kiểm nối 00185. |

### Gameplay v2 · 00185 (rà mẫu, chưa QA từng câu)

| Clip · mốc | Key hoặc đầu mối | Ghi chú |
| --- | --- | --- |
| 00185 · 00:00–00:28 | 0xBBB9F7FC; 0xD403288E / 0x7065AF8D | Nối căn hộ từ 00184. Giorgio nói với Lucia; câu hỏi ân xá có hai bản nguồn trùng, không gán một cách võ đoán. |
| 00185 · 01:07–01:21 | 0xF5813A5D; 0xDA940483 | Lucia đáp tiếng cười, rồi công tố viên tự giới thiệu và đáp với Lucia. Hai lượt nói tách biệt; kiểm phụ đề và SQLite. |
| 00185 · 02:43–02:55 | 0xD2763554; 0xE0C5D1F3 | Công tố viên nêu khả năng miễn truy tố cho mẹ con Lucia; Lucia hỏi Jason có phải gánh hết tội. Đây là đề nghị, không phải kết quả đã xảy ra. |
| 00185 · 03:33–06:16 | — | Chuyển sang Jason trong phòng hỏi cung và khu tạm giữ. Không gán lời ngoài khung theo nhân vật đang điều khiển. |
| 00185 · 09:26–10:59 | 0x8C3370C6; 0x34B03F4D | Lucia gọi điện kể lại đề nghị trong căn hộ. Đây là cuộc gọi, không phải cảnh gặp lần thứ hai. Radioactive là ẩn dụ chỉ tình thế của cô. |
| 00185 · 13:28–21:55 | — | Trở lại Jason; lời trực tiếp, tiếng điện thoại và HUD cần tách theo tín hiệu từng câu. |
| 00185 · 22:10–26:33 | — | Đổi sang Lucia ở khu nhà thấp tầng. Lời ngoài khung chồng hiệu ứng chưa gán; nối tiếp ở 00186. |

### Gameplay v2 · 00186–00187 (rà mẫu, chưa QA từng câu)

| Clip · mốc | Key hoặc đầu mối | Ghi chú |
| --- | --- | --- |
| 00186 · 00:00–00:59 | — | Nối khu nhà từ 00185, rồi Jason và Lucia gặp lại nhau; người thứ ba có thoại riêng, không kế thừa người nói theo góc máy. |
| 00186 · 01:20–02:53 | 0x048469F4 | Lucia giải thích với Jason vì sao các tệp quan trọng. Lời về thỏa thuận vẫn có điều kiện, không xác nhận công tố viên đã đồng ý. |
| 00186 · 03:06–06:25 | — | Bối cảnh Key Lento Marina. Tách lời Cal, lời chào của người ở bến, thoại Lucia và thông tin HUD. |
| 00186 · 06:40–22:22 | — | Quay về khu căn hộ; nhiều âm thanh ngoài khung và hiệu ứng chen nhau. Không gán hàng loạt lời thoại ngắn cho nhân vật đang điều khiển. |
| 00187 · 00:00–01:34 | — | Nối cảnh đêm từ 00186, sau đó cắt sang ban ngày; không dùng chỗ nối để gán người nói cho các câu ngoài hình. |
| 00187 · 02:07–02:47 | 0xE0F408BA; 0x4FD097EB | Trong xe, Lucia bàn với Jason về liên hệ lại công tố viên và đón Tommy. Statewide là cách gọi tắt người có chức vụ, không phải xe. |
| 00187 · 03:30–05:18 | 0xE2D1EB1B | Tách đoạn ở nhà Cal và cảnh Jason/Lucia trên cầu. Lucia nói thỏa thuận ban đầu chỉ dành cho mình; xưng em với Jason. |
| 00187 · 07:35–11:35 | — | Đoạn kết xen cảnh văn phòng, đời sống và thăm gặp sau phần tên ê-kíp; không biến các đoạn dựng xen thành một cuộc thoại. |
| 00187 · 11:40–12:06 | — | Cảnh sau phần tên ê-kíp tại bàn máy tính, tách khỏi lượt thoại ở khu thăm gặp. |

### Gameplay v3 · 00000 (mở đầu; xác minh cụm 00:31–00:59)

- 00:31.2 và 00:32.7: tag `Cop` trên dòng sáng; hai lời đáp mờ là hai lượt khác, từ Jason rồi Lucia theo cảnh và chú giải của Tung.
- 00:50.9 và 00:58.7: `Stranger` là nhãn hiện hình cho Lucia và Jason khi chưa quen. Câu về xe của mẹ là lời mỉa. Tách lượt đáp mờ, không lấy bản ghi người nói SQLite làm nhãn thứ hai.
- Sau 00:59 có thêm đối thoại, đoạn tên ê-kíp xen cảnh, rồi chuyển sang Lucia tại trại giam; chưa khớp các tag còn lại với key. Đây là thứ tự trong clip, không phải timeline chung.

### Gameplay v3 · 00000–00001 (rà mẫu, chưa QA từng câu)

| Clip · mốc | Key hoặc đầu mối | Ghi chú |
| --- | --- | --- |
| 00000 · 00:59–02:40 | 0x00A3B97E | Cảnh mở đầu xen chữ ê-kíp: Jason và Lucia vẫn hiện Stranger ở lượt trong xe. Câu trộm cho mẹ nối lời mỉa lúc trước; chưa gắn mọi biến thể. |
| 00000 · 03:00–03:43 | 0x4864692A; 0x4EA3F5A9; 0xE90E3761 | Lượt nói Jason/Lucia đã gọi bằng tên. Câu tay trộm xe là trêu nhau khi đã sống chung; không bê xưng hô ở đây về cảnh Stranger. |
| 00000 · 05:20–06:20 | — | Ghi nhận chuyển cảnh Lucia và cuộc gọi; lời qua máy, nhân viên quán và tên ê-kíp không gán tag cho nhau. |
| 00000 · 06:25–07:47 | 0x0B68C554; 0x09B8A34A; 0x0CCA9062; 0x47E5869B | Cảnh Prologue trong trại: Yolanda qua cửa sổ, Lucia nói với Zoey cạnh giường, rồi Wilson trả lời ngoài khung. Reigns bị sa thải là lời Wilson, không suy thêm. |
| 00001 · 00:00–02:05 | — | Nối hành lang từ 00000. Thoại Wilson, các nhân vật ở phòng sinh hoạt và lời nền hành lang là các lượt khác nhau. |
| 00001 · 02:08–02:55 | 0x630854EF; 0xE7E94BFC; 0xF686E937; 0x6CFBD67F | Buổi hỏi của Stefanie; Lucia và Stefanie xưng tôi–cô. Bàn về ra tù có giám sát, không phải quyết định đã có. Câu hỏi gọi tên Lucia có nhiều bản nguồn, chưa chọn key. |
| 00001 · 03:00–05:56 | — | Chèn hồi tưởng với góc nhìn Lucia; không gán lời của cảnh đó cho Stefanie đang nói trong buổi gặp. |
| 00001 · 06:00–06:55 | 0xE358F94F; 0x4BBC48DC | Quay về buổi gặp. Hồ sơ nêu địa chỉ dự định; không coi câu hỏi giữa hai người là xác nhận thủ tục đã xong. Lời kế sau câu hỏi của Lucia bị ASR nghe không rõ, để mở. |
| 00001 · 07:00–07:48 | 0xC2FEAF58 | Chuyển sang chương Gone Fishing; Cal xuất hiện cùng Jason trên thuyền. Nối 00002 từ đoạn này, không coi số thứ tự clip là timeline chung. |

### Gameplay v3 · 00002–00004 (rà mẫu, chưa QA từng câu)

| Clip · mốc | Key hoặc đầu mối | Ghi chú |
| --- | --- | --- |
| 00002 · 00:00–01:25 | 0x9E2C755E; 0x28888A14; 0x3ADB2EB9; 0x857CC3FB; 0xFDF1B4E7 | Nối Gone Fishing. Cal kể suy đoán rồi nói thích câu cá; Jason nâng chai đáp. Góc máy nhìn Jason không đồng nghĩa Jason nói. Không đưa lời đùa vào hồ sơ như sự kiện. |
| 00002 · 01:25–04:49 | — | Tiếng Donnie qua liên lạc, câu nói trên thuyền và HUD là các nguồn riêng. Những cue ngắn hoặc chồng tiếng chưa gắn hết key. |
| 00002 · 04:50–06:48 | 0x4044E871 | Jason hỏi Cal về Brian; Brian không trực tiếp tham gia cuộc thoại. Cảnh trên thuyền nối sang clip 00003. |
| 00003 · 00:10–00:25 | 0xA0DDE8E4; 0x92D74CD7; 0x5C1BDF61; 0xA24345EF | Cal ngập ngừng, Jason đáp. Người nói không đồng nhất với nhân vật trong khung. Donnie là người được nhắc tới. |
| 00003 · 00:25–00:54 | — | Chuyển từ thuyền sang bờ và thấy biển Sunfish RV Park; dòng ngoài khung sau chuyển cảnh chưa khớp đủ. |
| 00004 · 00:10–01:16 | 0x1DA16D69; 0x7BED0DBC | Nối khu trại. Donnie và Kingfishers có tag riêng; Kingfishers là nhãn nhóm, chưa xác minh tên từng người. Không mặc định Jason là người nghe mọi lời ngoài khung. |
| 00004 · 01:16–04:05 | — | Phân biệt các đoạn chơi và thoại ngắn với chữ HUD; chưa gán biến thể chồng hiệu ứng. |
| 00004 · 04:09–06:10 | 0x12DD18C5; 0x4F60782F | Donnie nói với Jason dù hình theo Jason; chưa rõ vật được nói tới ở chữ it. Cuối clip Donnie gọi Jason từ ngoài khung ở khu nhà xe, nối 00005. |

## Gameplay v3 · 00005–00007

Rà mẫu bằng hình lấy theo khoảng, cửa sổ ASR và đọc lại tag trực tiếp ở mốc chọn; chưa QA từng dòng. Mốc tính theo clip, không phải timeline toàn game.

| Clip · mốc | Key | Ngữ cảnh xác minh |
|---|---|---|
| 00005 · 00:00–00:35 | 0x97ECD91D;0xC8CF432E | Nối khu nhà xe. Tag nhóm Kingfishers và lời Jason chồng lên nhau; giữ hai người nói riêng. Không suy ra thành viên hay người nghe từ góc máy. |
| 00005 · 00:35–01:38 | — | Donnie và Jason rời khu trại; Donnie có lời thúc giục trùng nhiều key, chưa chọn biến thể. |
| 00006 · 01:56–02:01 | 0xD3A5BDB9 | Donnie nói với Jason khi hai người về bến; Brian chỉ được nhắc tới. |
| 00006 · 02:52–03:49 | 0x2DCCC979;0xB49E0B9A | Donnie và Jason gặp Brian ở bến; Jason đáp Donnie về người trả công, sau đó Brian hỏi Jason. |
| 00006 · 07:24–07:42 | 0xEB6BE44F | Jason hỏi Cal về việc ở cùng chị gái và chồng chị ấy; Cal nói họ đã có thỏa thuận riêng. |
| 00007 · 00:00–00:37 | — | Tiếp từ đoạn Jason chở Cal về. Cal nói với Jason ở cửa xe; không nhập vào cuộc gọi sau. |
| 00007 · 02:30–04:50 | 0x387D7E04;0x8BD624B4;0x5DFDC900;0xD47DB602 | Bản ghi điện thoại trại giam khác Lucia. Lucia báo khả năng được ra; Jason trả lời từ đầu dây bên kia. Xưng anh–em cho chính cuộc gọi này. Bản trùng câu bảng 324 có lời kề khác, giữ nguyên. |
| 00007 · 05:10–06:08 | 0xBD38A748 | Cảnh ban ngày riêng với Brian. Jason chào Brian; không phải lời với Lucia. |
| 00007 · 07:10–07:46 | — | Cuộc gọi khác ở nhà, dẫn sang clip 00008; chưa gán key và người gọi. |

## Gameplay v3 · 00008–00010

Rà mẫu theo cửa sổ audio và khung hình; kiểm tag trực tiếp tại các mốc đã khớp. Mốc bên dưới tính theo từng clip, không phải timeline của cả game.

| Clip · mốc | Key | Ngữ cảnh xác minh |
|---|---|---|
| 00008 · 00:00–03:35 | — | Jason ở nhà sau cuộc gọi clip trước; thao tác trong nhà và gợi ý trên HUD không phải thoại. |
| 00008 · 04:20 | 0xFF0B2FEF | Tin nhắn Donnie gửi Jason về việc đỡ lời với Brian và phần tiền để trong hòm thư. Không biến tên tiêu đề SMS thành tag thoại. |
| 00008 · 06:50–07:50 | — | Tin nhắn Joey ghi Cal giới thiệu Jason và địa điểm Coastal Auto Care. Có hai key chữ trùng, không chọn một chỉ vì cùng câu. Cuối clip tới cửa hàng. |
| 00009 · 00:09–00:30 | 0x5D699C6B;0x4B85F89C;0x79EC5570;0x680DB1B3 | Andrew nói với Jason tại quầy. Câu hỏi tiền mặt có hai biến thể; câu liền sau và câu giảm giá khớp chuỗi 578_c0006. Tên ở mục tương tác không thay cho tag phụ đề. |
| 00009 · 00:30–07:42 | — | Tách menu và phần chơi ngoài phố khỏi thoại ở quầy. Chưa xác định các tiếng nền. |
| 00010 · 00:45–00:52 | 0x5AA40672 | Joey nói với Jason về tình trạng chiếc Ganado tại Coastal Auto Care. Câu nhìn bề ngoài khớp duy nhất; lời hỏi động cơ và câu trả lời có nhiều biến thể. |
| 00010 · 05:50–06:02 | 0xA73BDB0B | Jason đòi thanh toán khi nói với nhân viên. Lời đáp xác nhận đó là tiền thuê, nên bỏ sắc thái 'hết giờ chơi' theo nghĩa đen. Không gộp lời Jason với tag Clerk. |
| 00010 · 07:30–07:48 | — | Cuối clip hiện danh bạ ở cửa hàng; không dùng danh bạ để suy ra người nói. Kiểm điểm nối 00011. |

## Gameplay v3 · 00011–00013

Rà mẫu cửa sổ audio và khung hình. Tag chỉ lấy từ phụ đề đã kiểm tại mốc; thời gian dưới đây tính riêng theo từng clip.

| Clip · mốc | Key | Ngữ cảnh xác minh |
|---|---|---|
| 00011 · 00:00–00:20 | — | Jason đang trong cửa hàng thì nghe Brian qua điện thoại. Hai dòng nguồn nhắc cùng địa điểm chứa đồ; chưa gắn tag khi chưa khớp toàn câu. |
| 00011 · 03:30 | 0x43062B31 | Brian nhờ Jason một việc; tên Brian trên cả phụ đề lẫn giao diện cuộc gọi. |
| 00011 · 05:15–06:24 | 0x47AB5DA8 | Jason gặp Cal bên bờ rồi cả hai nói chuyện trên xe. Cuối clip Jason giải thích làm việc cho Brian; Cal đáp ở đầu clip 00012. |
| 00012 · 00:01–00:38 | 0x4B62C47B;0x48C83F46;0x942C560D;0x7B4AA44A | Cal trêu Jason và hỏi dồn về Merryweather và IAA. Đây là suy đoán của Cal; Jason phủ nhận, không coi là hồ sơ nghề nghiệp đã xác nhận. |
| 00012 · 00:50–01:08 | 0x0F594B55;0x6665F971 | Jason tự nói công việc bảo vệ từng có lương cao hơn và giải thích vì sao nghỉ. Cal đáp lại, rồi hiểu lệch ý về sự nổi tiếng. |
| 00013 · 00:33–00:36 | 0x0AA049C5;0x1C61ED48 | Cal hỏi nửa đùa Jason có muốn mình nán lại không; Jason bảo không nên. Sửa câu đáp dựa trên đúng lượt trước, không áp cho biến thể khác. |
| 00013 · 00:36–04:40 | — | Đoạn chơi và chỉ dẫn HUD tách khỏi lời hai người trong xe; giọng nền và các cue ngắn chưa gán. |
| 00013 · 04:43–06:06 | — | Cuộc gọi khác Brian–Jason; tên người gọi có xác minh trên hình, chưa gán các dòng trùng. Cuối clip tiếp tục hành trình; nối clip 00014. |

## Gameplay v3 · 00014–00016

Rà mẫu theo cửa sổ audio và khung hình. Tag chỉ ghi khi đọc trực tiếp, đối chiếu SQLite và patch nguồn. Các mốc tính theo từng clip.

| Clip · mốc | Key | Ngữ cảnh xác minh |
|---|---|---|
| 00014 · 00:00–01:42 | — | Nối đoạn lái xe lúc chạng vạng; chủ yếu hình và HUD. ASR không cho ứng viên thoại; không coi kết quả đó là bằng chứng không có lời nền. |
| 00015 · 00:00–02:55 | — | Nối xe tới gara rồi chuyển qua giao diện. Dòng chỉ dẫn trên màn hình khác phụ đề người nói. |
| 00015 · 03:15–03:18 | 0x2547A7B9 | Jason gọi Paradise Taxi; phụ đề hiện Taxi Driver. Câu báo xe tới có key dành riêng cho Jason. Câu mở đầu có nhiều key cùng nhân vật, để trống. |
| 00015 · 06:25 | 0x28C4B552 | Mandy gọi trực tiếp Bert trong phụ đề dù khung hình theo Jason. Chưa xác minh nguồn phát lời; không coi là Mandy nói với Jason. |
| 00015 · 06:42–07:37 | 0xF07D73C0;0x2D2DCB60;0x910DEE8C;0x1318FFA9;0x98A4E50D;0xA94C2953 | Shirley, hàng xóm của Jason, nhờ một việc liên quan tới ly Mai Tai. Jason đáp ở mốc 07:11, sửa cách gọi Shirley, không để Jason gọi cô ấy là cháu. |
| 00016 · 00:03–00:31 | 0xBC5CD583 | Nhiệm vụ trên bản đồ tách khỏi Shirley trực tiếp nhắc việc nhờ Jason. Giữ cách Shirley gọi Jason là cháu ở cảnh này. |
| 00016 · 00:32–04:10 | — | Đổi sang cảnh ở nhà, rồi cuộc gọi Joey–Jason. Joey hỏi có cần cử người qua; nhiều key trùng nên để mở. |
| 00016 · 05:50–07:44 | 0xAB462EF7 | Mandy/Bert nói chuyện trước nhà, sau đó Mandy trực tiếp nói với Jason trong nhà. Lời Mandy khoe quản lý rất nhiều người là lời nhân vật, không phải dữ kiện. Câu của Bert về bồn rửa còn trùng nhiều key. Nối clip 00017 từ bên trong nhà. |

## Gameplay v3 · 17–21

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00017 · 00:05–01:48 | 0xA5C5D7C8 | Nối nhà Mandy: Mandy hỏi Jason về bồn rửa; không gán lời cô cho góc máy theo Jason. |
| 00017 · 04:20–05:05 | 0x72DD9729 | Cuộc gọi Brian và hội thoại ở quầy là hai cảnh. Nhân viên giữ Salty Squid cho Shirley và nhắc khoản mua chịu. |
| 00018 · 01:04–01:30 | 0x5FE8B22C;0x16E32022 | Brian nói với Jason ở khu hồ bơi; Cal được nhắc, không phải người nói. |
| 00018 · 03:10–06:24 | — | Cal nhập cùng xe, đoạn cuối Brian gặp Arnold; cảnh và lời đối đáp tiếp sang 00019. Không gộp với cảnh bên hồ sau đó. |
| 00019 · 00:00–01:18 | 0x513145EC | Nối cảnh trước và chuyển sang hành trình trên cầu; Jason hỏi những người cùng xe. Nhiều lời nền chưa gắn key. |
| 00020 · 00:00–03:40 | — | Phần chơi bên bờ nước; sau đó chuyển cảnh khác. Không coi âm thanh nền là cuộc đối thoại liên tục với clip trước. |
| 00020 · 04:16–06:06 | 0x26CB3637;0x6953BCA7 | Brian nói ở dòng sáng, lượt đáp mờ giữ riêng. Sau đó Kenton mời Jason ghé tiệm. |
| 00021 · 00:00–01:06 | — | Jason về nhà và thử giao diện tập thể lực. Không tìm thấy ứng viên thoại trong cửa sổ ASR; HUD không phải thoại. |

## Gameplay v3 · 22–26

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00022 · 00:06–06:24 | — | Jason tập thể lực, đọc lại SMS Donnie rồi ở nhà trước khi ra đường. Các nút trên HUD và tên người trong SMS không tính tag thoại. |
| 00023 · 00:00–01:18 | — | Jason rời xe đi vào khu cây cối; ASR không cho ứng viên thoại. Không suy lời từ hành động. |
| 00024 · 00:06–05:58 | — | Chuyển cảnh rồi tới khu ven nước; đoạn chơi xen tiếng ngoài khung và HUD. Không xác định người nói/biến thể từ âm thanh rời. |
| 00025 · 00:00–01:49 | — | Nối khu ven nước rồi đổi sang di chuyển trên nước. Ứng viên giọng nền không đủ căn cứ gắn hàng. |
| 00026 · 00:00–03:45 | — | Jason tiếp tục về bờ, có giao diện sửa xe và cuộc gọi ngắn; các thông báo trạng thái không phải lời. |
| 00026 · 04:35–05:20 | 0x01534190;0xC392C3D0 | Kenton nói với Jason về Bancroft, rồi Jeremy đùa ở dòng sáng. Dòng mờ giữ riêng; chưa xác định người nói. Sau đó theo nhóm ra biển tới clip 00027. |

## Gameplay v3 · 27–31

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00027 · 00:12–00:20 | 0x72B30BCE;0xE13F68E5 | Jeremy hỏi về vùng nước, Kyle đáp. Câu liền trước phân biệt biến thể với nhánh nhắc tới bể cá. |
| 00028 · 01:45–02:35 | 0x9769A46F;0x2A1D95D7 | Trong chuyến lặn nhóm tiệc độc thân, Dobbs đùa mình dẫn đoàn rồi hỏi lấy đồ lưu niệm. |
| 00028 · 04:15–05:55 | 0xA978E9AA;0xE46CF780 | Jeremy gọi Kyle; sau đó Kyle đùa chuyện lên mạng. Không trộn lời lồng tiếng liên lạc với người trong khung. |
| 00029 · 02:05 | 0xE4BDBF22 | Sau khi lên thuyền, Dobbs nói chưa đi hết chuyến tham quan. |
| 00029 · 03:00–07:48 | — | Chuyển từ ở ngoài sang về nhà Jason. Cal và Jason nói về sắp xếp đồ đạc; không nối chung với lời ở thuyền. |
| 00030 · 01:10–07:30 | 0x3DEF0AAA;0x7AEDDFAB | Cal gợi ý hoa; hai người chơi/xem nội dung Tenebrae Lux. Phần đen trắng là nội dung trong game, không phải đoạn đời của Jason. |
| 00031 · 02:05–03:00 | 0x2A141699;0xF3BB30A7 | Zoe là tag của giọng trong minigame lồng, không phải Zoey ở trại giam. Đối chiếu đúng pack minigame000. |
| 00031 · 06:40–07:48 | 0x4336420D | Trở lại phòng khách; Jason nói với Cal, không phải thoại của minigame. Nối sang 00032. |

## Gameplay v3 · 32–36

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00032 · 00:10–05:40 | — | Nối phòng khách, sang sinh hoạt trong nhà, sửa và sơn. Các menu và lời hệ thống không nhập vào hội thoại Cal–Jason. |
| 00032 · 01:08–01:24 | 0xD8DE315E;0x0D8D9ABC | Lucia báo với Jason về ngày ra dự kiến và giới thiệu bạn Andy. Dùng em–anh trong cuộc gọi, không xem việc ra là đã xảy ra. |
| 00032 · 07:30–07:40 | 0x18B62B84;0x5F6238DB | Andy chuẩn bị quần áo cho Lucia. Tên Andy xác minh từ lời gọi; HUD Unknown không phải tag. Không gọi Andy là người bán quần áo. |
| 00033 · 00:10–06:42 | — | Minimart, đi đường, SMS và về nhà. Ghép tên người bằng hội thoại riêng, không coi đầu mối SMS là tag đang nói. |
| 00034 · 00:05–01:00 | — | SMS Kenton và Jason tới quầy hoa; tên trên thông báo điện thoại không tự xác định người nói ở quầy. |
| 00035 · 00:10–03:50 | — | Nói với người bán hoa, tiếp qua cửa hàng và salon. Một số lời ngắn của nhân viên chưa chọn key, tách khỏi UI. |
| 00035 · 05:37–06:40 | 0xA35A7807 | Andy gặp Jason trực tiếp và nói về công việc khác. Lời giới thiệu sản phẩm là lời Andy, không xác nhận công dụng. |
| 00036 · 00:10 | 0xFEE2E9BB | Shirley gọi Arugula trong khi điện thoại đang hiện SMS Andy; hai nguồn tách riêng. |
| 00036 · 07:30 | 0x43FEBC21 | Jason hỏi về việc Lucia dự kiến được thả; dùng key câu hỏi, không lấy biến thể khẳng định. Tiếp 00037. |

## Gameplay v3 · 37–41

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00037 · 00:10–02:05 | 0x3E2A75C3 | Cal nói với Jason; sau đó hình chuyển sang cuộc gọi từ trại giam. Không suy thứ tự thời gian chỉ từ quần áo. |
| 00037 · 02:09–06:22 | 0x7994EF26;0x32726247;0x704BA96C | Jason gặp lại Lucia, rồi hai người nói trên xe và tới quán. Những gì Lucia kể lại từ Kat không phải dữ kiện đã kiểm chứng. |
| 00038 · 02:04–02:45 | 0xEE6F36EE;0xBF775157 | Jason và Lucia nhắc chuyện cũ rồi nhắc Kat. Giữ xưng anh–em trong các lượt nói này, không áp sang cảnh khác. |
| 00038 · 04:52–05:40 | 0xC35FCE18;0x71F527DF | Brian tự giới thiệu với Lucia; Lori hỏi về nghề của mẹ cô. Hai người nói khác nhau. |
| 00039 · 01:55–02:50 | 0x09408871;0x8FD10104 | Mattia và Kat ở quán. Giữ amore trong lời Kat; nhạc nền không phải lượt thoại Mattia. |
| 00040 · 00:08–01:55 | 0xF7AE003E;0xE251BC64 | Andy và Mattia nói với Jason ở hai đoạn riêng. Không gộp các lời nền và đoạn chơi bi-a vào cùng cuộc trò chuyện. |
| 00041 · 00:08–04:40 | 0xD5E9B90E;0x29683557;0x3ECCE014 | Từ quán chuyển về nhà. Mattia nói ở lối ra; Lucia đáp Jason ở cầu thang rồi trong nhà. |
| 00041 · 04:40–07:42 | — | Jason chuẩn bị rời nhà. Giao diện không phải lời thoại; nối 00042. |

## Gameplay v3 · 42–45

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00042 · 00:10–05:25 | — | Jason đi đường, xem bản đồ và có các cuộc gọi/nhắc điện thoại. Tên trong HUD không tự khớp từng dòng thoại. |
| 00042 · 05:25–06:48 | — | Jason tới bến, rồi di chuyển trên nước. Gợi ý trên HUD không phải lời NPC. |
| 00043 · 00:00–01:00 | — | Cảnh ven nước; tag nhóm Kingfishers không xác định cá nhân. Các câu ngắn và tiếng nền chưa gắn biến thể. |
| 00044 · 00:06–00:10 | 0xA02BDA50 | Donnie gọi Jason. Cụm sở hữu tiếng Anh nhắc một người từng ngồi tù, không phải cả nhóm. |
| 00044 · 00:48–04:49 | — | Di chuyển trên nước, trở về khu nhà và có cuộc gọi khác. Màn hình subscribe cuối clip là của người đăng, không phải nội dung game. |
| 00045 · 01:35–04:05 | 0x0721FA1E | Jason vào ngân hàng Fleeca, nói với nhân viên về ứng dụng; giao diện và lời nhân vật là hai nguồn riêng. |
| 00045 · 04:55–06:20 | 0xCAEF7F22 | Jason nói với Lucia ở nhà về dự tính đi Liberty State. Đây là dự tính trong cảnh, không xác nhận hai người đã đi. Nối 00046. |

## Gameplay v3 · 46–50

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00046 · 00:10–02:17 | — | Nối cảnh ở nhà rồi Jason gặp Brian. Tách TV trong phòng và lời người đang đứng trong phòng. |
| 00046 · 03:45 | 0x0C346BDC | Cal mời Jason một chai bia, gọi Jay. Không coi one là vật chưa xác định trong câu này. |
| 00047 · 00:10–06:20 | 0x755AAAE3 | Jason và Lucia nói trong chuyến bay, có cuộc gặp trên nước; tên SMS Jason trên HUD không đổi tag Lucia. |
| 00048 · 00:10–02:59 | 0xCF7FBC49;0x997D51C0 | Lucia nói riêng với Jason. Điều kể về người có thế lực là lời Lucia, không khẳng định độc lập. |
| 00048 · 05:05 | 0x69B17CF0 | Cán bộ giám sát hỏi Jason về Lucia. Lấy đúng Tagname_EN là Parole Officer, không đoán tên. |
| 00049 · 00:11–02:18 | 0x6F25A4EE;0x7349DA89 | Tách lời Lucia với cán bộ khỏi tranh luận riêng với Jason trong bếp; xưng hô đổi theo người nghe. |
| 00050 · 00:10–05:06 | — | Jason đi qua nhiều cảnh; SMS, cảnh báo HUD và lời ngoài khung riêng, không gán cá nhân từ nhãn Kingfishers. |
| 00050 · 05:48 | 0x7F504D6E | Brian nói lúc Jason tới gặp, không gộp lời của khách trước đó. Nối 00051. |

## Gameplay v3 · 51–55

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00051 · 00:11–05:48 | 0x7B9B9AD9;0xEE61B0DE | Brian gọi Jason bằng biệt danh; sau đó Donnie nói giễu Jason. Pilot Pete nghe qua liên lạc, chưa gắn trọn dòng. |
| 00052 · 00:10–00:53 | 0x5DD761B8 | Phụ đề hiện vai trò đầu mối Devil's Dozen. Các nhãn nhóm và lời chồng ở đoạn sau không đủ để xác định từng người. |
| 00053 · 00:10–05:47 | — | Nối phần chơi cùng Donnie rồi đổi sang cảnh ở nhà Jason. Không kéo mạch thoại qua biên cảnh chỉ vì cùng clip. |
| 00054 · 02:17 | 0xD976E033 | Lucia nói với Jason từ phòng khác; HUD là lớp riêng. Các cuộc gọi ngoài hiên chưa xác định người ở đầu kia. |
| 00055 · 00:09–00:47 | 0x0D729227;0x0A9748DA | Lucia nói với Jason trong xe. Tiếp theo có quán và cảnh ngoài bến; không coi các cảnh sau là cùng một lượt thoại. |
| 00055 · 03:15–05:08 | — | Jason, Lucia và Mattia xuất hiện ở các cảnh riêng; lời ngoài khung và biến thể chưa gắn. Nối 00056. |

## Gameplay v3 · 56–60

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00056 · 00:29–00:34 | 0xD16ECBD9 | Mattia nói với Lucia trên thuyền; 'two steps' là hai bước, không phải hai người. |
| 00057 · 00:09–03:35 | 0xDB64DC7D;0xEB31C888 | Mattia nói với nhóm. Lời hô lặp lại ở dòng mờ giữ riêng, không gán cùng người. |
| 00058 · 00:53 | 0x933F209A | Trong phần chơi trên nước, Lucia nói đã quen cách điều khiển; cue khớp ngữ cảnh chuyến đi cùng nhóm. |
| 00059 · 00:10–02:18 | — | Từ trên nước qua cảnh ở trong nhà. Mấy lời chồng/nhắc ngắn chưa đủ để gắn biến thể. |
| 00059 · 03:00–06:22 | — | Đổi cảnh sang di chuyển ban đêm; không coi HUD là lời nói. |
| 00060 · 01:35–02:17 | 0xA81C8A77;0xD6B89792 | Mattia nói ở lối vào; Jason về sau nói riêng với Lucia trong cảnh bên nước. Không gộp hai đoạn. |
| 00060 · 02:59–06:20 | 0x06FE7C8C | Jason hỏi Lucia về điều cô lo; sau đó chuyển sang lời qua điện thoại và một cuộc gặp khác. Nối 00061. |

## Gameplay v3 · 61–65

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00061 · 00:53–02:17 | 0xB3326A80;0x2FCE9992 | Lori nói với Jason rồi chuyển sang hỏi Brian; hai người nghe khác nhau. Daddy bear là biệt danh thân mật trong cảnh. |
| 00061 · 03:42–03:45 | 0xB37204AA | Jason nói với Brian rằng cần việc lớn hơn; hai cue cùng một người nói. |
| 00062 · 00:10–03:42 | 0xAB963213 | Từ lúc Jason tới khu trại đến lời Brian. Có Doug và các giọng nền, không gộp toàn bộ vào nhãn Brian. |
| 00063 · 03:49–04:26 | 0xD30C4C9F | Jason, Lori và Brian ở cùng đoạn cuối cảnh. Ghi lời Brian nói về Donnie như lời nhân vật. |
| 00064 · 00:13 | 0xE8A18F35 | Lucia hỏi Jason khi hai người đứng bên cửa sổ. Không nhân rộng cách gọi cho cảnh ngoài. |
| 00065 · 01:34 | 0x49B4327F | Lucia nói phải đi làm khi đang ở hiên với Jason, tách khỏi cuộc gọi sau. |
| 00065 · 03:40–06:17 | 0xC93A99AC | Aviator là nhãn hiện hình. Không suy tên thật, tiếng nền và chỉ dẫn gameplay không phải lời của một người. Tiếp 00066. |

## Gameplay v3 · 66–70

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00066 · 02:59 | 0xD8DAC5AF | Jason gọi Lucia và nói Cal đang suy sụp vì chuyện Donnie. Sau đó về nhà và nói với Lucia. Không gán lời ngoài khung. |
| 00067 · 00:09 | 0xD7D32A21 | Lucia hỏi Jason đã nói gì với người được nhắc. Giữ anh–em cho cảnh này. |
| 00067 · 04:50–04:53 | 0xC72B037F | Trên thuyền, Cal hỏi Lucia về liên lạc. Không trộn với cuộc gọi khác. |
| 00068 · 00:42 | 0x1C38535B | Jason trấn an Cal; Lucia có mặt nhưng không phải người được gọi tên. |
| 00069 · 01:20 | 0xD2DC1B31 | Cal nói lời tưởng niệm Donnie. Những chỉ dẫn câu cá trên HUD không phải thoại. |
| 00070 · 00:16–00:22 | 0xCFB0ED7B | Cal kể về chị và chồng chị, rồi đề nghị cả hai tắt thứ đang phát. Sau đó là phần chơi quanh bếp nướng; nối 00071. |

## Gameplay v3 · 71–75

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00071 · 00:09–01:25 | — | Nối cảnh Cal, Lucia và Jason bên bếp nướng. Lời Cal về đói có hai biến thể, chưa chọn chỉ vì chữ giống. |
| 00071 · 02:03–05:11 | — | Sau đó Jason và Lucia rời đi; cuộc gọi kế ở nhà là một cảnh riêng. |
| 00072 · 01:58 | 0xDF3DB6CF | Mattia nói giả định trong cảnh ở nhà. Về sau chuyển sang địa điểm khác và đối thoại với nhiều người; câu Galecki nhiều biến thể chưa định key. |
| 00073 · 00:13–01:05 | 0x33F6B20E;0xE6349E5B | Galecki rồi Castro nói ở hai lượt riêng. Giọng Castro nhắc người thứ ba; không gán he theo người trong khung. |
| 00073 · 01:57–07:48 | — | Đổi từ đối thoại sang phần chơi, rồi ra bến. Người điều khiển và giọng nói không đồng nhất. |
| 00074 · 05:25–06:17 | 0x9D139A19;0x778BD5E0 | Tag Cop và Local ngoài khung ở các mốc khác nhau; thông báo Andy riêng với hai câu phụ đề. |
| 00075 · 02:48 | 0xEA38CE49 | Jason phản ứng ngoài khung, rồi chuyển sang phần chơi trong công trình. Không lấy người trên hình làm người nói. Nối 00076. |

## Gameplay v3 · 76–80

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00076 · 00:13–06:19 | — | Nối cảnh trong công trình, rồi chuyển sang Jason nghỉ trong phòng. Lời cảnh sát ngoài khung không gán thành lời Jason. |
| 00076 · 07:11 | 0x52693370 | Linda ở quầy nhắc trả trước tiền phòng; không phải lời của người trong góc máy. |
| 00077 · 01:05 | 0x87A14496 | Lucia cầm vật không có nhãn trong phòng và đáp Jason. |
| 00077 · 03:41 | — | Linda nói ở quầy. SQLite ghi Chester là người nghe cho cả hai dòng trùng; chưa chọn key và không xưng hô theo Lucia chỉ vì thấy cô trong khung. |
| 00078 · 04:33–04:37 | 0x6C92EBD6 | Vicki đáp Lucia ở trong nhà, cùng tag ở hai cue. Dòng chào tiếng Pháp của Frankie có nhiều biến thể. |
| 00079 · 01:57 | 0xC03F6E81 | Lucia hỏi Vicki về nơi kiếm quần áo. Nguồn không nói phải mua. Sau đó là cảnh đến bến khác. |
| 00080 · 02:48 | 0x9FA031F7 | Dunk nói về cuộc hẹn. Cảnh cửa hàng và giao diện sau đó tách khỏi hội thoại. Nối 00081. |

## Gameplay v3 · 81–85

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00081 · 05:23 | 0xADBF44C4 | Chester nói với Shanese theo SQLite; nhân vật người chơi là Lucia. Cụm howling to the moon chỉ tiếng tru hướng lên trăng. |
| 00082 · 01:58–06:20 | 0x9597046E;0x613AD870 | Moses nói với Lucia ở xưởng, Lucia đáp trong lần trao đổi sau. Không lấy mục tiêu HUD làm phụ đề. |
| 00083 · 00:13–06:17 | 0x7B4B12B5 | Cuộc gọi Lucia có biến thể trùng, để mở. Trong phòng cô nói với Jason về người quen bác sĩ. |
| 00084 · 00:13–01:04 | 0x0CA637A1 | Lucia nhờ chuyển lời qua điện thoại; chưa gán người ở đầu dây từ một câu. Cuộc gọi Dunk là cuộc riêng. |
| 00084 · 06:13–07:20 | — | Lucia đến xưởng, các tên xe và menu sửa xe không phải tag thoại. |
| 00085 · 00:57–05:33 | 0x71A199E7;0x7D61B8BA | Dunk giật mình khi Lucia tới. Cảnh với Dr. Bill có dòng sáng và lượt đáp mờ chưa gán; giữ riêng. Nối 00086. |

## Gameplay v3 · 86–90

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00086 · 00:15 | 0xC70CDEE2 | Dunk nói với bác sĩ Bill trong xe; tag nhóm ở đoạn sau không đủ để đặt tên cá nhân. |
| 00087 · 00:10–07:48 | — | Tiếp cuộc gặp và đổi sang phần chơi tối. Câu Dunk nói với Bill có hai key cùng chữ, giữ chờ. |
| 00088 · 00:13 | 0xDE4EB8E5 | Lucia gọi Dunk bằng biệt danh trêu. Con số trong lời là lời nhân vật, không phải mốc xử lý. |
| 00088 · 04:33–07:09 | — | Jason trong phòng, rồi cảnh ban ngày riêng. Không kéo tag từ cảnh trước. |
| 00089 · 00:13–03:41 | 0xDCC80151;0x5B1185C8 | Nhân vật ban đầu hiện Stranger, sau mới hiện Kyle. Giữ đúng tag từng thời điểm; nhánh cảm ơn trong clip này nói với Lucia. |
| 00089 · 07:09 | 0xC2E39FF3 | Jason nói với Lucia sau chuyển cảnh về phòng. |
| 00090 · 00:11–06:30 | 0x63401E94 | Lucia nhắc lâu chưa đi ăn ngoài cùng Jason. Phần chơi sau đó tách khỏi lời riêng này. Nối 00091. |

## Gameplay v3 · 91–92

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00091 · 00:45 | 0x410C47E2 | Lucia trêu Jason trong xe. HUD và tiếng ngoài xe không phải lời cô. |
| 00092 · 01:05–01:57 | 0x2925F0C8 | Tách câu hỏi về niềm tin giữa Jason và Lucia khỏi cuộc gọi sau có tag Vicki. Câu ngắn trùng chưa gắn nếu chưa khớp key. |
| 00092 · 05:25–07:48 | 0x881C2536 | Jason đáp Lucia trong cảnh trong nhà, sau đó đổi cảnh ra xe. Tiếp 00093. |

## Gameplay v3 · 93–97

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00093 · 00:12 | 0x57512855 | Dre'Quan nói với Jason qua điện thoại; quan hệ đối tác là với người làm ở câu lạc bộ, không phải Jason. |
| 00093 · 00:58–07:00 | — | Câu Lucia nói về tiền có ba key với lời lân cận gần như trùng; giữ chờ. Cảnh sang phần chơi trong công trình. |
| 00094 · 00:00–00:48 | — | Nối cùng không gian. Phần lớn là tiếng nền và chỉ dẫn trên màn hình; chưa gán biến thể cho lượt ngắn. |
| 00095 · 03:01 | 0xDC820D44 | Linda gọi Lucia, tự giới thiệu bên Starlet và nhắc tình trạng Jason. Không phải lời Jason. |
| 00096 · 00:00–01:24 | — | Tiếp sang tiệm cầm đồ; người điều khiển, tiếng ngoài khung và HUD tách riêng. |
| 00097 · 03:47–05:57 | 0xFB4A49CB;0x0B9CC6D7 | Wyman gọi, sau đó Lucia nói về trang phục, rồi Wyman xuất hiện ở cuộc gặp. Lượt đáp mờ sau Lucia không tự gán. Nối 00098. |

## Gameplay v3 · 98–102

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00098 · 00:11 | — | Billy giới thiệu Jason và Lucia. Lời đáp mờ giữ riêng; hai dòng SQLite trùng nên chưa chọn. |
| 00099 · 00:12–05:34 | 0x5F2ADD5A;0x1268EC15 | Lucia nói ở trường đua rồi hỏi Billy trong cảnh khác sau cuộc đua. HUD không phải lời nhân vật. |
| 00100 · 00:44–00:47 | 0x21D36D25 | Billy nói với EJ trong chuyến đi, lượt EJ đáp riêng. |
| 00101 · 06:14–06:21 | 0x07EF75B3 | Vicki gọi nhóm Lucia và Jason, nói về Delight's. Lời của Vicki là đề xuất, không phải kết quả chắc chắn. |
| 00102 · 00:13–06:15 | — | Các đoạn ở quán, ngoài phố và cuộc gặp không gộp thành một lượt nói. |
| 00102 · 07:07–07:09 | 0x7EBCB8E3 | Lucia nói với Jason chưa hiểu vì sao phải gặp ở đây. Không tự xác định động cơ. Nối 00103. |

## Gameplay v3 · 103–107

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00103 · 00:11–01:40 | — | Lucia kể lại tin từ Cal rồi chuyển vào cảnh trả phòng với Linda. Cả hai có biến thể trùng; không tự chọn key. |
| 00104 · 00:00–01:12 | — | Tiếp phần chơi ngoài phố. Tiếng nhân vật ngoài khung và câu HUD giữ riêng. |
| 00105 · 01:57 | 0x3D602A10 | Dre'Quan đã ngắt máy trên HUD. Lucia hỏi Jason về việc ngủ nhờ. |
| 00105 · 05:25 | 0xAA8DCF01 | Boobie tự giới thiệu ở câu lạc bộ, giữ nguyên biệt danh. |
| 00106 · 00:59–01:05 | 0x15EA1118 | Lucia đáp Jason và than mệt khi lên căn hộ. Giữ cách nói thân mật. |
| 00106 · 06:14–07:06 | — | Cảnh phòng thu có Bae-Luxe và Dre'Quan; không gộp với lời ở căn hộ. |
| 00107 · 00:22–01:32 | 0x7BD2FFE0;0x4CB62F73 | Boobie nói về Jack of Hearts và đáp Jason. Màn hình người đăng ở cuối không phải nội dung trò chơi. Nối 00108. |

## Gameplay v3 · 108–112

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00108 · 03:27–05:04 | 0x19B475C2;0x7D1C8738 | Tyrone nói với Dre'Quan, sau đó Dre'Quan gọi Dook. Không mặc định Jason là người nghe chỉ vì camera theo anh. |
| 00109 · 00:10–06:06 | — | Jason đi cùng Dre'Quan, rồi phần chơi ngoài phố. Câu HUD và lời ngoài khung tách riêng. |
| 00110 · 00:41–00:42 | 0x5F612224 | Dre'Quan nói đã có phần của Boobie và một phần thêm cho Jason; tên trong HUD cuộc gọi không thay tag. |
| 00111 · 01:50 | 0xAC442223 | Cal nói Brian biết người được nhắc, còn mình chưa gặp. Không tự chốt danh tính từ riêng câu. |
| 00111 · 05:53–07:17 | — | Lucia nói dự tính trên xe; không coi điều kiện bán được đồ là đã thành. |
| 00112 · 03:24 | 0xB346DF0A | Halifax nhận xét Capri ở dòng sáng. Lượt đáp mờ không tự gán Halifax. Cuối clip có cảnh cầu thang; nối 00113. |

## Gameplay v3 · 113–117

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00113 · 06:37–06:42 | 0x72036B6F | Jason đùa với Lucia về thái độ khi có tiền. Đổi nghĩa đen 'nhìn từ trên xuống' thành lời trêu. |
| 00114 · 03:27 | 0x90F97D4D | Cal nói qua điện thoại, không phải lời Jason trên màn hình. |
| 00114 · 06:41 | 0xA9B80531 | Mia nhắc ảnh dì Lorena gửi. Giữ mẹ–con cho lượt Mia nói với Lucia. |
| 00115 · 06:41 | 0xB3AA9E75 | Lucia phản ứng trong nhà; nội dung phát nền và HUD không phải lời cô. |
| 00116 · 00:12–00:18 | 0x80A5AF33 | Mia trông đợi vụ bán nhà để lo văn phòng. Đó là điều cô nói, không xác nhận giao dịch. |
| 00117 · 02:38–04:16 | 0x89D43E1C;0x609E42E8 | Lucia hỏi mẹ về tiền thuê văn phòng rồi có cuộc gọi riêng với dì Lorena. Giữ hai mối quan hệ khác nhau. Nối 00118. |

## Gameplay v3 · 118–122

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00118 · 03:07 | 0x58CFB997 | Jason hỏi Boobie phải ở lại bao lâu; câu sau là mệt vì tiệc tùng. |
| 00119 · 00:38 | — | Tiếp cảnh Boobie và Jason ở gần kênh; lưu đoạn giới thiệu Yasmani riêng với thoại khu phố. |
| 00120 · 04:51 | 0x245BF38D | Jason gặp Yasmani trước; đoạn sau Tyrone nói ở một địa điểm khác. |
| 00121 · 06:26 | 0x63BF3D22 | HUD xác nhận Brian là người nghe qua điện thoại; Cal chỉ được nhắc đến. |
| 00122 · 06:42 | 0x3C18113D | Lucia bàn thực đơn với Jason; tách thoại nhân viên Effluvia khỏi câu của Lucia. |

## Gameplay v3 · 123–127

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00123 · 00:12 | 0xF3044DD5 | Jason đáp Lucia riêng; sau đó mở thực đơn tại bàn, Brian hỏi hai người còn lại. |
| 00124 · 05:00 | 0x37F73171 | Chuyển từ bữa ăn sang đường và khu hàng; phụ đề Lucia nói cái đang kiểm tra gần trống. |
| 00125 · 02:38 | 0xFACDFADD | Lucia nhận xét chiếc xe lái êm ngay trong cảnh lái, không phải mô tả tốc độ. |
| 00126 · 06:41 | — | Cuộc gọi nhóm Yasmani và Jason; giữ dấu chuyển ngôn ngữ, chưa chốt biến thể SQLite trùng chữ. |
| 00127 · 05:53 | 0xD90897DD | Randy tự giới thiệu với Lucia; câu đáp mờ là lượt nói riêng. |

## Gameplay v3 · 128–132

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00128 · 01:10 | 0xC72EB2B8 | Yasmani gặp Lucia trực tiếp; sau đó mới đến cuộc gọi Andy, không nối thành một cuộc nói chuyện. |
| 00129 · 02:30 | 0xDDBB6A9B;0xEA73840F | Lucia hỏi Jason có còn dùng máy tập không; Jason mời dùng. |
| 00130 · 03:27 | 0x9BDE2874 | Jason mở lời cảm ơn vì đối phương đã nhận lời gặp; không khẳng định họ tới địa điểm riêng. |
| 00131 · 00:12 | 0xF1AA2781 | Raul hỏi Lucia, gọi thẳng tên. Một câu Lucia nói ở đoạn sau có nhiều biến thể trùng chữ. |
| 00132 · 05:48 | 0xC6DC4C7D;0xE0836953 | Bae-Luxe hỏi Dre'Quan và nhân viên quầy hỏi Lucia; hai phụ đề hữu danh cùng khung, tách hai lượt. |

## Gameplay v3 · 133–136

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00133 · 03:27 | 0x34C0872E | Jacki nói với Lucia; giữ nhãn hiện trên HUD. Đoạn bàn ngoài trời sau là Jason và Lucia, không phải cùng cảnh. |
| 00134 · 00:07 | 0x9782097D | Lucia đáp Jason tại bàn. Cuối clip xuất hiện outro của kênh, không tính là nội dung truyện. |
| 00135 · 01:41 | 0x72F6D514 | Video nối sang cụm cảnh mới, Raul nói với Lucia ở bàn; Karim ở cảnh kế tiếp. |
| 00136 · 04:53 | 0xB140DA18 | Jason hỏi Lucia đã tỉnh táo hơn chưa; so câu ngắn với SQLite, không gán biến thể có Lucia nói. |

## Gameplay v3 · 137–137

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00137 · 01:09 | 0x0BF9D01E | Lucia lên tiếng khi ở trên xuồng. Giữ thoại từng người tách biệt, không chọn biến thể chỉ theo cụm chữ giống. |

## Gameplay v3 · 138–142

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00138 · 02:26 | 0xF38B40E4 | Raul hỏi cả Jason và Lucia về Brian; lời về Karim ở đoạn khác. |
| 00139 · 00:11 | 0xCD4E1C79 | Andrea nhắc liên lạc Karim. HUD điều khiển là lớp riêng. |
| 00140 · 01:22 | 0xCBADD632 | Karim nói ngập ngừng và lặp tiếng cảm ơn; đừng xóa sắc thái. |
| 00141 · 01:10 | — | Lucia hỏi Jason có phải địa điểm Raul đã nhắc đến; hai key câu trùng chưa khóa được. |
| 00142 · 03:50 | 0xA575699B;0xA848DFEB | Nghe thoại qua cửa thì nhãn Stranger; cảnh nói chuyện sau có tag Valentina. Không áp tên cho mọi đoạn hoặc gom lời Jason. |

## Gameplay v3 · 143–147

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00143 · 02:27 | 0x5C7B6ED8;0xA0B1E79D | Hai cue ở các đoạn riêng: Lucia hỏi về ổ cứng; Jason hỏi vị trí mã A726. |
| 00144 · 03:58 | 0xA54B3024 | Nhân vật bán giày nói kiểu quảng cáo. Subtitle Local khác nhãn Clerk trên UI; lời Dre'Quan ở VIP là đoạn riêng. |
| 00145 · 00:49 | 0x06BC69C7 | Dre'Quan thỏa thuận ở cửa Jagua Club, đề nghị mình đứng ngoài để Jason vào. |
| 00146 · 00:09 | 0x252C6CC7 | Levi chế giễu người thứ ba bằng ẩn dụ vị thế thấp và anh hùng bàn phím; không gán người nghe theo HUD. |
| 00147 · 00:02 | 0xD2F02E87 | Dre'Quan nói với Jason về người quen ở Speedshop; các câu của DWNPLY là lượt khác. |

## Gameplay v3 · 148–153

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00148 · 04:42 | 0x891279AC | Jason đáp lời Lucia, next_key_hash xác nhận đúng một biến thể câu ngắn. |
| 00149 · 02:25 | 0xA8D5F0BB | Lucia nhắc vị trí ở ngay gần, có thể đi bộ; sửa câu dịch cứng. |
| 00150 · 00:10 | 0xB35196D4 | Evelyn hỏi về tượng Venus; lượt đáp mờ khác người nói, không gộp. |
| 00151 · 00:11 | 0x0E0B1472 | Lucia gọi Jason; dùng HUD nhận ra người nghe, giữ thành ngữ. |
| 00152 · 04:44 | — | Randy gọi Lucia, nói quà chào mừng; nhiều key có cùng cả ba vế, chưa chốt biến thể. |
| 00153 · 03:56 | 0xCF999F0A | Trong gara, Randy nói với Lucia về xe; hai vế chung một nhãn Randy. |

## Gameplay v3 · 154–158

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00154 · 05:22 | 0xCA707683 | Lucia nói với Jason, câu chào trong lời trích giả định. Cảnh Raul ở hành lang trước đó là đoạn khác. |
| 00155 · 01:40 | 0xDCB1B704;0x219EAF50 | Jason hỏi Lucia về Nicole, về sau chính Nicole lên tiếng tại bàn. |
| 00156 · 04:40 | 0xDC2E239E | Brian nói với hai người, thành ngữ làm ơn mắc oán. |
| 00157 · 00:56 | 0x00693994 | Pete chào Brian như bạn cũ; Brian đùa về huyết áp, Pete đáp thân tình. |
| 00158 · 05:26 | 0xEFB06D4B | Dòng Pete sáng và tiếng đáp mờ hiển thị chung. Không gán Pete cho người đáp. |

## Gameplay v3 · 159–164

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00159 · 00:06 | 0x5E4E54D3 | Felipe nói trực tiếp. Đoạn gọi Raul và outro về sau là hai lớp riêng. |
| 00160 · 01:30 | 0x6EFCCD0D | Xe xuất hiện ngay sau cuộc trao đổi xác nhận truck là bán tải. |
| 00161 · 00:49 | 0xC7A3D55A;0xC9C2C248 | Lời Gil chỉ đạo diễn xuất và lời Jason bình luận có hai tag riêng cùng lúc. |
| 00162 · 04:57 | 0xD2E50AB4 | Lucia gọi tắt Jay; câu xuống địa ngục là lời than phóng đại. |
| 00163 · 00:24 | 0xC040C8DE | Jason nói rẽ trái, chuyển câu tả vị trí thành câu hô đúng cảnh. |
| 00164 · 01:45 | — | Nicole nói ở cạnh thiết bị; qua cảnh garage rồi cảnh xe ở thành phố, các biến thể ngắn giữ chờ. |

## Gameplay v3 · 165–169

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00165 · 06:25 | 0xAEDF0F0B | DWNPLY nói về khoản trả góp; bình luận livestream không tự thành lời thoại nhân vật. |
| 00166 · 00:59 | 0x5E051F5B | Andrea đang chỉ/giới thiệu Maria chứ không tự xưng Maria; tiếng cười mờ giữ riêng. |
| 00167 · 00:12 | 0xB7EC6E59;0xF7B1917E | Phụ đề dùng Monterossa dù SQLite là Monty; về sau Andrea nói ở cảnh khác. |
| 00168 · 06:28 | 0x6F09F335 | Lucia nhắc Mia không về nhà đó; tên Mia trên cuộc gọi và lời Mia hiện riêng, giữ quan hệ mẹ–con. |
| 00169 · 04:38 | 0xDD212C0B | Mia hỏi về chuyện làm ăn của đối phương đang bị gây khó dễ; không gộp câu với lời Lucia trước đó. |

## Gameplay v3 · 170–175

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00170 · 00:36 | 0x6B9C9FB6 | Mia chuyển sang tiếng Tây Ban Nha khi nói với nhóm; Lucia có lời riêng cùng khung. |
| 00171 · 05:38 | 0x66F923A2 | Lucia hỏi riêng mẹ có thật tính bán nhà; câu khác của Mia là giọng nói với khách. |
| 00172 · 03:19 | 0x7A53678C | Tag Viper xuất hiện trong cảnh trong nhà; không gán xưng hô mẹ–con theo các câu Mia trước. |
| 00173 · 06:26 | 0xF60EB6D9 | Karim nhận xét hai người đã gắn bó lâu; tách câu khỏi hội thoại xe trước đó. |
| 00174 · 05:37 | 0x573120F6 | Jason nói đùa thi chạy với Lucia qua điện thoại, HUD xác nhận đầu dây. |
| 00175 · 05:38 | 0xFFF08CE1 | Boobie lên tiếng khi cả nhóm trong phòng; lời hỏi ngắn của Jason sau đó có nhiều biến thể. |

## Gameplay v3 · 176–177

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00176 · 05:42 | 0xB35F4150;0x9C6ED632 | Raymond ghi đúng tag hiển thị; lời Jason khi nói chuyện trước đó không phải lời Raymond. |
| 00177 · 04:04 | 0x57D728E2 | Local chuyển từ gọi một người sang cảnh cáo cả nhóm; giữ cùng nhãn gốc, làm rõ số nhiều trong câu sau. |

## Gameplay v3 · 178–182

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00178 · 03:16 | 0xD4A0C277 | Jason chỉ suy đoán, câu chào Felipe ở cảnh sau có hai biến thể. |
| 00179 · 00:50 | 0x9ED0B8DF | Lucia nói với người đối diện về việc sẽ không phải gặp lại nhóm. |
| 00180 · 00:49 | 0xB65E8BD6 | Hai phụ đề có nhãn Stranger và Lucia cùng khung, không gộp. |
| 00181 · 01:45 | — | Raul lên tiếng trong cảnh có Nicole; hai bản câu ngắn giống hệt chưa đủ phân biệt. |
| 00182 · 04:52 | 0x7316457C | Lucia nói với Jason ở bàn; Boobie chỉ được nhắc tới. Cuộc gọi Raul trước đó riêng. |

## Gameplay v3 · 183–187

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00183 · 02:31 | 0x771495FF;0x127060DD | Lucia cảm ơn Valentina đã thu xếp; cuộc nói chuyện cả hai nhân vật có mặt. |
| 00184 · 06:25 | 0x105B527C | Lucia gọi mẹ Mia về hóa đơn điện. Lời máy ở trước dùng nhãn Automated Voice. |
| 00185 · 00:12 | 0x5796FA21 | Lucia chuyển sang tự xưng mẹ khi nói với con. Không lấy cặp xưng hô từ cuộc gọi trước. |
| 00186 · 01:45 | 0xF12489E1 | Người địa phương nói với Jason bên quầy. Sau đó Jason và Lucia ở hồ bơi. |
| 00187 · 01:31 | 0x08A5EE5A | Lucia hỏi Valentina về thu xếp gặp luật sư; outro là của người đăng, không phải cốt truyện. |

## Gameplay v3 · 188–193

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00188 · 05:21 | 0xEECCC4A9;0xA563B0FC | Abe nói với hai người trong phòng. Sandy ở quầy sau đó nhắc đến Valentina. |
| 00189 · 06:14 | 0xFF6DD82D;0x0370E033 | Raul gọi chuyện của họ là nhỏ; Lucia phản bác theo góc nhìn của mình. Mami là lời mờ. |
| 00190 · 00:26 | 0x59FD8B13 | Karim nói trên thuyền, tách khỏi lượt Raul trước đó. |
| 00191 · 05:21 | 0xCE9203E7 | J-Wang giới thiệu phòng làm rám da cho Jason; biệt danh hiển thị khác tên SQLite. |
| 00192 · 05:21 | 0xFECB78FD | Nate nói trong phòng tập. Jason hiện tên trong tin nhắn, không phải người nói. |
| 00193 · 00:13 | — | Lucia nói về việc đã giữ vật quá lâu trên xe; qua cảnh mới ở sảnh, thang máy rồi cuộc gặp khác. |

## Gameplay v3 · 194–197

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00194 · 05:21 | 0x427BDA92;0x2FA5B4E6 | Rob nhận khách có hẹn, hướng hai người tới Jenna. Lucia đáp lại riêng. |
| 00195 · 00:13 | 0x084CDAF3 | Lucia chọn chiếc xe; đoạn Jason nhận xét và cuộc gọi Valentina sau đó có biến thể, không chốt key. |
| 00196 · 01:56 | 0x39B14D62 | Elonzo lên tiếng sau lời giới thiệu của Valentina; giữ từng tag riêng. |
| 00197 · 00:13 | 0xB85DFA40;0xA6FDCB90 | Valentina giới thiệu với Petra. Andrés nói với Jason ở cảnh sau; giữ chính tả dấu và lượt thoại. |

## Gameplay v3 · 198–202

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00198 · 07:04 | 0x7C1F1999 | Valentina phản bác câu không sao của Lucia, đang nói bộ đồ liền thân đã hỏng. |
| 00199 · 04:30 | 0x465E1599 | Nhân viên pha chế hỏi, câu đáp mờ là lượt khác; đoạn Dre'Quan sau đó riêng. |
| 00200 · 00:13 | 0x305EE72D;0xEA480C8A | Dre'Quan nói về lịch gặp, Bae-Luxe lên tiếng ở đoạn khác. Lời HUD không ghép với thoại. |
| 00201 · 01:04 | 0x1FEAFEDD | Bae-Luxe nói trước đó không biết vật là thật, giữ lời kể là nhận thức của nhân vật. |
| 00202 · 06:03 | 0xE9E31908 | Nate kể về mức tạ lúc mới tập; phân biệt cân nặng cơ thể với khối lượng tạ. |

## Gameplay v3 · 203–207

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00203 · 06:12 | 0x85CFCB4B | Jason gọi Lucia, nói mình đợi bên ngoài; ở cảnh này dùng anh với Lucia. |
| 00204 · 06:12 | 0xE04ADE9D | Omar đang xem hồ sơ, nói về lỗi đánh máy ở địa chỉ nhà; giọng công việc, không gọi hắn. |
| 00205 · 06:12 | 0x3397A140 | Omar nói về biên bản kỷ luật khi hướng dẫn công việc. |
| 00206 · 03:38 | 0x6F8B5735 | Nhân viên quầy nhận xét chiếc đồng hồ. Đoạn sau Dre'Quan nói với Jason riêng. |
| 00207 · 04:23 | 0x378D9A34 | KD đổi người nghe từ DQ sang Jason ngay trong một cue; nói về ngành giải trí về đêm. |

## Gameplay v3 · 208–214

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00208 · 01:12 | 0x6BECC500 | Royce gọi Brianna, lời đáp mờ chưa khóa. |
| 00209 · 07:04 | 0xB474C8E1 | Cuộc gọi Nate với Lucia nêu Muscle Sands ở Ocean Beach; không phải hai địa điểm. |
| 00210 · 01:38 | 0xD8FBEB33 | Nate phân biệt động cơ về lòng tự trọng với chuyện tiền; câu chửi là sắc thái. |
| 00211 · 01:06 | 0xE32B1FE8 | Nate nói với Lucia và dùng biệt danh Juice, phần quy kết là lời Nate. |
| 00212 · 01:56 | 0xAF9DBE91 | Nate rời bàn vì cuộc gọi KG; giữ người gọi và người đang phát biểu riêng. |
| 00213 · 02:56 | — | Damien và Francisco nói ở đoạn di chuyển, có phần chữ bị che trong nguồn; không khôi phục bằng suy đoán. |
| 00214 · 01:13 | 0x6434F564 | Nate nói qua điện thoại với Lucia. Absent father ở đây là cách ví KG mất liên lạc. |

## Gameplay v3 · 215–219

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00215 · 00:13 | 0x4DF04369 | Nate ngập ngừng khi trả lời Lucia qua điện thoại; cảnh Jason cuối clip riêng. |
| 00216 · 01:56 | 0x13EB939A;0x903F4794 | Nhãn Girl khi nhờ chụp ảnh, Kordell nói chuyện với Lucia ở đoạn khác. |
| 00217 · 01:56 | 0x1F6872BA | Andrés nói có thể dùng xe công ty; không gán sang Jason. |
| 00218 · 02:45 | 0x9AC88DC4;0x088FE951 | Bouncer báo chỗ đã được đặt. Câu phản ứng Andrés khóa đúng biến thể qua next key. |
| 00219 · 00:13 | 0x3071D3BA;0x1018D4EB | Andrés khen set nhạc rồi nói phòng nóng, fan là quạt. Sau đó Jason hỏi người khác có thấy Andrés không. |

## Gameplay v3 · 220–221

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00220 · 03:13 | 0x4B6D921D | Andrés nói với Jason, phân biệt khách đi chơi với nhân viên trong câu thoại. |
| 00221 · 00:25 | 0x91E13077 | Paulo đáp Jason. Hai vế cùng tag, Jason lên tiếng ngay sau đó. |

## Gameplay v3 · 222–227

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00222 · 06:09 | 0x03DE714E | César mắng Andrés bằng phép ví von hề và rạp xiếc; stay out of là tránh xa. |
| 00223 · 00:35 | 0xFCC3E559;0xE3CFB469;0xD8ED16CC | Cuộc gặp gia đình: Andrés nói cả nhà tìm cách, César ngăn Andrés; Gustavo lên tiếng ở phần sau. |
| 00224 · 01:56 | 0xB5E3BE58 | Dre'Quan kể với Jason về thời gian thực tập, nêu khoảng tối đa. |
| 00225 · 02:47 | — | Đoạn có lời và hình trong màn hình giải trí. Tách nội dung phát lại khỏi thoại trực tiếp, không gán người nói theo HUD. |
| 00226 · 04:30 | 0x62DC1077 | César nói quyết định tại bàn, đoạn gặp Dre'Quan trước đó là cảnh khác. |
| 00227 · 00:13 | 0xD2DB5207;0x7975A9F7 | Andrés nói hơi lắp vì không chắc; Jason đáp sau đó. Không biến Rafa thành người dự đối thoại. |

## Gameplay v3 · 228–233

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00228 · 05:34 | 0x65B6C762 | Rafa nói trực tiếp với Lucia, câu cáu không chửi gia đình. |
| 00229 · 00:44 | 0xD62A5743 | Lucia cảm ơn Rafa; nhóc là cách gọi ở cảnh này, không quy một quan hệ mới. |
| 00230 · 05:21 | 0x702E3584 | Andrés đùa rằng khoảnh khắc vừa qua hoành tráng, không coi lời kể là mô tả trung lập. |
| 00231 · 03:38 | 0xB8662657 | Lucia nói với Nate qua điện thoại. Đoạn ở nhà và lời Valentina về Megamundo là cảnh riêng. |
| 00232 · 00:53 | — | Có chữ trên bảng và HUD xen với thoại; không gán chữ giao diện vào người nói. |
| 00233 · 00:20 | 0x98C6C749 | Kordell nhắc vụ Sinfrontera khi nói với Nate; giữ đó là lời nhận xét. |

## Gameplay v3 · 234–239

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00234 · 05:34 | 0x2EB8FD3E | Nate đùa gọi chỗ quen là nhà; chưa coi là nhà ở thật. |
| 00235 · 00:44 | 0x3FBEB51D | Nate nhắc hai tên rượu dễ lẫn; giữ nguyên hai tên khác nhau. |
| 00236 · 00:21 | 0x054E3F29 | Lucia khẳng định sẽ tham gia bất kể chuyện gì. Outro phía sau không phải thoại game. |
| 00237 · 02:04 | 0x0CB18EE2 | Andrea kể vừa đủ điều mình biết. Mốc mục tiêu giao diện không phải lời của Andrea. |
| 00238 · 06:00 | 0x86CE8C80 | Arlo trấn an Kordell, không hiểu I got you là đã bắt được ai. |
| 00239 · 00:12 | 0x73A5CB71;0x3909B44A | Lucia nhấn phải làm cùng; câu sau hỏi cách trả tiền theo lệ. |

## Gameplay v3 · 240–244

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00240 · 01:08 | 0x251C28C1 | Raul gọi tên KG, không phải KG đang nói. |
| 00241 · 06:34 | 0x08200965 | Lucia nói với Jason về trách nhiệm khi có con; tách khỏi lời Raul ở cảnh trước. |
| 00242 · 02:59 | 0xA75E799D | Dre'Quan nói với Royce, không lẫn trao đổi ở phần biểu diễn. |
| 00243 · 06:32 | 0x49DC8483 | Lucia nói và nhắc Jimmy De Santa; tên trên HUD là nhãn tương tác riêng. |
| 00244 · 00:55 | 0x20A4CFCB;0x8E858B5F | Giữ tag Sexyy Red trong game như nguồn, phân biệt lúc Dre'Quan gọi cả nhóm và gọi riêng Loony. |

## Gameplay v3 · 245–249

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00245 · 00:24 | 0xEF3F3A3F | DWNPLY lên tiếng, giữ chính tả tag nguồn. |
| 00246 · 04:47 | 0xE388D66B | Stevie J đang nói với khán giả chứ không phải nói riêng với Jason. |
| 00247 · 02:03 | 0x487E2303 | Lucia nói với Nate qua điện thoại, living the dream là thành ngữ. |
| 00248 · 02:58 | 0xFE95BDE4 | Nate xin lỗi với giọng ngập ngừng; không lấy người đứng trước làm speaker. |
| 00249 · 02:03 | 0xCAB1AA44;0xCBE54477 | Quản lý kho yêu cầu đợi; tách lời Lucia giải thích đã thuộc lòng ở phần sau. |

## Gameplay v3 · 250–256

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00250 · 02:03 | 0x94D59C12;0xEF97F1B3 | Raul nói với Omar, Nate gọi Cisco ở cue riêng. Không nhầm đích gọi thành speaker. |
| 00251 · 06:42 | 0xD67E7F9A | Francisco nói với Jason, giữ nhấn tình huống đã qua. |
| 00252 · 00:14 | — | Francisco thốt tiếng lóng Tây Ban Nha, không khóa một biến thể riêng từ từ thán ngắn. |
| 00253 · 06:36 | 0xA89EC5C8 | Raul nói giết thời gian tại Vice City, là thành ngữ. |
| 00254 · 00:22 | 0x07C48652 | Jason đùa sắp hết món để gọi khi chờ ở hồ bơi; lời khách nhờ xóa ảnh ở đầu clip riêng. |
| 00255 · 05:59 | 0x876436E5 | Santino gọi Jason báo có lời nhắn ở lễ tân, chưa tiết lộ nội dung. |
| 00256 · 02:43 | 0x1B5CA010 | Jason nói với Lucia về việc đàn ông ít tâm sự; câu hỏi nhận lời nhắn trước đó là cảnh khác. |

## Gameplay v3 · 257–263

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00257 · 01:00 | — | Đoạn di chuyển trong khu tối; không khóa key theo một câu rời hoặc mục tiêu HUD. |
| 00258 · 07:04 | 0xE266F589 | Jason phản ứng khi xem điện thoại; lời lặp mờ thuộc lượt đáp riêng, chưa khóa. |
| 00259 · 00:17 | 0xA0BD4ACE | Lucia nói công sức có thể thành công cốc; là tâm trạng trong cảnh. |
| 00260 · 04:02 | — | Andrea nói với cả hai. Hai bản câu ngắn tương tự chưa đủ để chọn. |
| 00261 · 01:17 | 0xD1891AB5 | Jason nói với Lucia, giữ đây là nhận định về lựa chọn của họ. |
| 00262 · 03:06 | 0x06CE3944 | Giorgio nói có dấu chuyển tiếng Ý. |
| 00263 · 04:58 | 0xE9D14E82;0x7914E84E | Mốc Chapter V tách cảnh Giorgio khỏi cuộc trao đổi của Vinny. Không coi chữ tiêu đề là câu thoại. |

## Gameplay v3 · 264–269

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00264 · 05:02 | 0x6604E59B;0x2BCEF130 | Jason nói có thể giúp. Câu đáp mờ tách khỏi tag Jason. Giorgio nói sợ khó xử ở cue kế. |
| 00265 · 00:14 | 0x8BC14F23 | Kevin hỏi Vinny có làm thật không. Chữ mục tiêu là UI, không ghi thành thoại. |
| 00266 · 07:47 | 0xCC1F6381 | Giorgio nói về ổ cứng và một kỳ vọng trong tương lai; không coi lời hứa là kết quả. |
| 00267 · 06:51 | 0x8D501B04 | Lucia hỏi Jason người kia sẽ được đưa về không, chưa khẳng định. |
| 00268 · 01:03 | 0x4842237C | Vinny quy lo lắng của Lucia cho hoóc-môn, giọng trịch thượng. |
| 00269 · 00:02 | 0xAD50286B | Giorgio chào bằng tiếng Ý; giữ dấu chuyển ngôn ngữ. |

## Gameplay v3 · 270–274

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00270 · 00:12 | 0xD31F5CC3;0xBD843195 | Lucia nhắc lại câu nói về quan hệ và thứ mình có. Jason xác nhận ngay sau đó. |
| 00271 · 06:24 | — | Chuyển góc nhìn trong cảnh hoạt động nhóm. Không dùng chỉ dẫn trên giao diện như lời nhân vật. |
| 00272 · 01:11 | — | Liz đáp một câu rất ngắn, chưa đủ để khóa key. Đoạn sau Vinny nói riêng. |
| 00273 · 05:58 | — | Liz thốt lên ngắn; không suy lời/ý của người khác từ camera. |
| 00274 · 06:51 | 0x7B6DB6F9;0x4FD12216 | Đã chuyển sang văn phòng, Giorgio mời hai người vào; sau đó Camila nói trực tiếp với Giorgio. |

## Gameplay v3 · 275–279

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00275 · 07:48 | 0x9B3678B1 | Jason nói sau khi ký họ sẽ bám riết, không phải mô tả vị trí. |
| 00276 · 04:58 | 0x20E6F34E | Lucia chào Sandy; câu đáp mờ khác lượt, không gán tag sáng. |
| 00277 · 05:01 | 0xC8BF3210 | Giorgio nói với người chơi ở bàn bi-a, là cách nói trong cảnh. |
| 00278 · 02:04–02:10 | 0xDA940483 | Cùng hàng nhưng nhãn chuyển Stranger → Statewide Prosecutor sau khi tự giới thiệu. Ghi riêng theo mốc; không gán nhãn cả hàng. |
| 00279 · 02:08 | 0x01D318BC | Abe nói vế sáng, lời đáp về Jason là vế mờ. Bị giam không đồng nghĩa đã chịu án tù. |

## Gameplay v3 · 280–284

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00280 · 00:13 | — | Chuyển đổi Jason và Lucia, lời thốt và UI xen kẽ; không gán theo góc quay. |
| 00281 · 00:19 | — | Đoạn ngắn tiếp cảnh thời tiết xấu, chưa khóa một key thoại đủ rõ. |
| 00282 · 03:04 | 0xC0BC78CA;0x2C1834CC | Jason hỏi còn bản sao lưu không; Cal ở đoạn sau xin lượt xem trước, không phải một cuộc thoại nối liền. |
| 00283 · 01:54 | — | Chữ trong màn hình máy tính là lớp UI; không lấy làm lời nhân vật. |
| 00284 · 00:38 | 0x7E848F31 | Lucia gọi Jason giúp, giữ mức gấp và cặp xưng hô ở hiện tại. |

## Gameplay v3 · 285–288

Rà mẫu audio và khung hình, kiểm tag ở cue đã khớp; chưa QA từng câu. Thời gian riêng từng clip.

| Clip · mốc | Key | Ngữ cảnh |
|---|---|---|
| 00285 · 06:35 | 0x7DD2C285 | Jason nói với Lucia về điều kiện để nói chuyện. Giữ cách xưng hô trong cảnh. |
| 00286 · 00:33 | 0x908C230E | Lucia hỏi về tình trạng của một người khác, chưa khóa biến thể lời Jason về sân bay nhỏ ở cuối clip. |
| 00287 · 01:11 | 0xD95D27BF;0x365A6044 | Jason nhắc bãi cát nổi. Cuộc nói chuyện của Abe là đoạn khác. Danh đề và đoạn sau danh đề phân tách. |
| 00288 · 00:01 | — | Đoạn cuối là outro của kênh đăng video, không có thoại game và không cần Tagname. |


## QA đa nguồn V3 · 21/12/2026 (01:51 VN)

Các cue dưới đây đã đối chiếu phụ đề/khung hình, bản ghi production và đúng OGG riêng; không quy đổi thành rà toàn cảnh hay quy tắc xưng hô toàn game.

| Clip · mốc | Key | Căn cứ ngữ cảnh |
|---|---|---|
| 00032 · 01:04–01:42 | 0xFC3FF821; 0x47D58F6B; 0xC1FA5995; 0xE85CA65D; 0xD70E03C0 | Lucia báo sắp ra tù, nói Andy có thể cho mượn quần áo; Jason hỏi cần gì và xác nhận đón em. Dùng anh–em riêng cuộc gọi CONV_190_0014; chưa phải cảnh đã ra tù. |
| 00032 · 07:27–07:46 | 0x0BE911EA; 0x65F7C606; 0x51069C24 | Andy tự giới thiệu dù HUD hiện Unknown, mang quần áo cho Lucia tới chỗ làm và Jason hỏi chỗ lấy. Không gán Unknown thành tag thoại. |
| 00035 · 01:44 | 0x1FA66020 | Jason đặt dây chuyền có chữ Tomás cho người yêu và gọi Tomás là “our little boy”. Đây là quan hệ được Jason nói trong cảnh, không suy diễn pháp lý hoặc cách chế tác món trang sức. |
| 00035 · 05:29–06:02 | 0x83DBB992; 0xAAD006F6; 0xFD4D47AC | Jason lần đầu gặp Andy để lấy đồ Lucia; Andy nhắn anh đón Lucia tử tế, welcome wagon là thành ngữ. |
| 00036 · 00:05–00:10 | 0x3158CEA6; 0xFEE2E9BB | Tag Peggy hỏi Shirley về Arugula; Shirley gọi Arugula. OGG của câu Peggy khớp chính xác nhưng metadata INFERRED và thư mục voice gán Arugula; ghi SOURCE_CONFLICT, không đổi nguồn/tag. Các record story000:187:146 và story000:121:309 xác nhận referent là chó Arugula. |
| 00036 · 01:26–01:39 | 0x91A7B852; 0x806595CE; 0x586B45DA; 0x05B7206F | Cuộc gọi Jason–Lucia đang làm thủ tục ra tù, Jason xác nhận đến đón; anh–em đúng với thoại tiếp nối, nhánh CONV_314_0281. |
| 00038 · 05:02–05:47 | 0xCE1EE396; 0x8A61D8AC; 0xB991371A; 0x9CCD7D8F | Lori tự gọi mình là dì không chính thức của Jason, không xác nhận quan hệ huyết thống. Lucia vừa ra tù vài giờ. Lori hỏi mẹ Lucia; đại từ she ở câu về sở thích là mẹ cô, không phải người phụ nữ khác. |


## QA đa nguồn V3 · 21/12/2026 (02:21 VN)

- V3 39, 170.3–171.5s, 0x8FD10104: Kat gọi Mattia `amore` và rủ nhảy sát hơn; tag + voice Kat xác nhận, giữ từ gọi Ý trong cảnh này.
- V3 44, 222–259s, CONV_314_0508: HUD Lucia và các tag Jason/Lucia luân phiên xác nhận cuộc gọi về mở tài khoản ngân hàng. Xưng anh–em trong chính cuộc gọi; đừng gán phần mờ câu Jason cho Lucia. 0xA5F32E34 là Lucia bảo Jason nhắn khi đến để cô nghỉ tay xuống gặp, không dùng tôi–cậu.
- V3 45, 97–138s (patch 964): Jason giao dịch với nhân viên Teller và Manager tại Fleeca; chọn tôi–anh/lời lịch sự, không trộn với quan hệ gia đình. 0xAB547DEB là Jason kể thời xuất ngũ, không khái quát nghề hiện tại.
- V3 45, 297.8–321.65s: Jason nói gọi hỏi thăm dì, đề nghị để dành tiền cho con (0xB7F6B92F) và tài khoản tiết kiệm chung trong ứng dụng game (0xBE23C589). Lucia nhắc Tia Lorena (0x2C6F889C). Không có căn cứ thay `she` bằng `mẹ`; để chủ thể phụ lược như lời Việt tự nhiên, không suy rộng nhân thân hay tình trạng pháp lý. 336–338s, hai người nói về khởi đầu (0x4A135A3D, 0x7D1FC055).
- V3 46, 229–249s CONV_183_0065: Jason đang rửa thuyền, Lucia hỏi thăm và trêu; Jason hỏi em có đói chưa, Lucia đáp `I'm good` (0x73EB2B3C) = em chưa đói, không phải tôi ổn về sức khỏe. 0x2014C73E là trêu đánh bóng đến soi mặt, 0x11C2AA9A và 0xAC8AE028 là lời đáp đùa tiếp nối; Cal mời bia riêng (0xCA01D768), không nhập vào thoại Lucia. Xưng anh–em theo cảnh, không áp toàn cục.

### Bổ sung cùng lượt – V3 53, 330–378s (đối chiếu voice riêng)

- Jason và Lucia lắp bàn trà ở nhà. 0x02BF92E1 xác nhận coffee table thấy trên Snapmatic; 0x190DBF7D là Lucia đùa với Jason về cái bàn cũ của anh, đã kể với Andy, không phải nhận xét ngoại hình. 0xBEAC0AF7 Jason nói đây cũng là nhà của Lucia, không tự suy diễn quyền sở hữu pháp lý. Các câu 0x4E21A9A4/0xFFDD4060 sử dụng anh–em theo đoạn này, 0x9721E1C2 là dụng cụ lục giác, 0x83A03ABF/0x556C5E58 là trêu nhau về cách lắp và ai nhanh hơn.


## QA đa nguồn V3 · 21/12/2026 (02:51 VN)

- V3 54, 0–51s: tiếp nối cảnh lắp bàn trà V3 53. 0xF1DDF06E là lời Lucia đùa nếu lắp không xong thì đốt bàn, hai người vẫn bên nhau; không phải ý định bạo lực với nhau. 0x39794CC4/0xE34EA070 nói về linh kiện còn trong hộp và lời Jason trêu; 0xD59E050F đặt bàn vào chỗ. Xưng anh–em trong cảnh này.
- V3 54, 228–335s: Jason hỏi cuộc nói chuyện với cán bộ quản chế, Lucia nói người đó thích nghe mình nói (0x514CF320). 0x2D986DDA/0x17534150: Lucia chuẩn bị đi làm, Jason trêu về trang phục; hỏi ca sáng, xe đưa đón hay trễ và Lucia không vội (0xCAABC2F6/0xB53A9814); đề nghị chở (0x831CD2B8). 0x988756E3 Lucia đùa giấc mơ về Jason, 0xCFDC6C2A than ghét công việc. Xưng anh–em, không suy mức thân mật qua các cảnh khác.
- V3 55–56, 314s đến 44s clip kế: Mattia mừng Lucia được tự do sau thời gian bị giam (0xED854505; giữ cue tiếng Ý), rủ mọi người xuống xuồng ra du thuyền; drive trong cảnh này là đi xuồng (0x19AFEB30). Câu Jason cooped up (0x47445EC7) nói chuyện bị gò bó lâu, không phải khẳng định vừa bị nhốt ở mốc hiện tại. 0xF86D99D6: Kat sẽ có mặt, Mattia rủ quay video gửi Kat. Không nhầm Kat với Lucia.
- V3 57, 20–118s: Mattia hỏi việc làm Jason, kể mình sống ở Pegassi Tower (lời nhân vật 0x613AD9BF), ngạc nhiên về quá khứ đi lính của Jason (Lucia nói về anh ấy, 0x0268F471). 0xEA1643BC: Mattia nhắc một người từng ở tù (Lucia) và một người từng đi lính (Jason), không nhập hai quá khứ. Lời kể mẹ ở Ý 0xDBA7A6DF chơi chữ nước Mỹ ‘lạc lối’ và Mattia ‘tìm thấy mình’. Không coi lời đùa là sự thật ngoài game.

## QA đa nguồn V3 · 21/12/2026 (03:21 VN)

- V3 67, 0–55s và 132–145s: Jason nói riêng với Lucia về Cal đang đau buồn vì Donnie, muốn tránh làm Cal buồn; Lucia khuyên nói thật. Căn cứ 0x57ADA9D8, 0xDBA13185, 0x3CFADF44, 0xAFC59C51, 0x8B9FD406. Chuyện Jason kể cho Cal không tự xác nhận sự thật về Donnie. Xưng anh–em trong các lượt nói riêng giữa hai người.
- V3 67, 202–318s: Cal đón cả Jason và Lucia, đi câu cùng hai người; 0xD5A74300 đúng hai người, 0x1AD62AD4 là Cal nói Donnie quý Lucia, không phải Jason, không mặc định tình cảm yêu đương. 0x6A3C499F Lucia chia buồn; 0x85D1252B/0x76658654 là hỏi và nhận xét về người chị/em gái của Cal, chưa xác minh tuổi tương đối. V3 68, 0–13s: Cal bộc lộ quan điểm trái với Lucia về người đó rồi chuyển sang thắc mắc về Donnie; chỉ là suy đoán của nhân vật.
- V3 69, 97–124s và 275–318s: Lucia lần đầu đi câu, Cal/Jason cùng nhóm; Cal xưng gọi hai bạn đang có mặt (0x9F08D9F0, 0x0E17709F, 0x1D790F6A). Họ nấu cá, nói về nhạc và tụ tập ở chòi; không suy ra người bên kia cuộc gọi của Cal (0x5468FC09, 0xFEC350BB).
- V3 71, 160–226s: lời Lucia khuyến khích Jason nhìn nhận năng lực của mình và tìm việc xứng đáng/ổn định; 0x209659F3 ‘they’ chỉ những công việc vừa nhắc, không phải con người; 0xE5406348 nhấn vào năng lực Jason, không phải vẻ bề ngoài. 0x7304A05B Jason mừng vì Lucia ở cạnh, 0x699B8D89 cô bảo sẽ không đi đâu, 0xB0D09BF2 là lời đùa về vòng cổ chân, không phải cam kết/hướng dẫn thay đổi thiết bị. Xưng anh–em được xác minh theo cảnh riêng này; không áp toàn bộ game.
## QA đa nguồn V3 · 21/12/2026 (03:51 VN)

- V3 77, 212–220s: Linda chào Lucia, yêu cầu Chester đi khỏi quầy; Chester nói về quả dứa trên cửa, Linda đáp sẽ lập biên bản cậu vì phá tài sản (0xA5FB7CEF, 0xD5745BE4, 0xC732BF61, 0xF0FA12EF). Nhánh đúng CONV_708_0025 theo thứ tự lượt, không quy sang 0037 có bản ghi cùng âm; không tự giải mã ý biểu tượng quả dứa. V3 77, 250–273s: Lucia thương lượng trả tiền phòng, Linda muốn giữ dây chuyền làm tin; 0xF61E850E nhắc chính dây chuyền có ý nghĩa với Lucia, không phải món đồ không xác định. Nhánh CONV_708_0001, không dùng biến thể trả góp 0017. Linda chào khách bằng thái độ mỉa mai theo tình huống, không mặc định thân mật.
- V3 78, ~21–42s: nhân vật ban đầu hiển thị Stranger, sau mới giới thiệu Zach (0x3A8A316B, 0x3B2CD3E3), nhắc Jason là bạn trai Lucia. Không đổi tag Stranger thành Zach ở lượt trước tiết lộ. V3 78, 90–100s: Lucia hỏi tên Vicki và tự giới thiệu; Vicki đáp mỉa mai, không phải phủ định bằng chứng về danh tính thật.
- V3 79, 18–48s: Vicki và Frankie tranh cãi khoản phí; 0xE953308A 'all yours' là sân khấu chính tối đó theo lời mời ngay trước, không phải lời tỏ tình. V3 79, 236–267s: Vicki hỏi Jason có phải cha của con Lucia, Lucia xác nhận có sự phức tạp nhưng 'yeah' (0xBB9DE715); hỏi ngược cha đứa con của Vicki, không hỏi bồ nói chung. Vicki nói về cha con mình, Jordy và mong có chỗ ở riêng để đón con (0xA960429A, 0x96771CC8, 0x85D27B83), không chuyển lời 'nghiện' sang Jason. Lucia nói Tómas không ở cùng họ; Vicki hiểu nhầm hỏi thằng bé mất rồi à (0xF944E272), Lucia phủ nhận, giải thích dì đang chăm con tới khi hai người ổn định. Không khẳng định Tómas chết hay kết luận pháp lý quyền nuôi con. Người nghe trực tiếp ở đây là Vicki/Lucia qua lượt hiện hình, không suy từ metadata tự động gán Jason.
## QA đa nguồn V3 · 21/12/2026 (04:21 VN)

- V3 88, 217–245s: Dunk nói đùa hết pin giao tiếp, muốn tĩnh lại, Lucia trấn an anh đã giúp cô nhiều (0x0DC5876C, 0xF30FD21D, 0x055176A0); không nhầm “reflect” là thiền định bắt buộc. Cuộc gọi 359–378s xác nhận Dunk hỏi thăm bạn trai Lucia, cô trả lời đã đỡ; không bổ sung chẩn đoán.
- V3 92, 208–260s: Wyman gọi hai người và tự giới thiệu, nhãn ban đầu Mechanic rồi mới là Wyman; Jason tự nói là bạn trai Lucia (0x972704D1), họ đang nắm tay. 0x9775F30E mô tả Thrillbilly là khu vui chơi bùn đất, không chỉ riêng đua xe; giữ thuật ngữ ở V3 97–98. Wyman nói cà phê đậm đặc như bùn, lời đùa. V3 92, 270–280s: Jason trêu giọng Lucia khi nói coffee, Lucia nhắc xuất thân Bohan (0x5318FA46, 0x25571EC3).
- V3 184, 373–385s: cuộc gọi Mia hiển thị trên HUD; Lucia trực tiếp gọi Mom/Ma, Mia đáp thân mật (0x0AE83DA2, 0xC2DC2D8B) rồi phản ứng với lời Lucia nhắc quán bar (0x96FF5FC6). Đây là xưng hô mẹ–con; không khẳng định sắc thái trêu hay trách tuyệt đối. Lucia bế trẻ nhỏ; 401.75–403.25s cuộc gọi đã kết thúc, cô vỗ về trẻ (0x09516D02), không tự gán tên chỉ từ hình.
- V3 114, 264–315s: Jason và Lucia nhắc việc gặp mẹ Lucia (Mia), Jason nói khi đó không biết là mẹ cô (0xDBD07488), thừa nhận cư xử chẳng hay ho (0xBB6533B2); câu 0xE3C4046F là Lucia trích lại lời cộc cằn của Jason khi chưa biết bà, không phải cách xưng hô hiện tại. 0xF6114D1D ‘you two’ là Jason và Mia; 0x088D4E01/0x3B29334C nhắc mẹ Lucia, không dùng đại từ chung gây nhầm. V3 116, khoảng 50/124s: Mia gọi Lucia khi dọn nhà, Lucia gọi Ma và báo dọn xong phía trước (0x6D59D308, 0xCB7B8718); chỉ xác nhận quan hệ và việc dọn dẹp, không suy thêm tình tiết.

## QA đa nguồn V3 · 21/12/2026 (04:51 VN)

- V3 117, 208–264s: cuộc gọi riêng Lorena, Lucia gọi titi (0x38725FE5), kể về Mia làm môi giới nhà đất (0x464AFB96); Lorena nói các con đang ở với Diego, không thể cho nói chuyện với Tomás ngay (0x7DEDEADF), trấn an nhà dì ổn và dặn Lucia cẩn thận (0x570B2FC2, 0x8B8C98C8). Dì–cháu/con theo lời trực tiếp, không suy tuổi tương đối của Lorena và Mia. V3 125, 383–427s: Lorena nói Tommy nhiều năng lượng, Lucia nhờ dì hôn thằng bé hộ (0x3ABB6F8F, 0x3FA486F9); không hiểu double dose là thuốc.
- V3 120, 52–68s: Dre'Quan nhớ Jason và mình gặp khi chơi bóng bầu dục ở Ambrosia, hai người đều không hợp môi trường và kết bạn (0x2CBDFDEF), Boobie kể chuyện bóng bầu dục thời nhỏ. Căn cứ cho lời thân mật, không suy mọi cuộc gọi hay giai đoạn quan hệ đều sử dụng cùng đại từ. V3 134, 31–38s: Jason nhắc cả hai tới vào năm hai, anh đến sống với bà sau chuyện của mẹ (0xAC04844D), Lucia bày tỏ tiếc nuối; không tự khẳng định cấp học hay chuyện đã xảy ra với mẹ.
- V3 123, 338–367s: Brian nhận xét Lucia là người đáng giữ, Jason đồng ý (0xDC30A42D); Brian bắt đầu hồi tưởng hội chợ lưu động đến quê hồi nhỏ (0x32C6D97C, nhánh CONV_534_0098 được khớp trực tiếp, không dùng variant khác). V3 132: đặt burger Junior/Daddy Rooster, không hiểu Junior là phần gà nhỏ; đồ uống Sprunk nhìn thấy là ly giấy có ống hút. V3 135, 17–34s: Raul và người phục vụ trao đổi tiếng Tây Ban Nha; hỏi Lucia có nói tiếng Tây Ban Nha không, cô nói hiểu được sơ sơ (0x31129B08/0xA36DFFBD). Không suy năng lực ngôn ngữ rộng hơn lời trong cảnh.

### V3 148 — Jason và Lucia, trao đổi về mẹ và chuyện có con (179–240 giây)
Các dòng có tag Jason/Lucia và voice khớp cho thấy hai người đang nhắc lại lời Lucia từng kể với mẹ sau khi chia tay; Lucia nói mẹ liên tục gây áp lực, nên từng kể rằng đã gọi Jason và rằng anh không muốn có con. Đây là lời kể của Lucia, không phải bằng chứng Jason thực sự không muốn có con. Jason yêu cầu Lucia đính chính; Lucia đồng ý. Dùng anh–em giữa hai người trong cảnh này; “she” chỉ mẹ Lucia ở những câu có ngữ cảnh trực tiếp. Không suy rộng sang các cảnh khác.
