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
| 00037–00038 | Lời thu âm của nhà tù tách khỏi Lucia. Sau khi ra trại, Lucia nói riêng với Jason về giới hạn đi lại, tiền tiết kiệm và đầu mối do Kat giới thiệu. Tin nhắn Cal hiện xen thoại. | Chỉ áp xưng hô anh–em khi đúng lượt hai người. “Lead” là mối làm ăn chưa chốt; không nhập tin nhắn Cal vào hội thoại. |
| 00039–00040 | Rhonda hỏi Jay về “baby mama”. Brian tự xưng nhiều vai với Jason. Cal hỏi ý kiến về hồ sơ hẹn hò rồi đùa “full dance card”. | Lời đùa/câu hỏi không xác nhận quan hệ huyết thống. “Full dance card” là kín lịch hẹn, không phải lịch nhảy thật. |
| 00041–00043 | Lucia nói đùa “nine month government job” sau thời gian ở tù. 00042 thấy nhiều dòng mang cùng nhãn Aviator nhưng khác màu; hiện cả D-Man trong mục tiêu ở 00043. Jason sau đó dẫn Lucia vào nhà và dặn về công tắc. | Giữ giọng tỉnh bơ, không biến câu nói thành việc chính phủ giao. Không suy Aviator luôn là một người hoặc đồng nhất nhãn với mục tiêu HUD. Dặn không đụng công tắc, không dùng “bọn tôi” loại Lucia ra. |
| 00046–00047 | Lucia gọi hỏi tài khoản phục vụ yêu cầu của cán bộ giám sát. Jason đáp ở 00:53; sang 00047 Lucia xác định gặp tại ngân hàng Fleeca. | Giữ xưng hô trong chính cuộc gọi. Tên Lucia trên HUD không đồng nghĩa Lucia nói mọi câu; hành trình tới Fleeca là giao diện. |
| 00054 · 05:46 | Tin nhắn xuất hiện dưới tên Lucia: hai người không tới ngân hàng kịp và cô hỏi dời sang ngày mai. Clip có đoạn chuyển menu/trạng thái. | Giữ anh–em trong tin nhắn đã khớp khóa. Không xem lịch ngày mai là cuộc hẹn đã thực hiện, không gán tag thoại cho tin nhắn. |
| 00057–00059 | Shirley gọi Jason, sau đó Jason và Lucia nói riêng ở nhà. Lucia nhắc chuyện Donnie chỉ nhìn ngực cô khi nói, rồi trêu Jason có mùi sau khi tập. | Giữ câu mỉa và giọng thân mật trong chính cảnh. Hiện thông báo tập cùng lúc không làm nó thành lời của nhân vật. |
| 00061–00068 | Các đoạn đi thuyền/lặn lặp cùng loại địa hình nhưng có tệp riêng. Jason đến Island Dreams và Kenton chào ở 00068 · 05:46. | Dive/Surface là nút thao tác. Tách nhãn Kenton khỏi một câu chào tương tự của Dook trong nguồn. |
| 00070 · 00:10–01:22 | Jason giải thích tài khoản tiết kiệm chung. Mục chọn tài khoản thanh toán là UI; gần 00:58 có lời nhạc riêng. | Không gộp tài khoản thanh toán và tiết kiệm. Lời nhạc không dùng tag của Jason hay Lucia. |

## V4 00071–00076: ở nhà, Shirley và Peggy
- 00071–00072: BuckMe báo đạt mục tiêu Family Savings, tách với thoại; Brian nhắn Jason ra bến du thuyền. Lúc tập ở hiên, Lucia hỏi Jason có nhớ lúc ở một mình không; Jason nhắc căn nhà ban đầu chưa có mái. Chưa đủ căn cứ ở đoạn này để chốt người Lucia nói đến khi dặn báo trước lúc người kia về.
- 00072–00074: lời than của Shirley ở cổng nối sang đề nghị lấy xe điện của Peggy. Shirley nghĩ Peggy bỏ bê cuộc sống từ khi có xe; đấy là nhận định của Shirley, không phải lời người kể. Hỏi, nhận, từ chối là các lựa chọn tương tác. Peggy nổi giận với Jason khi mất xe. Giữ cách gọi “công chúa nhỏ” ở tương tác với Arugula, không áp cho Lucia.
- 00075–00076: cảnh di chuyển trên bộ và đường thủy gần Cannon Sound; không suy diễn thoại từ lời stream, tên khu vực hoặc HUD điều hướng.

## V4 00077–00080: gói hàng ở Atlee River
- 00077–00078: người câu cá chỉ cho Jason căn chòi phía hạ lưu, vốn là chỗ câu cũ của ông; giữ nhãn Stranger (Người lạ). Không gộp các biến thể ngắn/dài của lời chỉ đường. Tag Kingfishers là tên nhóm; câu cá sấu trắng dùng “hàng trắng” phù hợp với mục tiêu hiện trên HUD.
- 00079–00080: Jason báo với Donnie đã lấy lại gói hàng; Donnie chỉ điểm giao là nhà di động, và Jason mỉa chuyện không được cảm ơn. Giữ câu chơi chữ về lá cờ và Donnie “bay”. Tin nhắn Lucia và Donnie là kênh riêng, không tính vào tag phụ đề.

## V4 00081–00090: bến Brian, Dodo và chuyện gia đình
- 00081–00082: Local/Locals là hai tag hiển thị; ở bãi xe, hai cảnh sát cùng mang tag Cop nhưng SQLite ghi hai mã giọng khác nhau. Lấy “prints” ở đây là lấy dấu vân tay; đừng trộn lời của họ với lời người được đưa đi.
- 00083–00086: Brian giao Jason chuyến đi lấy hàng ở Leonida Bay bằng Dodo và hỏi chuyện Donnie ngoài giờ (chỉ là câu hỏi). Riêng Cal chỉ cách xịt rửa thân thuyền. Lượt chơi lặp lại cảnh giao việc và bay; kiểm chứng lại tag, không đếm lại câu đã gắn. Lucia trêu Jason là ngài phi công; “cái que” là cần ga, các biến thể giống nhau cần phân biệt. Lời Jason dặn Lucia ở bến nối với lúc anh nhắc lại bên thuyền.
- 00087–00088: Lucia và Jason nói chuyện trên Dodo, rồi cán bộ giám sát gặp họ sau khi hạ cánh. Tách từng người nghe: cán bộ hỏi Jason về việc Lucia có ở cùng, nhưng nói lời cảnh báo trực tiếp với Lucia. Ở nhà, Lucia nói Tommy đang vui với anh chị em họ, dì Lorena và chú Diego; chưa muốn liên lạc trước khi hai người biết mình có thể lo được cho con.
- 00089–00090: Lucia hướng dẫn Jason thiền; nút hít/thở trên HUD không phải thoại. Sau khi Jason hỏi Lucia có đi cùng không, cô trêu chuyện uống mimosa với bạn và nói về anh. Điện thoại của Donnie xác nhận Dodo đang sửa ở Sherwin Boatworks, Southwind; không nhầm nơi này với người đang gọi.

## V4 00091–00094: nhiệm vụ tìm Janet
- Trước khi Alan Coleman tự giới thiệu, phụ đề hiện Stranger; Jason là người chơi trong lần này. Bản có Lucia là biến thể riêng. Alan lo cho Janet và chỉ nghi có băng nhóm; Las Venturas là chuyện Alan nhắc lại, không phải địa điểm hiện tại.
- 00092 00:58: câu về cửa hàng quà ở Marlowe Vineyards hiện Alan. SQLite và cột Actor nguồn ở record `story000:782:191` lại ghi Jason; giữ hai loại dữ liệu riêng. Cùng key có record khác ở patch 990, không được gộp. Phần bị banner stream che chưa được xác minh.
- 00093–00094 chủ yếu xem đồ lưu niệm, thay đồ, luyện tập, xem bản đồ rồi di chuyển. Các nhãn giao diện không tính là tag thoại.

## V4 00097–00106: Cottonmouth Lake, chuyện gia đình ở hiên và quán
- 00097–00103: đi qua Cottonmouth Lake, bến và cánh đồng; giữ tên loài/địa điểm và nút tương tác ngoài tag. Driver và các cụm lặp ambient phải có đúng record, không dò bằng một phần câu rồi gán đại.
- 00104: Jason thấy Lucia đeo dây chuyền anh tặng; hai người nói về con chung và dự tính đón con từ bang Liberty. “Booster seat” là ghế nâng trẻ em trên ô tô. Lời Jason nhắc cho Dolores ăn không phải nhãn giao diện cùng chữ.
- 00106: Brian đang uống Bushwacker; người ở quầy có tag hiển thị Patron (Khách) dù SQLite đặt tên Aussie. Lời Brian cảm ơn là đáp lại khách, không phải khen Jason.

## V4 00107–00118: Donnie, rồi đến đoàn Mattia
- 00107–00110: Brian thuật lại lời phàn nàn về số hàng. Pilot Pete và Dispatcher là hai giọng khác nhau; giữ NL74573. Donnie nói với đầu mối ở nhà chứa máy bay trước khi chuyện đổ bể. Sau đó về nhà lắp đồ là cảnh riêng: Lucia trêu Jason xem ai nhanh hơn; dòng mờ gọi Donnie không phải lời Donnie.
- 00112–00116: tin nhắn về Kat và Mattia không phải phụ đề. Cảnh Mattia nói đến FLAM và tác phẩm gấu là quãng đi thuyền; tách lời trầm trồ của Jason và lời nói tiếng Ý của Mattia. Trên du thuyền giữ Maleek Rivers riêng và không gộp những người cùng mang nhãn Stranger.
- 00117–00118: ở cửa quán, Local hỏi về một người không đến; Mattia chỉ hai nhóm ba khách, không đếm đồ vật. Người dẫn vào khu VIP nói 'Your table'; Mattia hát riêng, không nhập vào lời streamer hoặc HUD.

## V4 00119–00124: Brian, Lori và Doug
- Mattia nhắc chuyến đi với Kat; sau chuyển cảnh Jason nhận cuộc gọi riêng của Brian rồi Lucia. Tại bến Lori hỏi việc ổn định; Brian đánh giá thái độ của Jason, không phải Lori.
- Câu “bố nói với mẹ” nằm trong phép ví với Donnie như đứa trẻ bị bắt thò tay vào lọ bánh. Không ghi quan hệ cha mẹ hoặc danh tính người mẹ từ phép ví.
- Lori nói với Brian rồi dặn cả hai cẩn thận, Brian trao đổi riêng với Jason và Doug. Brian báo Donnie đã chết; ghi là lời Brian trong cảnh, không lấy lời khiêu khích trước đó của Doug làm xác nhận độc lập. Dòng mờ sau câu Lori nói mình ổn chưa xác định người nói.

## V4 00125–00130: sau lời báo về Donnie
- Brian nói chuyện mua căn hộ khác, Jason hỏi việc làm rồi tìm cách báo cho Cal. 00130 Jason nói lại rằng anh kể máy bay Donnie hỏng rồi rơi; đây là nội dung Jason đã kể, không coi là sự kiện được xác nhận.
- Khi Jason đến lấy đồ của Donnie, Aviator gọi đến rồi xuất hiện gắn tag Aviator; không phải Pilot Pete vì cùng làm phi công. Những câu Brian hỏi về lá cờ/túi đồ có nhiều record cùng nguyên văn, chưa chốt nhánh.
- 00129 04:10: “pester date” là một cuộc hẹn trên Pester. Các mục Pester matches/profile trong SQLite và glossary dự án đều xác nhận tên ứng dụng. Đã sửa đúng record 567:517, không thay hàng loạt những chỗ “pester” là động từ.

## V4 00131–00140: Cal và Lucia
- Cal chưa thấy đám tang, nghi Jason và Lucia thông đồng với Donnie; câu tiếp gọi Donnie là kẻ chủ mưu. Không thay lời nghi ngờ bằng một kết luận. Khi về lai thuyền sau buổi câu, Cal nói câu về người chị/em gái sau cuộc gọi; chưa chốt cô ấy lớn hay nhỏ tuổi hơn.
- Trên xe về nhà Jason nói mừng vì Lucia ở bên. Câu đón ở chỗ làm nói trực tiếp với Jason; không mang cách xưng hô của Cal vào cảnh riêng của hai người.
- Sau cảnh tập luyện và lặn qua Corsair Key, Shoeless Keys, Gambit Bay, Jason ghé Travlis Deep. “Mr. Fancy” là lời mỉa của Locals, không phải danh xưng chính thức.

## V4 00141–00146: Visitor Center và bệnh viện
- 00141: Local ở ngoài xin thuốc và mời đập tay; không nhập vào đoạn Mattia và Kat giao việc. Kat nói câu tiếng Ý ở dòng sáng; tag không xác nhận người ở dòng mờ.
- 00142–00144: Jason dặn Lucia để anh lấy túi trong tủ gửi đồ; cảnh cô đã ra tù nhưng vẫn bị giám sát, không dịch thành đang chịu án treo. Hai Tourist trao đổi về Gemma, dù cùng tag. Jason bị thương, Lucia và Cal hỗ trợ; phiên bản câu nói trên thuyền có record trùng, chưa chọn theo suy đoán.
- 00145–00146: Lucia nói chuyện với Andy, rồi đến thăm Jason; tag Police/Staff Member không đồng nghĩa cùng một người. Lucia gọi Jason tỉnh lại; chỉ xác nhận tag dòng sáng, không quy dòng mờ cho cô.

## V4 00147–00155: chỗ nghỉ, Zach và Vicki
- 00147–00148: Lucia đùa với Jason về cấp cứu đường không, sau đó họ bàn chuyện laptop/đồ ăn ở chỗ nghỉ. Tách bản tin có Méndez khỏi đối thoại. Chester nói chuyện hầm trú với Linda; không lấy lời từ hai cảnh làm lượt nói liền nhau.
- 00149–00152: Lucia tìm thuốc cho Jason. Addict là tag thật trên hình dù metadata đề xuất Paramedic. Người ở cửa chuyển từ Stranger sang Zach khi chỉ phòng Vicki. Hai chỗ Lucia gọi nhầm Vicki là “anh” đã sửa; “anh ấy” vẫn chỉ Jason, bạn trai đang bị thương.
- 00153–00155: Delights là địa điểm, Frankie Delight là tên nhân vật. Vicki nói về chia tiền boa và hỏi liệu Jason có phải bố đứa bé; chưa coi câu hỏi là sự xác nhận.

## V4 00156–00162: Dunk, Moses và Watkins Auto Parts
- Vicki nhắc Scampi Night ở Delights; Dunk nói về Gellhorn bằng lối ví von. Tại chỗ Dunk, Vicki hỏi anh ấy có nuôi mèo không, có câu đáp của Dunk tách riêng; không gọi người nghe là “cô”. Không lấy dòng mờ làm tag Vicki.
- Lucia đến Watkins Auto Parts nói chuyện với Moses. Phí Moses miễn là **đăng ký xe lần này**, không phải tặng xe; xác minh bằng lời trước đó trong cùng cảnh. Cuộc gọi Lucia cho Jason và các thông báo của Linda/Cal không phải lời Moses.
- Thợ làm tóc và Nhân viên là hai nhãn thoại khác nhau; màn hình trang điểm/quần áo, thông số xe và bản đồ là giao diện.

## V4 00163–00168: Zach, Lorena, Wyman và Kyle
- Kolt & Associates là tag nhóm. Zach ở motel nói về cái khóa. Đoạn chuyện với Lorena có dấu nói bằng tiếng Tây Ban Nha; cuộc gọi Dunk diễn ra riêng, không suy họ ở cùng chỗ.
- Wyman nói về chiếc xe như một người; “gas” trong cảnh là nhấn ga. Ở công trường, Guard dùng “for the low” cho giá vật liệu rẻ. Sau đó Moses nói về xe khác với Lucia; chọn biến thể Lucia theo nhân vật trên hình, không gắn cho nhánh Jason.
- Người lạ tự giới thiệu Kyle McKittrick, sau mới hiện tag Kyle. Trái cây và giá dâu là lời kể của Kyle; “cần câu cơm” trong cảnh là chiếc máy bay, không phải số tiền hay trang trại.

## V4 00169–00178: đường về motel và cự đà
- Từ McKittrick Farm qua Frogswater, các tên khu vực và chỉ dẫn đường là HUD. Ở đoạn an ninh, Security Guard và Cop có thể cùng hiện, không gán cả hai cho một diễn viên. Resident nói với Chester có thể khớp Shanese trong dữ liệu nhưng tag cần giữ Resident.
- Sau cuộc gọi Dunk–Lucia, lời loa DJ là nguồn khác. Đừng coi menu kiểu tóc hay tin bị QR che là bằng chứng tag.
- 00177: mục tiêu và câu sau xác nhận lũ “little shits” được nhắc là cự đà. Đã sửa nghĩa đối tượng, không bỏ giọng bực của nhân vật. 00178 trở lại xưởng; lời Moses hẹn chờ, còn câu ngắn “Nice” chưa đủ chọn record.

## V4 00179–00184: Dunk, Bill và Peaches
- Dunk gặp lại Lucia; cả hai nhắc “Bill with the Pill”, là biệt danh chứ không phải tag hiển thị. Bill nói đã về hưu. Peaches là chó của Bill; không gán tên đó cho Lucia.
- Bill vừa hỏi tên người lái là Lucia, sau đó đáp câu của Dunk về “tận nguồn”. Xưng hô trong câu đáp nhắm Dunk, dù Lucia vẫn lái xe. Bill nói nhóm Kolt & Associates đang căng thẳng, không miêu tả họ giật mình.
- Hai người nói chuyện trên đường về; Lucia dặn không vòng vèo nữa. Các lần phát lại cảnh gặp Dunk ở 00183–00184 không phải diễn biến mới, không đếm lại tag đã khớp.

## V4 00185–00188: sau cuộc gặp Kolt và cuộc gọi Dunk
- 00185 02:07–02:58: Dunk hỏi về nơi họ sắp vào và sau đó hỏi vì sao Bill cư xử kỳ lạ; Bill lần lượt đáp, rồi nhắc đến Peaches. Không đổi người nghe sang Lucia chỉ vì cô đang lái. Kolt & Associates là nhãn hiển thị, không tự đồng nhất các giọng mang nhãn nhóm.
- 00186: Bill van xin vì lo cho Peaches. Dunk nói với Lucia về lời hứa và sau đó bảo cô kiếm xe cho cả hai (06:10), không phải chỉ cho Dunk. Không gán câu có hai biến thể trùng chữ khi chưa chọn được nhánh.
- 00187: Dunk nói nhóm kia ẩn trong khu bowling cũ; Lucia nói anh đã giúp đủ. 00188 00:04–00:34: Dunk gọi hỏi thăm bạn trai Lucia rồi hẹn nhắn các địa điểm. Người đáp ngắn là Lucia; không nhầm lời trong điện thoại với tin nhắn HUD hay streamer.

## V4 00189–00198: Pudding, Moses và cuộc nói chuyện Lucia–Jason
- 00189/00:21 tag DJ là lời radio. 00190 ban đầu có Local và Lucia qua điện thoại cùng hiển thị; sau đó có hai câu Cop, không mặc định cùng một người.
- 00191/00:51–00:55: Pudding là con chó trước mặt Lucia. Người lạ quát chó, còn Lucia đáp về nó ở dòng có tag riêng. 00192/01:41–01:51: Moses nhận xe từ Lucia tại xưởng; sau đó là thao tác điện thoại và menu, không phải lời trong đoạn giao xe.
- 00195 cuối đoạn lần lượt thấy Local và Worker; không xem họ là cùng người. 00196/01:22 Lucia dỗ Jason nằm lại, 02:58 câu của Lucia có lời đáp mờ riêng. 04:10 câu nhắc Dunk trong cuộc trao đổi Jason–Lucia dùng anh–em. 00197–00198 chuyển qua nhiều tình huống ngắn; giữ nhãn Hostage, Staff Member, Cop và HUD tách biệt, không rút một timeline cho toàn game.

## V4 00199–00206: Delights, kế hoạch của Lucia và đường đua
- 00199/03:40–03:46: Vicki nói nhắm vào Delights và cần người bên trong hỗ trợ, không chỉ định ghé. Sau đó Wyman tự giới thiệu mình ở motel; Jason và Lucia nói riêng về cách phát âm “coffee” và Bohan.
- 00200/01:39–01:50: Lucia chỉ ra tiệm cầm đồ và khu bowling được nhóm buôn thuốc sử dụng; không phải họ đến chơi bowling. Phương án trên màn hình là lựa chọn, không phải việc đã làm. Về cuối, cuộc gọi Dre’Quan và lời Jason kể về người quen là hai lượt riêng.
- 00201–00202: không chọn trong bốn biến thể câu Lucia nếu chỉ trùng chữ. Hai cue có tên Kolt & Associates mang mã giọng khác nhau; giữ nguyên tên nhóm hiển thị. “Poppin’ off” ở 00202 là tình hình đang căng lên.
- 00203/03:22 Lucia đứng bên xe mắc bùn khi nói; người địa phương cũng có dòng riêng. Linda nói qua điện thoại về dọn phòng. 00204–00206: Stranger trong cảnh đường đua nói riêng với Lucia, còn tên xe và trạng thái đăng ký là UI.

## V4 00207–00214: cuộc nói chuyện trên xe, cuộc gọi Dunk và Dick
- 00207/01:10–01:26: Jason lo chuyện có người dọn phòng; Lucia trấn an rồi nói cả hai nên lo rời đi. Không điền danh tính hay đồ vật vào phần lời không nêu rõ. 00208: lời Moses cảm ơn tại xưởng và cuộc gọi sau đó là hai lượt khác nhau.
- 00209/03:46–04:10: Dunk gọi khen Lucia, dùng cụm 'one-woman PG money machine'; giữ PG trong lời thoại. Sau đó Lucia bảo Dunk có tin cho cả hai. Các khung kiểu tóc không phải lời dẫn. 00210/04:10 Jason nói đã lấy đủ, chữ mục tiêu tìm thuốc thuộc HUD.
- 00213–00214: Staff Member và Clerk là tag gốc khác nhau, bản Việt nhất quán 'Nhân viên'. Giữ Dick là tên người được gọi. Tin nhắn có tên Jason ở 00214/02:58 không phải phụ đề thoại.

## V4 00215–00218: phòng motel và những nhãn thoại chồng nhau
- 00215/05:22: Lucia mời Jason xem cùng; khung sau cho thấy cả hai ngồi chung trước TV. Chương trình TV và nội dung điện thoại không phải lời của hai người. 00216/01:20–01:22: Jason bảo ra ngoài một lát, Lucia đáp tạm biệt. Tại 04:34, chính Jason hỏi Lucia có muốn ra ngoài không.
- 00216/01:46: nhãn Shanese hiển thị trực tiếp, khác cảnh trước có nhãn Resident. Không thay thế chung mọi nhãn bằng tên riêng.
- 00217–00218: các nhãn Local/Locals, Hostage, Staff Member, Lucia và Jason có lúc xuất hiện cùng màn hình; không gộp câu. Jason nhắc ngăn đựng tiền ở quầy, không phải két sắt. Câu giả định của con tin vẫn là giả định; không coi có thai là tình tiết đã xảy ra.

## V4 00219: Vicki, Jordy và Delights
- 01:20–01:51: Vicki nói với cả Jason và Lucia qua cuộc gọi nhóm. Câu gọi tên Lucia phân biệt với phiên bản Vicki trực tiếp gọi Jason; các biến thể cùng chữ còn chờ đối chiếu tiếp. Kế hoạch kiếm tiền và đưa Jordy ra khỏi nơi ở hiện tại là đề xuất của Vicki, chưa phải việc đã xảy ra.
- 02:51–03:00: Jason hỏi Jordy là ai; Lucia trả lời là con gái Vicki và nói tiếp về sự nghiêm túc của Vicki khi bàn chuyện tiền. Không gộp hai người thành một đối tượng đại từ. Jason hỏi Lucia về Delights ngay sau đó; giữ anh–em trong cảnh này.

## V4 00221–00226: trở lại Gellhorn và phân biệt nhãn nhóm
- 00222/04:03–04:32: các lượt Kolt & Associates, Lucia và Jason hiển thị riêng. Nhiều người có thể cùng dùng nhãn Kolt & Associates. Lucia mỉa mai khi nhắc bị nhóm buôn thuốc vây, không nói “ngọt ngào”. 05:15–05:25: Jason nhắc người quen có ích, Lucia nói họ ít lựa chọn; không tự điền danh tính chưa hiện trong đoạn hẹp.
- 00223–00224: nhãn gốc Cops là số nhiều dù bản dịch nhãn vẫn là “Cảnh sát”; không gộp các mã giọng. 00226 có một người lạ lên tiếng ở 03:06 giữa cảnh lái xe đêm; lời đe dọa là thoại của NPC, khác bình luận streamer và chỉ dẫn UI.

## V4 00227–00234: tiêu đề tin, cuộc gọi Lucia và chiếc Futo
- 00227/03:36–03:46: Lucia bàn quan hệ của người trong tin rồi đọc nguyên một tiêu đề. Trong SQLite, tiêu đề độc lập (565/0xC8DEC93F) khác với lời dẫn đọc tiêu đề (1116/0x432395D1). Để đối chiếu bản dịch tiêu đề ở lượt QA UI.
- 00230/05:57–06:37: Jason gọi “Lu”, hỏi Lucia đang ở đâu, rồi nói phải mất một lúc mới tới. Cô nói đang ở khách sạn cũ sát bờ nước, ví von hạng năm sao và giục anh; câu trả lời xác nhận cách xưng hô của riêng cảnh này.
- 00231–00234: mục tiêu hiển thị chiếc Futo đời ’85, bản đồ có đảo Draper và các vệt đường sắt. Source `final/898/10000` (0xDEC231C9) nói rõ Leonida Customs giữ Futo. Moses nhận xe và nói về họ tại 00234/05:22: “Customs” ở đây là hải quan, không phải tên một xưởng độ.

## V4 00237–00240: cuộc đua bùn và lời đùa nối nhau
- 00237/01:08–01:24: Jason đề nghị tập cho nhanh hơn; Lucia trêu riêng anh, ngập ngừng đề nghị “tập vài bài” ở nhà. Jason nối lại chữ “tập”; giữ giọng anh–em và nghĩa bóng không nói trắng ra. 02:10 người gọi tại khu đua bùn là Jason, không phải biến thể Lucia. Wyman gọi Sparky Malarky trong cảnh tại sân đua, không áp làm tên thường gọi ngoài cảnh.
- 00238/00:31–00:36: Sam nói trước; Billy nhắc Ian và xà phòng, dòng mờ là “Oh!”, sau đó mới có câu riêng của Ian về trại cai nghiện. 00:58–01:01 Billy nói đừng “eat shit”; Ricardo đùa lại về vị. Giữ hình ảnh ăn để câu nói sau còn gây cười và không gán dòng mờ cho Ricardo.
- 00239–00240: nhãn **Announcer → Bình luận viên** ở các câu đã xác nhận. Lời loa là bình luận theo từng lượt đua chứ không phải streamer. Số vòng và vị trí là HUD; màn hình đen có thể ngắt rồi bắt đầu một lượt khác. “Damn” trong câu tự hào nhấn cường độ, không có nghĩa chê đất nước.

## V4 00241–00248: sau cuộc đua và nhãn Shanese
- 00241–00244: cùng lời bình luận có thể phát lại ở nhiều lượt, không đếm lại. Sau cuộc đua, Billy nói với cả hai về việc làm. 00244/03:58–04:03 Lucia nói riêng với Jason về lời hẹn của Billy, nhãn Race Organizer cùng lúc thuộc người khác. “Nếu anh ấy chịu gọi thật” giữ tính điều kiện, không phải đã gia nhập nhóm.
- 00245–00246: lời mời tại sân đua, tin Wyman về xe đang làm dở và lời loa giới thiệu nhạc là ba nguồn khác nhau. Mud Park trong cảnh này giữ “khu đua bùn”.
- 00247/02:32–02:42: Shanese và Chester đùa về tru với trăng, rồi Chester nhắc trần bê tông và mặt trăng giấy. Record 0x046B721B hiện Shanese trong lần quay này nhưng đã thấy tag Resident ở phiên bản khác. Giữ xuất bản hiện có và ghi cả hai dẫn chứng theo cảnh; không đồng nhất mọi Resident với Shanese.

## V4 00249–00252: giao xe và giả thuyết về ổ cứng
- 00249/01:35–01:38: Moses đón xe tại Watkins Auto Parts rồi cảm ơn về việc trước đó. 00250/01:01 là tin nhắn với tên Jason, không phải câu được nói. Không suy người nhận chỉ từ ảnh thông báo.
- 00251/05:13–05:50: Lucia gọi tên vật là ổ cứng trong túi; Jason nói nhiều người nhắm tới và coi đây có thể là cơ hội của cả hai. Chốt xưng hô anh–em cho lượt này. 00252/01:22: Lucia **đoán** nội dung là tài liệu tống tiền, Jason có lượt đáp riêng. Không biến lời suy đoán thành tình tiết xác nhận.

## V4 00254–00259: Moses, mẹ Lucia và lời đoán về ổ cứng
- 00255/00:44–01:10: Jason hỏi ai giới thiệu Moses. Lucia nhắc chính Moses đã đổi biển số Tulip cho hai người. Lời Moses về chiếc xe để cạnh tiệm thuộc lượt khác.
- 00256/01:46 và 02:10: Lucia trêu Jason rằng mẹ cô sẽ đòi một căn phụ nếu họ phất lên, rồi nói mẹ không ghét anh, chỉ muốn bảo vệ cô. Đây không phải bằng chứng đã cưới hay mẹ đã chuyển đến. 00257/04:10 lời Jason rủ Lucia đi lấy xe và lời Moses cùng hiện nhưng thuộc hai nguồn riêng.
- 00259/02:34 và 03:22: Lucia cho rằng có thứ Aldo Méndez muốn giấu và lo điều có thể xảy ra nếu họ bị tìm ra. Đây là nhận định của Lucia, không phải dữ kiện xác nhận về nội dung ổ cứng.

## V4 00260–00265: Delights, tiền boa và hình xăm
- 00261–00262: Mario hỏi về người diễn thay, Frankie giới thiệu người thay cho Mario ở 00262/00:21. Câu “Okay!” là dòng mờ khác, không tự gán cho Frankie. Lời giới thiệu trên sân khấu không phải lời Lucky nói gần đó. 00263: lúc trở về, lời Jason than và lời Lucia bảo thay đồ ở nhà nghỉ là hai lượt giữa họ.
- 00264/00:53–01:24: Vicki đùa về Jason và Ladies' Night, Jason nhắc tiền boa, rồi Vicki hỏi về tiền khi gặp lại và Lucia trao phần của cô. “Tips” không phải lời khuyên; người nhận “For now, this is yours” là Vicki, không phải Jason. Không coi biệt danh đùa là xác nhận vai trò gia đình.
- 00264/02:34–02:36: “they” trong câu hỏi của Lucia chỉ những hình xăm Jason vừa nhắc, không phải một nhóm người. 00265 có nhiều biến thể Billy giống nguyên văn, chưa chốt chỉ dựa vào nhãn tên.

## V4 00266–00269: nhóm Billy và cuộc gọi về Ambrosia
- 00266–00267: EJ gọi Billy, sau đó Ricky và Billy có tag riêng. Ở 00267/01:01, câu hỏi của Billy và lời đáp mờ phải tách. Lời bảo vệ ở 00266/02:58 nói cảnh sát đang tới, không xác nhận đã đến.
- 00268/04:54–05:22: Lucia gọi báo tin Cal gửi về Ambrosia. Jason hỏi liệu có liên quan người của Mattia không; cả hai đoán chứ chưa biết. Jason đề cập khả năng đi Vice sau khi giải quyết việc còn lại, không phải thông báo đã đi. Các phiên bản câu trùng chữ chưa được chọn theo key.

## V4 00270–00273: Paleo Bro, Bret và Killtelligence
- 00270/03:22: Paleo Bro tự nhận là đối thủ trời sinh, còn câu của Stranger cùng xuất hiện thuộc bản ghi và người nói khác. 03:46 lại có giọng khác mang nhãn Stranger.
- 00272/05:22–05:46: Jason nói đang ở tạm, Bret nói về lượng thịt hươu mình ăn được. Tag hiển thị là Bret ở bàn và Bret Vogel ở đoạn 00273; không tự thay tag gốc để đồng nhất tên. 00273/00:10 xác nhận Killtelligence là thương hiệu trên xe; lời quảng cáo về muối là lời Bret, không phải mô tả thực tế bên ngoài game. 03:46 Jason trêu Bret về ảnh Snapmatic, giữ cách xưng hô thân quen của đoạn.

## V4 00274–00285: Watkins, Beefslap và Tootsie
- 00274–00275: tin Jason về Vogel/Marauders và thao tác gọi Paradise Taxi khác với câu chào của tài xế. 00281/03:41–03:47 Moses chào khách tại Watkins Auto Parts, hỏi hôm nay cần làm gì cho xe; các nút dịch vụ không thuộc lời thoại.
- 00282: Beefslap dùng biệt danh “Jay and Spray” với Jason, khác biến thể gọi Lu. Anh bực vì người kia khoái giành hết hào quang. 00283: giữ Apple Shot là tên trò, Beefie là biệt danh, và tách lời loa khỏi HUD tên thử thách.
- 00284: Lucia hỏi nên rời nơi ở vì có thể người ta không còn muốn tiếp; chưa phải quyết định. 00285: Tootsie là bò thi sắc đẹp trong lời của người nuôi bò sữa. Lời kể có người trả tiền xem nó tắm bùn là lời của nhân vật trong cảnh, không suy hình thức hay địa điểm khác.

## V4 00288–00293: Kyle và lời thoại ở các điểm dừng
- 00288: lời dân địa phương bình luận quần áo và câu nhân viên đề nghị giúp là hai nguồn ngoài menu. 00289: Kyle chào qua điện thoại, có nhiều record trùng. Final Chapter giữ nguyên làm tên nhóm hiển thị.
- 00290–00291: biến thể Jason gọi Kyle khác biến thể Lucia. Kyle đùa hoặc khoe về dâu tây và một kỷ lục; chỉ lưu là lời của Kyle, không xác nhận thực tế. Câu cảm ơn tại 00291/04:58 là Jason, không phải bản ghi cùng câu của Lucia.
- 00292–00293: các mục trang bị và chọn kiểu là UI. 00293/04:58 tag SWAT nói rõ vật là cát vệ sinh mèo; Local ở sau nói cần đi nằm nghỉ. Tên địa điểm và nút ảnh không phải người nói.

## V4 00297–00300: Caleb và lời cầu cứu bên đường
- 00297/00:05–00:29 và 00298/01:22: Caleb nói mỉa về chuyện trả đũa rồi bảo người chơi đi, mình sẽ chợp mắt; các lệnh dừng máy kéo và bảng xe là HUD. Không đổi tên hiển thị theo toàn bộ biến thể.
- 00299/06:10: Nhân viên và người địa phương có hai lượt nói chồng, một người đuổi ra ngoài, người kia rút lui vì không muốn vào tù; không ghép chung thành một câu.
- 00300/05:57–06:19: Người lạ van xin giúp chồng, kể có tai nạn và không nhấc được anh ấy một mình. Đây là điều cô ấy kể, chưa phải sự kiện độc lập được xác nhận. Jason đáp trấn an; không dịch như mất kiên nhẫn. SQLite gắn các bản ghi với Wendy, nhưng giữ nhãn Stranger như hiển thị.

## V4 00301–00304: Wendy/Ronny và Checking Out
- 00301/02:10 Jason báo đã giúp xong; đúng bản ghi Jason, không gộp với biến thể Lucia. 02:26–02:34 Stranger gọi Ronny trong lời mắng và nhắc cổng thiên đường. 02:38 câu về bát sữa không nhất thiết hướng tới Jason. Không đổi tag hiển thị Stranger thành Wendy; tên là dữ kiện riêng trong SQLite.
- 00302/00:58 dòng sáng Lucia hỏi về va li; Yep là lượt đáp mờ. 02:10 Chester nói lượt sáng, Get off of me! thuộc giọng khác; 02:16 Mobster hỏi tung tích cặp đôi, dòng mờ là câu chối. Không chuyển tag qua dòng mờ.
- 00303/02:58 Lucia rủ Jason chạy, không phải chạy thử; 00304/00:05 Jason hỏi ý Lucia về Dunk, không khẳng định Dunk đã mách. SQLite chỉ ra cảnh Checking Out có các nhánh BIL_MOTEL_CHASECONV và ALT trùng lời lẫn người nói; chưa đủ bằng chứng chọn câu Dunk giữa 705:0x29D9054E/0xBB064EF0. 00:45 chọn đúng câu có vế Pull over up there, không chọn bản ghi ngắn.

## V4 00305–00307: Jack of Hearts, Bayside và chỗ ở
- 00305/00:58: Dre'Quan mời đến văn phòng ở Jack of Hearts, Crosstown. 03:46 Stranger gọi Dre và nhắc Dimez; SQLite gắn Wax nhưng không đổi nhãn hiển thị. 06:10 Sam the Bookie hỏi móc là có tưởng mình ngây ngô không; DJ TipDollaz nói đồng thời về bài mới, không phải cùng chủ đề.
- 00306/01:22 Dre'Quan chỉ nơi ở bên kia ranh giới, phía Bayside. 03:22 Lucia hỏi Jason liệu ở VC có yên và có bị theo tới không; câu hỏi không biến thành kết luận an toàn.
- 00307/02:34 Lucia nhắc không thể trông cậy hết vào ổ cứng, chưa biết khi nào ra tiền. 05:22 nhận xét thành phố khắc nghiệt nếu không tự giành phần, nhất là lúc cháy túi. 05:46 là thông báo tin của Lucia, không phải lời đang nói.

## V4 00310 và 00313: cuộc gọi sau khi dọn chỗ ở, hai người lạ tại Bayside
- 00310/00:34–00:54: Lucia và Jason gọi nhau ở phòng tập, nói về D và việc lo ổn chỗ ở trước khi nhận việc khác. Sáu câu cùng nhóm hội thoại FLOW_S000_CH3LUCIA dù nằm ở nhiều patch (865–871); dùng anh–em trong hai câu đã sửa, không gán diễn biến này cho các biến thể chào tương tự. “Yes, ma'am” là cách đáp riêng của đoạn.
- 00313/02:56–03:25: hai lượt cùng mang nhãn Stranger, dữ liệu gắn Jaylah hỏi chuyện đi cùng nhóm Frank và Marv đáp rồi nhận xét Clint. “304” là số phòng nói tới trong mạch này. Giữ giọng giễu của Marv; lời kể về Clint không phải diễn biến đã được độc lập xác nhận.

## V4 00321–00322: hồi thoại ở Bayside và nhãn luật sư đổi khi tương tác
- 00321/00:49–01:03: câu gọi Jaylah và đuôi câu felony/couch nối với lời Marv ở 00313/02:58; giữ Kitty Litter là tên được nói trong cảnh. Jason nối lại chuyện với Lucia ở 04:34 rồi nhắc khoản để dành cho Tommy ở 04:45; câu “what was I saying?” thuộc bản ghi dùng chung nên lược đại từ thay vì áp “anh” toàn bộ.
- 00322/00:34–02:00: mở đầu hiện Dumpster Man, sau khi bắt chuyện hiện Dumpster Lawyer. Cùng mã giọng REA, vẫn giữ hai nhãn đúng từng cue. Ông tự xưng luật sư, nói về thông tin mật và một công tố viên ở Las Venturas. Đó là lời nhân vật, không xác nhận những điều ông kể. 01:14–01:19 lặp hình ảnh táo thối; “from here on out” chỉ từ giờ trở đi.

## V4 00333: đòi bồi thường và lời mời kiểm tra
- 03:22 tag Local nói mình có thể được bồi thường nhiều tiền; đó là suy đoán của người nói. 04:34 hiện Burned Man, cùng mã giọng, và nhờ người chơi làm chứng; “could be dead” là kết cục giả định đã có thể xảy ra. 05:22 Emergency Responder xuất hiện như lượt riêng, mời kiểm tra. Không gộp người ứng cứu vào lời mặc cả.

## V4 00343–00347: phòng thu, chỗ ở và tiệm đồ cổ
- 00343/04:10 Dre'Quan nói bản thu cần chạm đến người nghe. 00344/00:10–00:58 Jason cảm ơn vì chỗ ở, Boobie kể việc club chi cho phòng thu; đây là lời Boobie. 03:46 Jason rủ Dre'Quan ghé chơi; dùng xưng hô quen theo đoạn, không áp cho Tyrone.
- 00346/01:22 tiền thiếu/tiền giả là câu hỏi giả định; ví von giấy vệ sinh màu xanh không khẳng định đó là thứ đang có. 05:46 Jason gọi Cal; không gán lời bực ở dòng mờ cho Jason. 06:10 Lucia lo lộ vỏ bọc.
- 00347/01:22 Jason nói lẩn ngay trước mắt, không cần “đám đông”; anh đang trấn an Lucia, không chứng minh họ an toàn. 04:34 Lucia gọi Jay và nói không tới tiệm đồ cổ một mình. 05:22 cô dự tính giá tượng đồng, giữ đúng đơn vị tiền và “có khi” trong câu kết.

## V4 00348–00351: Capri, Halifax và chiếc đồng hồ
- 00348/02:34–02:58: Lucia đoán tượng lấy từ mộ và bị nguyền; Jason đùa bán nó để ít ra còn có tiền. Không biến điều họ đoán thành nguồn gốc chính thức.
- 00348/04:10 và 05:22: Halifax/Lucia nói dòng sáng; đáp mờ lần lượt là lời khác. 00349/00:21 Lucia gọi Benedict Halifax, 00:53 Halifax nêu Crowex Chronograph 1972. 00350/00:10 ông chưa xác nhận tượng thật, nói có thể làm giả rất khéo. SQLite tóm cảnh ở final:898:19020 phân biệt chủ tiệm Evelyn với Halifax.
- 00351/02:58 Lucia nhắc máy đọc thẻ, một nhận xét về cửa hàng. 06:10 Jason trêu kiểu hội viên country club giàu có; không phải rủ về đồng quê.

## V4 00356–00365: đổi diện mạo, cuộc gọi về bảo hiểm và graffiti
- 00356/04:28–04:34 nhiều lượt cùng nhãn Kolt & Associates, không suy một người. 05:40–05:46 Jason báo người đang tới chứ không tả việc đã xong. 00358/00:13 đề nghị đổi diện mạo chỉ khi ở lại khu vực.
- 00361/04:58 Lucia thắc mắc về bảo hiểm. Hai key 0xE3FE73C3 và 0x9F8769B0 giống câu, giọng và người nghe nhưng thuộc FLOW_S000_SPAM_CALL và PTFR_CHAT_SPAM_CALL; giữ chờ xác minh nhánh.
- 00364/00:29–00:37 Lucia kể chuyện từng vẽ graffiti cho Jason; chỉ áp xưng hô theo mạch PTFR_LMK_STKYRD_WALLS. 01:01 Dynamix Fitness là tên phòng tập, không nhập vào đoạn thoại.

## V4 00367–00369: cuộc gọi ở căn hộ và mạch người đi đường
- 00367/00:58 Jason gọi Lu và đùa; 02:10–03:22 Lucia hỏi làm gì cùng nhau, Jason hẹn gặp dưới nhà. Lời Stranger về Frank chồng ở 03:22, còn lời kể 03:46–04:34 nối mạch Marv/Jaylah (00313/00321), không liên quan cuộc gọi. 04:58 điện thoại hiện Brian, lời của Locals là cue riêng.
- 00369/01:46 Lucia nói muốn có một hòn đảo sang trọng với Jason đang đi cùng; chỉ là ước muốn. 04:34 đề nghị thử gọi vẫn có hai bản ghi cùng lời; không suy người được gọi chỉ dựa tên nhân vật ở các mốc khác.

## V4 00377–00380: mẹ Lucia và người biểu tình
- 00377/03:18–03:46: Lucia định liên lạc lại sau khi mẹ nhắn hẹn uống cà phê. “She” trong chuyện gọi cảnh sát và “her” trong câu Jason hỏi bị theo dõi đều chỉ mẹ Lucia. Hai ý là lo lắng/giả định, không phải sự kiện đã xảy ra.
- 00379–00380/00:10 và 00:34: nhóm biểu tình trước thùng xe gọi một con gấu là “chị gấu phương Bắc”; SQLite story000:714 xác nhận liên hệ bear/sister. Giữ hai lượt nói riêng, không nhầm với quan hệ chị em của nhân vật.
- 00380/03:22: Dre'Quan nói sẽ ra mắt EP trong cuộc gọi. Menu radio và ghi chú Catch Up With Ma là nguồn khác.

## V4 00381–00385: Tyrone, Charles và Jack of Hearts
- 00381/01:46 Dook đáp “nhầm cửa” ở cue riêng, không gán cho Jason chỉ vì cùng chữ trong bản ghi ghép. 02:34 Kitty Litter là tên được Jason nói trong mạch với Tyrone. 03:22 lời Hairdresser có thể dùng “swimming” ẩn dụ, chưa đủ căn cứ ép một nghĩa.
- 00382/00:34–02:10 Jason tìm Charles, Tyrone nhắc tiệm đồ cũ qua điện thoại. 00383/00:58–01:22 có nhiều bản ghi cùng chữ với giọng Jason/Tyrone; giữ phân biệt cuộc gọi này và thông báo chữ sau đó.
- 00384/04:34 Dre'Quan ví vũ công với A&R (tìm tài năng); Boobie chen lời khác. Tip Dollaz là nhãn nhìn thấy, không chỉnh tên gốc từ clip khác. 00385/00:34 Boobie kể về William “Ducky” Brown và 02:34 nói dự định ghé Big Mike; không biến lời dự định thành giao dịch đã xong.

## V4 00386–00395: Yasmani, vòng đua và Skinny
- 00386/02:34–02:58 Boobie đưa Jason tới Tropik Haze và trêu Jay-son. 00387/05:46–06:10 Yasmani nói với Lucia và nhắc các món không trưng bày; lời khác chen vào và có nhiều key Yasmani trùng chữ, tránh chốt nhánh.
- 00388–00392 các lượt đua có Yago, Manuel, Marta “Bebé”, Benicio “BB” và Guardia Brother. Không nối các khung có mức tiến độ quay về 0 thành cùng một lượt. 00392/04:58 Thanks, man ở dòng mờ, không phải Yago.
- 00393/02:10–04:58 mạch furry trong game dùng từ nói về thú cưng theo kiểu châm biếm. Fox nói luật mới, không xác nhận quy định có thật bên ngoài game. 00394/02:07–02:10 he chỉ Shadow theo câu hỏi Chase, còn 03:46–03:50 she chỉ Skinny; 04:00 Chase gọi thẳng biệt danh. Chỉ sửa 940:0x23461D22 đã thấy biến thể nữ, giữ các bản khác chờ kiểm. 00395/00:58 Spirit nói xe chắc còn nguyên như lúc để lại.

## V4 00401 và 00404: lo cho con và nhắc lại chuyện gặp mẹ
- 00401/02:34 Lucia nói mỉa việc Jason tự bảo đang làm sạch đường phố; anh đáp ở 02:58 rằng loại hàng anh đang nói khác thứ trước. Đây là lời nhân vật trong game. 04:10 Lucia nhắc điều kiện lo được cho con và thoát chuyện cũ, chưa nói điều đó đã xong.
- 00404/01:22–01:46 Lucia nhắc Yasmani; Jason chỉ đoán ông ấy định nhờ gì. 04:58 Lucia nhớ lần mẹ cô nhìn thấy Jason đang đợi bên mô tô; giữ đúng mẹ của Lucia và lời nói hồi tưởng, không lẫn với cuộc gọi hiện tại.

## V4 00406–00410: Mia, khách xem nhà và cuộc gọi Lorena
- 00406/03:14–03:46 Mia khoe vụ bán nhà, rủ Lucia xem buổi mở cửa và muốn giúp con có chỗ đứng. Không hiểu “set you up” là mai mối. 06:10 Caminos Associates là ý tưởng hai mẹ con của Mia.
- 00408/00:10 Caller báo Lucia vắng buổi lao động; chưa xác minh danh tính người gọi. 00409/00:13–01:01 Mia muốn về văn phòng vì có khách, Lucia nhắc M7 và cấm mẹ quay lại căn nhà; việc Gary cố ý là suy đoán của Mia. Các biến thể cùng lời giữ chờ.
- 00410/00:25–00:34 Mia tìm đồ trang điểm và nói mẹ có; Not on me ở dòng mờ là lượt khác. 01:46 Lorena không đưa Tomás ra nghe máy vì bọn trẻ đang ở với Diego; không dịch như Lorena chỉ nói ‘tôi không tiện’ và không gộp với tin nhắn sau đó.

## V4 00413–00417: chuyện Lucia kể về mẹ
- 00413/04:46–05:10: mạch PTFR_CHAT_MIA_POST. Lucia nói mình có thể đã bảo mẹ là Jason không muốn có con rồi lại nói đã gọi anh. Giữ “hình như/có khi” của lời kể; đây không phải ý Jason tự xác nhận. “She” nối về mẹ Lucia.
- 00413/01:22–01:27 Stranger tìm thấy đồ và phàn nàn màn hình nứt. 00415/04:10 Stranger tự xưng Caden O, đó là thông tin trong lời thoại, không ghi đè Tagname_EN hiển thị. 00417/01:22 “out for a minute” nghĩa là ở ngoài khá lâu, không phải đúng một phút.

## V4 00427–00447: Tatánka, chỉ số và mối nghi về ổ cứng
- 00427/02:58 Yasmani nhận dây chuyền Tatánka và nói xen Tây Ban Nha, không dùng bản ghi Vaquero; 00438/00:37 ông lại xác nhận đây là dây chuyền. Hai dòng là lời ông, không suy danh tính Clerk.
- 00439/03:22 Lucia nhận xét với Jason về người có trang Peekhole; khoản tiền chỉ là suy đoán. 00444/00:05 cô nhắc Jason dùng đồ bổ trợ trước tập, không chỉ loại cụ thể.
- 00445/00:34–02:34 ở tab Gangs, Operation Goods Stolen là **giá trị** hiện bằng tiền theo băng nhóm; không phải nút hành động. Đã sửa 504:0xF698283F.
- 00447/03:22 Lucia nhắc chuẩn bị bữa tối với Brian/Lori. 04:34–04:58 cô nghi dữ liệu trong ổ cứng chứa chuyện khuất tất; Jason đưa giả thuyết về tiền, chưa biết chắc. 05:46 thấy hai Stranger: mạch Marv nói về Clint và Jaylah đáp “Mm-hmm. If you say so,” nay đã khóa 728:0xB529A811.

## V4 00453–00462: radio khi đua và phản ứng vượt hạng
- 00453/01:46 tag chỉ hiện Marta; các lượt khác hiện Marta “Bebé”. Giữ đúng mỗi nhãn. Mốc Progress quay lại 0 nhiều lần, không xem đây là một vòng đua liền mạch.
- 00457/00:21 hai nhãn cùng hiện: người địa phương nói xen tiếng Tây Ban Nha và Marta “Bebé” đáp ở cue radio. Khóa 1147:0xC0212140 bằng mã giọng đã thấy và ngữ cảnh bị vượt.
- 00458/03:18–03:22 hạng đổi 4/4→3/4 trước khi Lucia reo. 00462/04:04–04:10 hạng đổi 4/4→2/4→1/4 trước About time!. Khớp hai key radio 1146:0x35F7ECCD/0xAED6DE51, không gán các biến thể ambient trùng lời. “Boom baby” là lời reo, không phải tiếng nổ.

### V4 00463–00469: đua xe, chuẩn bị tới nhà hàng và cuộc nói chuyện riêng

- 00463/21–37s, 00464/58s: Marta “Bebé” bình luận ở cuộc đua; lời của Local là lượt riêng. “Thoughts and prayers” là lời mỉa khi đua, không phải lời tưởng niệm.
- 00468/29–35s: Lucia phàn nàn NOOSE được điều ra vì chuyện giao thông; Jason đáp đùa sẽ chuyển lời của cô. Không coi đó là lời hứa thật sẽ liên hệ NOOSE.
- 00468/274–370s → 00469/82–322s: Lucia giục Jason lên đường tới nhà hàng rồi hỏi về người từng ở chung buồng giam với Brian. Họ tiếp tục trò chuyện trước khi thấy nhóm ở quầy bar; tin nhắn Brian trên HUD là nguồn riêng. Tại 00469/298–303s, lời Jason về việc phải dùng súng nằm trong cuộc trao đổi riêng với Lucia, người nhắc anh nói năng có duyên.

### 00470–00474: Brian và Lori ở nhà hàng, Người lạ ở bến hàng

- 00470/5–37s: Lori hỏi cả Jason và Lucia; Brian bảo để họ thở rồi chuyển sang gọi hai Mai Tai. Brian kể chuyện hai vợ chồng đi nghỉ và ví như tuần trăng mật lần hai.
- 00471/10s: Brian tiếc đã không quyết định nghỉ sớm hơn (“pulled the trigger” là thành ngữ). 00471/226s: Brian truyền lời người giao việc, nói người đó chỉ muốn một trong Jason/Lucia làm.
- 00473/274s và 298s: hai câu có giọng Karim theo SQLite nhưng phụ đề hiện Người lạ tại cảnh này. Giữ nhãn hiển thị riêng; không suy tất cả Người lạ cùng danh tính.

### 00475–00479: Cuộc gọi của Lucia, xưng hô và giao diện

- 00475/58–82s: Lucia suy đoán người kia đã thấy cô qua camera hoặc vệ tinh, không xác nhận cách theo dõi. Jason và Lucia nói riêng qua điện thoại: Lucia xưng em, rồi hỏi phần taco mang về; Jason chỉ đề nghị gọi đồ ăn, không nói đổi món.
- 00476–00479: hình xăm, thay đồ, nhãn bài tập Leg Press và thông báo Kenton là giao diện; lời Local ở 00479/130s tách khỏi các thông báo và không có addressee đủ chắc.

### 00480–00484: Kenton qua lời Jason; nhiều giọng cùng nhãn PTT Youngins
- 00480/274s: “Kenton says...” là Jason thuật lại lời Kenton, không phải Kenton đang nói.
- 00481/34s và 250s: Tourist và Staff Member xuất hiện ở hai cảnh khác nhau; nhân viên nói lắp, thuận theo khi bị ép.
- 00483/37s và 00484/10s: PTT Youngins là nhãn nhóm ở nhiều lượt thoại. Các dòng xác minh bằng record riêng và không định danh từng người chỉ từ nhãn chung.

### 00485–00489: Lucia nhại Jason; Jenny và Mitch
- 00486/154–204s: Lucia chọc Jason vì lúc nào cũng diễn vẻ tỉnh bơ. “Cool” là một câu đáp mẫu, không phải chữ “ngầu”; đoạn Lucia nhại “I'm just being normal, Lu” vẫn là lời Lucia. Sửa nhất quán anh–em trong đúng cuộc thoại, không áp dụng toàn bộ.
- 00488/322s và 00489/82s: Jenny gọi tên Mitch ở hai lượt; tại 00489 là phản ứng hoảng, không phải câu chửi Mitch. Câu nhại/thách ở 00488/346s chưa định danh được người nghe.

### 00490–00494: Thẩm phán và các lựa chọn chưa chốt
- 00490/31–42s khớp đúng chuỗi CONV_163_0022: nhận xét của thẩm phán, quyết định giao quyền nuôi cho dì, rồi đề nghị nói chuyện riêng với cô Caminos. Không nhập câu mở đầu của biến thể khác chỉ vì cùng giọng.
- 00493/322s có đồng thời hai tag Local và Locals thuộc hai lượt khác nhau; giữ nguyên nhãn tiếng Anh theo cảnh, không ghi đè bản đã xác minh ở cảnh khác.
- 00494/106–130s Lucia cân nhắc Cuba và một địa điểm khác ven biển châu Âu. “Cold ones” trong lời ngay trước là các địa điểm có khí hậu lạnh, không liên quan đến bia.

### 00495–00499: Đua loại dần ở Hamlet Boone
- 00495/45s và 00497/45s: Luis giải thích cuối mỗi vòng người ở cuối bị loại; “elimination race” là đua loại dần, không phải giải loại trực tiếp theo cặp.
- 00496–00499: Luis dẫn, quảng cáo và bình luận ở nhiều lượt đua khác nhau. Nội dung phần nói về tay đua chỉ là lời bình, không xác nhận điều đã xảy ra. Chỉ giữ ghi chú chuyển ngôn ngữ ở nhịp có trong nguồn; tách HUD vòng/thứ hạng khỏi lời thoại.

### 00500–00514: Luật đua, màn chụp ảnh và cách xưng hô
- 00502/106s xác nhận “Elimination Race” là đua loại dần sau từng vòng. Lời bình ở 00503 chỉ nói lượt đua kế tiếp; “Prepare your insults” là lời trêu của Luis.
- 00505/154s Lucia thuật lại nhận xét của mẹ. 00506 và 00508 tách tag nhóm Kingfishers, lời Jason và các nhãn vật phẩm; không suy mọi câu cảnh đó cùng người nói.
- 00512/178s Yasmani dùng mami; giữ cách gọi của nguyên thoại, không biến thành quan hệ mẹ/con. Chú thích chuyển ngôn ngữ được Việt hóa nhưng giữ nguyên mã ~t~.

### 00515–00524: Jason nói về xe, lời rủ tập, hai lượt của người xem AudaCity
- 00515/154s Jason nói về xe cơ bắp Mỹ và chiếc Rebel, không nói về thể hình. 00518/10s Lucia rủ Jason vào bài tập trong ACGYM; record 650/0xE18FB6A6 khớp cảnh, bản chung 0x93BD76BE trùng âm nhưng chưa đủ để lan tag.
- 00522/82s Spin On This là tên tiệm giặt Jason nhắc trong điện thoại.
- 00524/154–322s quảng cáo AudaCity, người đứng xem, Jason, Papa Audacity và Local là các lượt khác nhau. 178s Bystander chỉ nói phần sáng “I'm in, take my money”; chưa định danh câu chê mờ phía dưới.

### 00525–00529: Cảnh quảng bá, lời ngoài đường và tag đồng thời
- 00525/82s người nói có tag AudaCity Engineer, còn Jason xuất hiện trong tin nhắn HUD. Hai câu Người lạ ở 202/250s không được gộp vào kỹ sư.
- 00526/322s hai câu hoảng hốt có hai tag sáng riêng, Tourists và Locals; không áp dụng quy tắc dòng mờ một cách máy móc khi phụ đề thực sự có hai tag.
- 00529/202s lời Lucia bực vì người kia còn ở đó; dùng mức văng tục của nguồn mà không chuyển thành xúc phạm gia đình.
- Chốt glossary “Elimination Race” là “đua loại dần” theo luật thể hiện ở 00495/45s và 00502/106s. Các nhãn UI cùng thuật ngữ cần rà nhất quán ở lượt đối chiếu tổng thể.

### 00538–00542: Nhãn Noah/Protester và lời giục tiếng Tây Ban Nha
- 00539/32–40s: cùng khẩu hiệu tinh tinh hiện dưới Protester trước, rồi Noah. Đây là bằng chứng đổi nhãn hiển thị, không đủ tự chốt một record trong hai cue trùng, hoặc đặt tag Noah cho mọi Protester.
- 00540/298s Tourist và Stranger có hai tag sáng riêng. 00540/322s và 00541/82s “dale” là từ giục/đệm của Người lạ trong cuộc thoại nối tiếp, không dùng như tên riêng. Giữ dấu chuyển tiếng ở những nhịp nguồn có đánh dấu.

### 00543–00547: Jason–Lucia và cuộc nói chuyện với người đi xe đạp
- 00544/82–106s và 00546/274–322s: Jason nói riêng với Lucia, gọi Lu. Dùng anh–em cho cuộc đối thoại này, kể cả khi họ nhắc lại chuyện cũ; không áp mặc định cho mọi cảnh của hai người.
- 00547/106–226s: người đi xe đạp yêu cầu bên kia nói lời xin lỗi, rồi lên lớp và dọa hội sẽ liên hệ. Tag hiện lần lượt Local và Stranger; không gộp các nhãn hoặc coi lời đe dọa là việc đã xảy ra.

### 00548–00557: Cách gọi bên đường và lời gọi tập ở phòng gym
- 00548/250s mami là cách xưng hô ở lời trêu của Tourists. 00549/298s Douchebag tự khen theo giọng phát triển bản thân; không hiểu là lên hạng. 00554/10s ba lời hiện cùng nhãn Tourists nhưng ba màu và ba record, không gộp người nói.
- 00551/21–29s Lucia nói quá về diễu hành/quà sinh nhật; Jason đáp lại. Không rút ra sự kiện thực tế từ lời nói quá.
- 00557/202s Lucia vào bài tập, bản ACGYM có người nghe Jason theo SQLite; record ambient cùng giọng không mặc định có cùng người nghe.

### 00558–00562: Jason thuật lại lời Brian về Raul
- 00560/226s khớp SFH_CH3_MISC và CONV_557_0111: Lucia hỏi lời Brian nói về Raul; Jason trả lời Brian lâu rồi chưa gặp Raul, không phải Jason lâu rồi chưa gặp. 154s lời trước đó hiện Stranger dù SQLite ghi giọng Marv.
- 00561/346s có chữ VOLUME/CHANNELS khi nghe lời dẫn quảng cáo TV; không gán câu phát trên TV cho nhân vật trong căn hộ.

### 00563–00567: HUD tập luyện và các lượt thoại đồng thời
- 00563–00564: vòng quay là lớp phủ stream, tách khỏi UI game. Kettlebell Swings (16kg) là vung tạ chuông, Lat Pulldowns là kéo xô; giữ số và đơn vị khi rà các bản UI.
- 00567/82s: Jason và Lucia cùng có tag riêng trên hai dòng, không áp quy tắc dòng mờ khi nhãn Lucia thực sự hiển thị. Kitty Litter là tên riêng ngữ cảnh này, không dịch thành cát vệ sinh mèo.

### 00568–00571: Kyle, Đặc vụ và lời phỏng đoán về Mutandis
- 00570 McKittrick Farm: Agent gọi tên Kyle ở 58s, Kyle nói ở 154s. Nhãn Talk to Kyle là mục tiêu HUD, không gán cho câu của đặc vụ.
- 00571/226s: hội thoại CONV_515_0106 cho thấy Kyle là người Jason nói Mutandis có thể tiếp tục truy tìm; đó vẫn là phỏng đoán trong lời thoại với Lucia.

### 00572–00579: Nhãn nhóm và chuyển ngôn ngữ
- 00572/10s Kolt & Associates là tên nhóm, không dịch thành tên người. 00574 và 00576 phô ra các nhãn Cops, Cop, Workers và Lucia theo từng lượt riêng.
- 00578/298s và 00579/82s Criminal có chú thích tiếng Tây Ban Nha. 00579/82s Jason có tag riêng trên dòng kia; hai tag sáng là hai lượt, không gán chung.

### 00580–00582: Cha của Jason, và Clerk/Yago có lượt riêng
- 00580/202–226s khớp CONV_515_0084. Jason kể với Lucia về cha Jack Duval (Jackie), không phải chú Sean. Người cha cố dựng vẻ hòa thuận; Jason nói anh đã vui thật trước khi tình hình xấu đi.
- 00581/34s ba tag sáng ở cùng khung là ba lượt riêng của Guardia Brothers, Lucia và Jason.
- 00582/321–323s Clerk nói sẽ kiểm tra rồi Jason đáp cảm ơn với tag sáng riêng. CONV_228_0120 xác nhận bản tách 813:0x105DBE16 và 813:0xFB17938A, không gán vào bản gộp 813:0xBA702A1E. 346s Yago nói riêng.

### 00583–00586: Yago và giọng trêu trong cuộc đua
- 00583/58s Jason đùa sẽ tính phí truyền nghề. 274s cuộc thoại 396 làm rõ hai người là anh em Yago, và Guardia Brothers là nhóm họ từng thuộc về, không phải họ gia đình.
- 00584/250s Affiliate và Santiago là hai tag sáng riêng; bằng chứng của câu Santiago “Ooh, I'm too nice!” nằm tại đây. 00585–00586 có nhiều lượt chạy lại, không ghép các thông số HUD thành một cuộc đua duy nhất.
- 00586/106s “Señor Chauffeur” là cách Manuel gọi mỉa đối thủ. 250s Yago reo “Yes, baby!”, không có người được gọi là cưng.

### 00587–00590: Lời reo và lời kể sau đua
- 00587/34s Jason nói “Boom” như tiếng reo đắc ý, không phải tiếng nổ. Lượt đua được chơi lại nên thanh tiến độ không tăng xuyên video.
- 00588/82s Yago kể chuyện của mình trong quá khứ; 322s “smoked” là cho đối thủ hít khói trong cuộc đua, còn 346s Jason muốn Yago bớt làm quá chứ không nhắc giảm tốc xe.

### 00591–00594: Nhãn không tiết lộ danh tính và lời khen tay lái
- 00591–00592: Yago và Santiago xuất hiện trong tin nhắn. 00592/298s “You lyin'!” hiện Stranger dù SQLite gắn giọng Jaylah; không đưa tên thật vào nhãn hiển thị.
- 00593 cuối clip có lời rủ đua và chỉ dẫn HUD. 00594/34s lời Local nối sau đó khen ngạc nhiên về tay lái, không nói về địa vị, vật sở hữu hay tiền.

### 00595–00599: Randy nói tách nhịp, các vai ở câu lạc bộ
- 00598/178–183s Randy nói “I talk more about / supply and demand” theo hai cue nối; Lucia đáp ở 181s, Randy nói tiếng Nga sau đó. Không gộp cue và không gán câu tiếng Nga cho Lucia.
- 00599/250–322s dòng mờ nằm dưới Bartender, Bae-Luxe và Pooch không mặc định cùng người. Câu hỏi “Pooch, is that you?” không gán cho Pooch chỉ vì tag trên là Pooch. Dre'Quan ở 346s có nhãn nổi riêng.

### 00600–00604: Real Dimez, Jacki–Kamal và tag Kỹ sư AudaCity
- 00600–00601: Levi/Bae-Luxe/DWNPLY được phân biệt; không gán câu mờ cho tag sáng. Các câu có nốt nhạc là biểu diễn. Lucia hỏi về bài hát chung rồi bao ăn ở Peewees, không nói bằng giọng đối đầu với cả nhóm.
- 00602/202s Jacki chất vấn Kamal; Kamal đáp dỗ dành bằng cách gọi thân mật, nên không dùng cùng ngôi với lời Jacki. 274s Jason thuật lại lời Lu về Roxy.
- 00604/250–274s record tự xưng Papa Audacity xuất hiện dưới tag AudaCity Engineer. Ghi cả bằng chứng hiển thị và dữ liệu giọng, không suy mọi cue của Kỹ sư là Papa.

### 00605–00614: Lời đùa và thứ hạng trong các lượt đua
- 00607–00614 có nhiều lượt đua; phần trăm HUD quay về đầu là lượt khác. Không ghép các lời rải rác thành một đoạn thoại.
- 00609/34s Yago nói về bàn đạp bên phải, không bảo dùng chân phải. 00614/37s Santiago chọc người dẫn trước, 'up there' nói về thứ hạng. Nhãn Ricky “Big Rick” ở 00611/298s là lời chế giễu, không có bà của ai được xác nhận đang cầm lái.

### Bổ sung 00001: Cảnh mở đầu, Tomás và chuyển sang Gone Fishing
- Anh đã bổ sung clip còn thiếu. Khung 298s là lời của Quản lý ngay sau khi trước đó có người báo về em bé; “it” chỉ đứa bé, không phải một món đồ. Không xác nhận người quản lý nói với giới tính nào.
- 322–346s Lucia hỏi có được đón Tomás về nếu được thả có giám sát; Stefanie tách quyền nuôi con khỏi việc thả và đọc địa chỉ của cha đứa bé. Đó là câu hỏi về quyền nuôi, không phải thông báo đã được trả con.
- Cảnh tiếp theo có Cal và Donnie; giữ biệt danh vô tuyến Manatee One/Flamingo Six là lời thoại có tag, tách khỏi nhắc nhiệm vụ trên HUD.

### 00615–00622: Lời cổ vũ, thứ hạng tức thời và điện thoại Randy
- 00618/21s Yago cổ vũ Jason thắng cuộc, thành ngữ “kick some ass” không có hành vi đá người.
- 00620/5s HUD đang ở 55% và 6/6, nên Lucia nói ‘đang đứng bét’ chứ không chốt là ‘về bét’. Lưu bài học phân biệt thứ hạng đang chạy với kết quả cuối.
- 00622/298–322s Randy gọi Lucia; không nhập vào lời người ở cửa hàng trước đó. Phần nhãn vật phẩm là HUD.

### V4 00630–00639: đoạn đường, cảnh địa phương và Guardia Brothers
- 00631/34–58s: Lucia hỏi nơi định bán; Thief đáp không biết thêm gì. 00633/274s là tin nhắn của Jason về một địa điểm gần Blood Center, không phải phụ đề thoại.
- 00635/154s và 00638/226s: hai tag sáng khác nhau xuất hiện đồng thời. Đây là hai lượt khác người, không áp quy tắc dòng mờ cho hai tag sáng.
- 00636/250s: Local nói ‘Be my guest’ khi thách đối phương đánh, không phải lời mời lịch sự. 00637/10s: ‘my wheels’ là xe của Jason.
- 00638/346s và 00639/10s: Guardia Brothers là nhãn nhóm. Câu Victim ở 00639/34s có hai hồ sơ cùng thoại và cùng voice, chưa đủ cơ sở xác nhận biến thể.

### V4 00640–00649: nhãn Caden O, Jason/Lucia và lời ngoài cuộc gọi
- 00641/130s hiển thị Stranger mặc dù hồ sơ 0x0D967F02 dẫn sang lời tự xưng Caden O; 202s cuộc kêu cứu hiện Caden O. Nhãn hiển thị không phải danh tính cố định.
- 00643/34s Lucia nói với Jason về giới hạn với người thứ ba. 00643/130s và 00644/34s có phản hồi mờ: không tự gán cho người có tag dòng sáng.
- 00645/82s Raul gọi Lucia là ‘mamita’ trong lời chào, không nói về quan hệ gia đình. Cảnh 178s Jason chưa muốn giữ ổ cứng lâu, nhưng cũng chưa quyết định nói cho người kia.
- 00646/82s lời Jason kết thúc cuộc gọi đồng thời với lời chê lái xe từ Locals là hai dòng độc lập. 00648–00649: phần trăm và thứ hạng là trạng thái từng thời điểm, không ghi thành kết quả.

### V4 00650–00659: thoại đua và thứ hạng tạm
- 00653/154s Ricky ‘Big Rick’ dùng ‘twelve’ để chỉ cảnh sát, không phải số mười hai. 250s Cop là lượt thoại độc lập.
- 00654/29s Jason tự đắc giữa cuộc đua; nhóm câu lân cận trong bảng story000:1198 cùng nói về đua xe, khác bản ghi trùng chữ trong nhóm thoại chung. Cùng nguyên tắc dùng cho 00659/226s và 298s.
- 00655/274s ‘up there’ là ở hạng trước, không phải vị trí cao. Bản dịch hiện tại đã thể hiện được ý này.
- 00657/274s Marta ‘Bebé’; 00658/13s Ricky ‘Big Rick’; 00659/10s Santiago; 00659/202s Driver là các lượt riêng, không gán chung cho người đua đang được điều khiển.

### V4 00660–00674: đua, thủy cung và AudaCity
- 00660/5s Workers và Cop cùng hiện, 21s Cops là một nhãn khác. 00664/82s xác nhận lại lời châm chọc của Marta ‘Bebé’.
- 00665/21s và 00666/178s Santiago khích đối thủ. 00668/154s Benicio ‘BB’ bỏ dở câu, 298s Ricky ‘Big Rick’ nói riêng. Chỉ dùng các mốc % và /6, /8 để phân biệt trạng thái và lượt đua, không coi là kết quả.
- 00670/202–226s Lucia mỉa khi nói qua điện thoại. 00670/322–346s lời kêu gọi của Protester ở thủy cung. 00671/154s lời Jason là giả định về một hòn đảo, không phải quyết định đã chốt.
- 00673/58–274s ‘Wait your turn’ và ‘Take your shot’ thuộc giao diện bida. 00674/322–346s Lucia nói về việc bị lừa và Papa Audacity chào đón cô; dấu mục tiêu ‘Meet Papa Audacity’ không phải câu của Lucia.

### V4 00675–00679: AudaCity, Randy và cửa hàng
- 00675/322s ‘B-roll’ là cảnh quay chèn. 00676/226s Lucia hỏi mỉa về tiền thật; 298s Papa Audacity muốn duy trì sự chú ý của công chúng; 322s tỷ phú là lời hứa có điều kiện, không phải sự kiện xảy ra.
- 00677/82–130s Randy gọi Lucia và nhắc khu căn hộ Hathaway. Câu trực tiếp của Locals ở 202s không thuộc tin nhắn Papa Audacity cùng hiển thị. ‘Spice’ ở đây là sự ghê gớm/cá tính, không phải cay theo nghĩa vị giác.
- 00678/34–130s là giao diện trang phục; 250–274s là màn điện thoại, không gán tag người nói.

### V4 00680–00694: xe, nhãn động và lời Randy
- 00680/5s Progen/Jason's Emerus là tên xe trên bảng. 00682/34s Jason cảm thán về gia tốc; 178s Randy ví von chiếc Zorrusso về sau xuất hiện trên Snapmatic, chưa nói thương vụ đã xảy ra.
- 00683/250s Rockridge/8th Avenue là nội dung tin nhắn Lucia. 00684/82s phụ đề hiện Stranger dù hồ sơ SQLite ghi Jaylah; giữ hai trường riêng. 00685/202s Jason và Lucia là hai tag sáng cùng lúc.
- 00687/58s Jason gọi Lucia là Lu; 250s Randy nói riêng. 00692/21–29s Randy đón đúng hai người rồi hỏi đùa về tình cảm. 00693/34s ‘Cuban spot’ là quán; 00694/202s Lucia phỏng đoán khi thấy túi, không biết chắc số tiền.

### V4 00695–00704: sinh hoạt ngoài nhiệm vụ và thoại trong quán
- 00696/178s Jason rủ đi tỉa tóc, 370s Local càu nhàu độc lập. 00697/250s Lucia hỏi muốn đi câu ở đâu. 00698/202s Jason rủ xem quanh đó, không phải mục tiêu HUD.
- 00700/58s tag Jason phân biệt được câu giống hệt của Lucia. 106s Randy nói về gạch Vitello khỏi danh sách xe. 00701/226s ‘scrumptious’ là lời khen/trêu về vẻ ngoài.
- 00704/226s DJ gọi Indica lên sân khấu; 322s Dancer lại là người nói riêng. Không đem nhãn Driver từ cảnh ngoài đường 58s sang trong quán.

### V4 00705–00714: quán, tiệm đồ cổ và Halifax
- 00706/202s Dancer và Local hiện hai tag sáng. 00708/58s Drivers mắng vì cách lái; 322s Evelyn Andrews Antiques là địa điểm trên mục tiêu HUD.
- 00709/13s Lucia mới nêu các khả năng. 00710/226s cô hỏi liệu người kia đứng sau việc này, chưa xác nhận. 00711/82s ‘Too many irons in the fire’ là ôm đồm; 154s Halifax nói trước khi Annabelle gọi Benny ở 178s. Không gán câu của Annabelle cho Halifax.
- 00712/322s Tola Bay là địa danh bản đồ; 00713/322s Progen/Jason's Emerus là tên trên bảng xe.

### V4 00715–00719: bộ đồ và nhãn Stranger
- 00715/274s VC Heights Apts là địa điểm; 394s Remove from trunk là thao tác. 00716–00719 Wearing/Not wearing nói món có đang được mặc, khác Owned/Not owned (đã sở hữu hay chưa). Tên hãng Eris, Adorn, Bigness nằm trên tệp hình/mục trang phục, không phải tag thoại.
- 00717/298s và 322s tag trên màn hình đều là Stranger; hồ sơ ứng viên riêng là Marv. Giữ biệt danh/mối quan hệ đã xác minh theo từng câu, không thay hàng loạt nhãn Người lạ.

### V4 00720–00729: đua xe, hồi tưởng và Evelyn
- 00720–00721 Score, Cardio Workout và Reps là UI phòng tập. 00724/154s câu ‘good side’ nằm trong cảnh camera; giữ cách đọc có thể là lời châm biếm về góc quay. 00724/178s hai tag Cop sáng xen lượt, không đủ để coi cùng người.
- 00726/58s Randy chơi chữ Gauntlet Hellfire/hell khi thấy xe; gạch khỏi danh sách là đã có chiếc xe. 00727/202s Lucia nhớ căn nhà chung ở vùng Keys, ‘coffee table’ là bàn trà. 00727/226s Mattia là người được giới thiệu.
- 00728/13s Jason gọi Lu. 00729/130s Evelyn đang nói tới bức tượng theo câu trước trong hồ sơ, nhưng có hai mục nguồn giống hệt; không xuất tag khi chưa khớp. 00729/226s Jason's House là nhãn địa điểm.

### V4 00730–00734: Dorean và đoạn lặn với Todd
- 00730/250s Dorean bất ngờ khi gặp lại Jason. 298–370s là Drunken Man, không dùng lời lảm nhảm để xác nhận danh tính hay tên nhóm. 00731/106s Jason nhắc hàng xóm cũ, 202s Residential House là giao diện.
- 00733/82s hiện Todd, đến 154–178s hiện Sir Todd Bancroft; giữ đúng nhãn từng cue. Cartel Member ở 322s là người khác. 00734/322s và 394s hiển thị La Polilla Negra; giữ tên riêng và không biến ‘loose ends’ thành hành động cụ thể không có trong câu.

### V4 00735–00744: Kenton, Yasmani và khẩu ngữ ngoài đường
- 00735/34s Kenton báo mình bị kẹt khi nước tràn vào, không nói riêng về chân. 00736/37s Kenton lại nói sau khi nổi lên; 00737/58s Jason hỏi thăm anh, khác tin nhắn cho Lu tại 154s.
- 00738/178s nhân viên và Jason có hai tag sáng riêng; 274s ‘heat’ trong câu Lucia là cảnh sát. 00739/202s Yasmani chuyển mã Gracias/tío; không suy rộng đâu là cách xưng hô thường trực.
- 00740/178s khách du lịch trách suýt bị xe tông, không nói đã bị cán. 00743/346s Staff Member nói lương không đáng để ở lại; Locals hiện ở một câu độc lập.

### V4 00745–00764: lượt đi chơi, quầy và Kenton
- 00746/298s Lucia diễn đạt mong họ nhìn thấy, không phải ‘chắc chắn họ thấy’. 00748/154s chưa định danh ‘she’ chỉ từ một câu. 00752/10s Stranger là tag hiển thị của hồ sơ Marv; 82s Papa Audacity là tin nhắn, khác câu Lucia ở 154s.
- 00754/37s Clerk chào khách ở Tropik Haze, không trách khách. 00755/10s Yasmani trấn an. 00757/250–298s hồi tưởng của Lucia và Jason tách theo lượt; cuối cảnh chuyển sang nói đi chơi thảnh thơi.
- 00760/29s ‘I’m down!’ là đồng ý. 00761/322s Kenton nói về lặn tự do. 00762/21s và 00763/34s Vice City Sign xuất hiện trong tin nhắn hoặc điện thoại, không phải tag.

### V4 00765–00784: thuyền, Max Manhours và chuyện làm bố
- 00765/274s Lure Fish là UI; 00767/10s và 226s Kenton’s Sea Enchantress là tên thuyền, không phải thoại Kenton. 00772/10s Cardio Workout +5% là thông báo. 00774/82s Capri Sound là nhãn địa điểm.
- 00778/130–154s Marv theo hồ sơ, Stranger trên màn hình; lời than là nước nóng lúc có lúc không. 00780–00781 Northern Albino Raccoon là nhãn động vật.
- 00782–00783 Max Manhours Bro nhại ngôn ngữ cày cuốc/khởi nghiệp. Giữ điều châm biếm, không đọc các lời khoe thành dữ kiện. 00784/10s Cal trấn an về vai trò làm bố nhưng có hai mục nguồn trùng. 178s Jason nói sẽ cho cậu bé kẹo, chưa làm.

### V4 00785–00799: Evelyn/Halifax, Yasmani và AudaCity
- 00786/21s dòng sáng Evelyn hỏi về tượng Venus; câu đáp mờ cùng record không tự gán cho Evelyn. 00787/58s ‘snake’ là lời khinh miệt về một người, ‘loaded’ là giàu. 00788/21s Jason và Lucia có hai tag sáng riêng; 00789/130s Halifax mắng cả hai.
- 00790/130s lời Staff Member ‘Plastic fantastic’ nằm ở quầy, không phải nút HUD; 346s Locals là cảnh khác. 00793/130s Yasmani gọi Lucia là mima và trêu về cách ăn mặc, không có nghĩa mẹ con.
- 00795/130s AudaCity Engineer nói về hai sự kiện khác nhau; 00796/10s anh nói dân địa phương không quan tâm biển hiệu. Các bản thoại trùng về hai cảnh này còn mở, không gán chung.

### V4 00800–00809: sân mini-golf
- 00800/298s Jason mua hai vé chơi trọn sân. ‘For the whole course’ không phải thuê cả sân. 00801–00806 tee là điểm phát bóng, shot là cú đánh; Golf Ball, Change Stance, Wait for Lucia và Leave space for Lucia to play là lời nhắc giao diện.
- 00807/322s chữ Tây Ban Nha nằm trong giao diện có nút Next Tab, không coi là thoại. 00809/346–370s ‘Part of Ultimate’ thuộc chú thích bộ hình xăm.

### V4 00810–00824: nhãn động, Pineapples và lời giới thiệu Cellerica
- 00813/226s cùng mục 0xFC35B7C6 hiện Driver trong cảnh này, trong khi tag đã xuất là Tourist. Ghi cả hai nhãn trong bằng chứng, không ghi đè. 00815/106s Pineapples là cách gọi dùng khi Raul nói với Lucia; chưa diễn giải thêm. 00816/82s Guardia Brother số ít, 274s Guardia Brothers số nhiều.
- 00817/106s ‘Thanks’ mờ không phải tự động của Jason; 322s cũng giữ quy tắc tương tự cho lời đáp bên dưới Raul. 00818/58s Lucia nhắc Karim qua tin nhắn, không đổi tag. 00819/202s Lucia kết thúc cuộc gọi với Roxy.
- 00822/34s Bailey là ‘Pillar’ của Andy, vai trò cố vấn trong cách gọi của cô. 00823/34s ‘skim’ chỉ đọc lướt cuốn sách. 00823/202s và 00824/21s ‘whale’ chỉ nhà đầu tư lớn; ‘silent’ là kín tiếng, không khẳng định đầu tư phi pháp.

### V4 00825–00839: cá voi, lời chứng và Yago
- 00825–00828 các dự đoán của Papa Audacity là quảng bá. Lucia ở 00828/274s dùng ‘cá voi’ để trêu về nhà đầu tư trên du thuyền. 00829/130s Guardia Brothers xin một ngày bằng tiếng Tây Ban Nha.
- 00831/178s Tourist đề nghị làm chứng, Cop đáp riêng. 346s Hostage nói hoảng, câu Jason có tag sáng khác. 00834/298s Lucia nhấn ‘Mine?’ để phản bác, chưa chốt biến thể.
- 00836/322s ‘this baby’ chỉ chiếc xe. 370s ‘wrong turn’ là lối rẽ đời người; 00837/154s Manuel báo Yago đến. 00838/106s Yago nói không đành gài Jason, 154s mới mong được tha thứ; cách nhận tin nhắn ở 250–298s thuộc lớp UI.

### V4 00840–00859: quảng bá, Valentina và kho thuê
- 00840/370s Jason bàn đường giá coin; 00841/298s Lucia nói có lẽ không chuyển đến AudaCity. 00843/34s nhãn Voicemail là lời ghi âm quảng bá; 250s Jason gọi Lucia ‘mami’ thân mật.
- 00845/10–34s Lucia và Cal qua điện thoại; 00849/250s Jason nêu giả định về Tommy, không phải đã quyết. 298s Valentina tự giới thiệu và 370s Lucia chọc Jason bằng họ tên đầy đủ.
- 00850/322s tái xác nhận nhãn Stranger ở lời than nước nóng. 00853/34s lời mờ sau Jason không do tag xác định; 82s ba dòng sáng tách cue. 00854/29s Big House Storage là tên chỗ cho thuê từng ô kho, không phải cả nhà kho.

### V4 00860–00869: biệt danh, lời đề nghị và nhãn Marv
- 00861/298–322s Yasmani dùng ‘papo’ và ‘Perfecto’. ‘papo’ không tự chứng minh quan hệ gia đình; các bản ghi gần/trùng đang chờ. 00862/202s Lucia hỏi Yasmani có đáng tin không, chưa xác nhận.
- 00863/154s ‘get some ink together’ là rủ đi xăm cùng nhau. 00866/130s và 154s tag Marv thay vì Stranger đã thấy ở 00778/130s và 00717/298s, giữ chứng cứ hai cách hiển thị. 00869/322s Leg Extensions là bài duỗi gối trong UI.

### V4 00870–00884: tập luyện, đối đáp và đua xe
- 00870/154s Y Relax Spa là tên địa điểm. 00871/58s Lucia nói đùa trực tiếp với Jason; ‘Excuse me?’ thể hiện sửng sốt, không xin lỗi. 00872–00875 điểm và đồng hồ thuộc từng lần thử, không tính gộp.
- 00877/82s hiện Colby dạng ngắn, 322s Colby Carter dạng đầy đủ. ‘Don't doubt me’ là không nên coi thường khả năng đua, tái xác nhận 00881/10s. 00878/106s Silas Price ‘LFG’ là hô hào. 00883/34s và 202s Colby hô vượt lên trong cuộc đua; mốc phần trăm và hạng chỉ là tức thời.

### V4 00885–00894: Silas, tên loài và Killtelligence
- 00887/178s ‘chicken dinner’ là tiếng lóng đùa về thắng cuộc. 00888/13s Silas chọc đối thủ; 00889/58s thách tới đích, sau đó chuyển cảnh quán.
- 00891/5s Whitetail Buck và 00892/226s Whitetail Doe là hai nhãn động vật đực/cái. 00893/58–130s Jason hỏi Bret về Killtelligence và KillRX; giữ tên, không diễn giải thành khuyến nghị. 00894/82s Tourist nhớ sai câu vần, câu tiếp theo xác nhận không đúng.

### V4 00895–00903: trấn an, khu bảo tồn, Bret và gara
- 00895/130–202s: Jason trấn an Lu; Andy nói mỉa về người đẹp trai chưa nghề nghiệp ổn định. Những câu mẫu lặp ở các bản ghi riêng cùng bảng 318; không nối thành chuỗi thời gian hay sửa nhầm biến thể.
- 00896–00898: Các tên loài và Kalaga National Park thuộc HUD/bản đồ, không phải lời thoại.
- 00899/172–173s: Bret Vogel bảo mang đồ tới kho lạnh; tag nhìn thấy khớp 790/0xE30A18D4 (story000:357:420), giữ nghĩa đã dịch.
- 00900–00903: gara và di chuyển ban đêm. Âm quảng cáo do ASR gợi được để riêng, không gán cho người đang cầm lái.

### V4 00904–00908: đêm, tin nhắn và Local
- 00906/10–106s: Jason hiện trong thông báo, tách khỏi phụ đề thoại. 346s là nhãn Local (patch 191/0x80CBFB94); người này bực vì bị câu giờ. Không gán thân phận hoặc dùng nhãn đó cho các cảnh tương tự.
- 00907–00908: Junkyard T-Rex và phần trăm/thứ hạng đua là HUD. Không quy tiếng bình luận stream cho người lái.

### V4 00909–00913: Colby Carter và Silas ở đường đua
- 00909/29s: nhãn đầy đủ Colby Carter theo cue chế giễu giữa cuộc đua. Patch 1145/0x26D7AD68 bỏ cách dịch từng chữ ‘hóc cặp dái’, thay bằng câu chửi tự nhiên cùng mức tục.
- 00910/10s: nhãn Silas ở câu chào “Hey! Nice to see ya!” (patch 654/0x706870C3); chào thân thiện, không phải lời khiêu khích. Nhãn và giọng hai cue không áp dụng ra ngoài cảnh.

### V4 00914–00918: câu trêu khi vượt và Locals
- 00914/10s, 178s: Silas Price nói ‘Later!’ trong cuộc đua. Bản ghi 1145/0x8BB18CC3 có key overtaking và khớp actor với cue 00910; dịch ‘Gặp sau nhé!’ như lời trêu khi bỏ xa, tách khỏi lời chào gặp mặt ở 00910.
- 00917/13s: Locals là nhãn động khi xe đi ngang; chưa phân được hai bản ghi ambient trùng English nên giữ bản dịch và tag hiện hành, không đẩy thay đổi hàng loạt.

### V4 00919–00923: Bret gọi Duval
- 00923/38–41s: Bret Vogel gọi Duval khi nhân vật vào khu chế biến, rồi nhắc mang đồ vào kho lạnh. Tag xuất ở patch 789/0x21B40B0D, tái xác minh cue patch 790/0xE30A18D4 của 00899. ‘Duval’ là người được gọi trong cue này; không dùng cảnh này để cố định nhãn động hoặc xưng hô ngoài cảnh.

### V4 00924–00928: truyền thông TMi, giày DWNPLY và chặng Jason–Dre’Quan
- 00924/130–178s: Vypertec và DWNPLY trên đoạn TMi; dòng mờ ‘The Rage God!’ không mặc định do DWNPLY nói. 250–346s là cảnh sau, Dre’Quan và Jason bàn chuyện đôi giày, xe và video; không nhập với tiếng chương trình.
- 00925–00926: Local trong cửa hàng gắn từng cue; hai dòng sáng Local ở 00925/346s có hai lượt đối đáp. ERIS và các lựa chọn đồ là giao diện. ‘Reps’ chỉ giày nhái.
- 00927/154s: DWNPLY nêu ví dụ lời nhắn để ký lên đôi giày. ‘Stay in school’ là ‘đừng bỏ học’, không phải chỉ nhắc đi học đủ buổi. 298s Cash City Gang là nhãn hiển thị, không xác định danh tính cá nhân.
- 00928/34–130s: Dre’Quan nói về Speedshop, và DWNPLY xen lời; tách theo tag. 178–226s là điện thoại, không gán thông tin màn hình cho người đang nói.

### V4 00929–00933: hai tiếng trong xe, Randy và Lucia
- 00929/298s: Tourists hoảng hốt và Jason lên tiếng riêng. Hai tag sáng cùng lúc, không phải dòng mờ của một người.
- 00930/154s: Randy đánh dấu Dubsta đã xong rồi chê tên đó. Patch 793/0x8B024C95 chỉnh trạng thái hoàn tất và đối tượng bị chê.
- 00931/154s: Lucia gọi về két sắt, bản ghi có lời đệm ’Ey! (patch 1033), không lẫn bản 1041. 00932/178s hai người cùng nhãn Stranger không mặc định là một giọng.

### V4 00934–00938: đổi xe, PTT Youngins và hai bản ghi Jason/Lucia
- Lucia ở 00934/154s là lời nhận xét trong lúc tùy chỉnh xe, không phải lựa chọn menu; Jason ở 00935/34s nói việc từ thiện và chấm cuộc thi chó. 00935/250s hai cue PTT Youngins trong cửa hàng, chưa tách được biến thể F/G giống chữ.
- 00938/154s Lucia nói về tiền: đúng patch 1017, không truyền tag sang key trùng tiếng Anh của Jason ở patch 993. 202s Locals bực vì bị lợi dụng tính hay chiều người; sửa thành lời dứt khoát, không suy người nghe. 346s Lucia nói đem đồ bán.

### V4 00939–00943: cảnh đường phố và nội dung ngoài GTA
- 00939/82s Local có câu mắng ngắn trùng nhiều bản ghi; 298s Tourist nói câu đùa tăng từ hai lên ba lần (patch 121/0x8687EEF6), không nhập tag với Local.
- 00942–00943: streamer chiếu nội dung về các game khác và trò chuyện với khán giả. Phụ đề tiếng Anh của video lồng, chat và tiếng stream không dùng để ghép thoại GTA hoặc ghi nội dung cốt truyện.

### V4 00944–00948: trở lại gameplay và hội thoại ngắn
- 00944 khoảng 250s mới trở lại GTA; trước đó là chat/video lồng. 00945/106s Marv nói mỉa chỗ này chắp vá và 178s Jaylah lên tiếng riêng, không nhập với menu ngoại hình.
- 00948/10s Yasmani nói trực tiếp với Jason; 250s Lucia nêu Fleeca, Shorefront và Lombank như phỏng đoán, chưa tách được hai key. 322s Vagrant và 346s Staff Member là hai cue khác. Khung 346s xác nhận giao dịch đều dưới 10 nghìn, không phải 50 nghìn.

### V4 00949–00953: Nicole, Raul và ổ cứng
- 00949/178s Staff Member gọi Ricky, cùng lúc Raul có dòng riêng. Nicole Park thuộc cuộc hẹn; các câu văn phòng/hẹn bị trùng variant vẫn chờ. 00950 phân riêng các guard nói tiếng Tây Ban Nha; cuối đoạn Jason chỉ nêu khả năng nhờ Karim, không xác nhận kết quả với ổ cứng.
- 00951/10s Lucia nêu giả thuyết bị gài, không phải tình tiết đã xảy ra. 250s Raul đáp về tài khoản hết tiền của Nicole (patch 691); các đoạn Raul/Nicole được tách theo tag. 00952 chào ở phòng tập; 00953 tiếp cuộc liên lạc của Raul, không lấy HUD làm danh xưng.

### V4 00954–00958: Brian, Pete, các biến thể của cảnh
- 00954/346s Brian nói mỉa, chưa chọn giữa hai bản ghi gần giống. 00955 Brian giới thiệu Pete và nói về tổ chức bí mật theo kiểu gợi hỏi, không khẳng định tên thật.
- 00956/154s Pete reo vì phấn khích; bỏ cách gọi ‘cưng’ vì ‘baby’ là tiếng đệm ở đây (patch 686). 00957/13s là Lucia. Trong 00958/178s Jason sáng tên ở câu đáp, khác biến thể một hàng có phần đáp mờ sau lời Pete. 274s Lucia nói đồ thuộc Brian; câu Felipe 226s còn hai variant.

### V4 00959–00963: thương lượng và cách gọi trong cuộc gọi
- 00959: Raul nói ‘maybe’ với mức phần trăm cho cả hai; các hàng lặp nguồn không chứng minh lời đề nghị đã thành thỏa thuận. 00960/13s là tin Dre’Quan; 37s Lucia dùng ‘papi’ như lời trêu riêng.
- 00961/10 và 58s tách Vagrant khỏi Local; Lucia 202–226s nhắc lại lời người khác về nghỉ hưu, không phải giận dữ đã xác nhận. 00963/250s Criminal là nhãn xuất hiện theo cue, không phải danh tính.

### V4 00964–00968: gara và người bán thanh lý
- 00965/250s là Jason khen chiếc xe; 00966/322s ‘rolling in it’ nói giả định sẽ nhiều tiền hơn, không phải nghĩa lăn bánh dù khung đang có xe.
- 00967/322–346s người bán thanh lý mời và khen, rồi Jason đáp sẽ lấy đồ. Patch 961 bỏ ‘cưng’ thiếu căn cứ và giữ ý khen. Không áp dụng xưng hô người quen cho các chủ quầy khác.

### V4 00969–00973: căn hộ và quà sinh nhật
- 00969/154s Jason gợi ý về căn hộ, không phải ra lệnh; câu Lucia ở 322s chưa phân được variant. Tiếp theo là các cảnh sinh hoạt và cửa hàng đồ, không biến chữ điện thoại/menu thành phụ đề.
- 00973/346s Jason nói với Lucia về chiếc áo sinh nhật đã mất. CONV_515_0154 có các lượt người nói/nghe và nhắc con chung; patch 1097 giữ ngập ngừng và anh–em trong riêng câu này, không gán toàn bộ game.

### V4 00974–00978: salon và cuộc gọi Boobie
- 00975/10s Local nói trễ giờ mài da; 298s Lucia là cue riêng. 00977/250s nhân viên hỏi khách cần gì, bỏ cách gọi ‘đằng ấy’ (patch 335).
- 00978/154–202s nhãn Boobie thuộc người gọi; Dre’Quan được nhắc nhưng không phải người đang nói. ‘Run my damn check’ đòi khoản tiền phải trả, không phải kiểm tra hồ sơ; giữ bản dịch hiện có.

### V4 00979–00983: tên loài và cách Bret gọi Duval
- 00979/106s Piebald Whitetail Buck là nhãn HUD về hươu đuôi trắng đực có đốm lang; các bản dịch đốm lang/đốm loang/loang được ghi để thống nhất khi QA thuật ngữ, không chọn tùy tiện variant.
- 00983/10s Bret Vogel gọi Duval ‘What’s going on, dude?’, khác câu hỏi ‘You all good?’ ở 00923; khớp patch 790/0x909A68D8.

### V4 00987–00991: nhóm Nicole và đoàn quay
- 00988/322s tag Jason chốt bản ghi 696/0x42DEFB4E; bản ghi của Lucia trùng câu không nhận tag. 00989 Karim nói trên cuộc gọi, không nhập với lời Security/Jason ở 298s.
- 00990–00991 Gil, Director, Makeup artist và Sound Operator là các vai riêng. Câu mờ sau lời khen ở 00991/82s không thuộc tag Makeup artist mặc định. ‘Skim the pool’ chỉ vớt rác hồ bơi, không áp nghĩa đọc lướt từ cảnh khác.

### V4 00992–00996: đoàn quay, Nicole và Roxy/Bae-Luxe
- 00992/154s Lucia hỏi người ta đang quay gì, xác nhận nghĩa ‘shooting’ theo cảnh đoàn phim. Các cue sáng Director, Sound Operator và Jason tách riêng. 00993/250s Lucia chê kế hoạch rối tung; Nicole nói về kết cấu, còn mốc thời gian là HUD.
- 00995–00996 Roxy, Dre’Quan, Bae-Luxe, Cash City Gang và DWNPLY không phải cùng giọng dù chat phủ cùng lúc. 00996/178s Bae-Luxe khen Lu; lời kể sau đó được giữ là lời nhân vật, không tự xác nhận diễn biến ngoài cảnh.

### V4 00997–01001: cuộc gọi và Rosebud
- 00999/10s Jason nói với người trong cảnh riêng, 58s Staff Member yêu cầu lùi. 01000/154s Mia và 298s Shayna là cuộc gọi khác nhau; không dùng họa tiết HUD để suy người đối thoại.
- 01000/346s ảnh rõ: ‘bonding batter’ là cách Rosebud gọi hỗn hợp mồi cá nồng. Bản 554 và 804/805 dùng cụm khác nhau, để QA thuật ngữ thống nhất khi đã phân được variant. 01001 Rosebud kể về orca theo niềm tin của cô; Lucia đáp và Security Guard tự nhận ăn chay, tách người nói và mức chắc.

### V4 01002–01006: Rosebud, Shayna và Mia
- 01002–01003 ‘Baby Dodo’ là cách gọi của Rosebud, dùng theo cảnh. Worker là nhãn khác ở 01002/322–346s. 01003/298s chỉ tag Lucia cho câu sáng; không nhập lời đáp mờ.
- 01004/322s Raph khoe kiếm bộn tiền; sửa cấu trúc nhấn giọng, không tả tiền là ‘chó chết’. Những lời về việc bị đuổi là lời Shayna kể.
- 01005/226s và 322–346s xác nhận Lucia gọi Mia là Ma, hỗ trợ mẹ–con riêng cảnh. 01006/82s ‘Lucia? Lucia!’ là Mia, không lấy bản ghi có thêm lời tự xưng của Shayna.

### V4 01007–01011: Mia dẫn xem nhà và Shayna đối đáp Raph
- 01007–01009 Mia nói với khách như người dẫn xem nhà, rồi nói với Lucia như mẹ. 01008/106s ‘Mami’, 01009/178s ‘Ma’ là căn cứ theo cue. Jason 01009/202s hỏi Lucia có cần đón, không nói với Mia.
- 01010/346s tag Raph chỉ gắn lời trấn an dòng sáng; lời đáp mờ là lời chửi của người đối thoại. Patch 941 giữ mã `~n~~m~`, bỏ dịch literal ‘chó con’. Shayna kể về Raph và dự đoán bữa tiệc, không trình bày như sự việc chắc chắn.

### V4 01012–01016: câu mỉa căng tin, Yasmani và nghĩa ở quầy
- 01013/5–13s Jason hỏi Lucia từng sống ở đó, Lucia mỉa căng tin nhà tù năm sao; anh–em theo diễn biến, không phải lời khen thật.
- 01014 Yasmani nhắc món trang sức trong tạp chí, hai variant lời nhớ tạp chí chưa phân được. 01015 Jason hỏi đói, Lucia chọc ‘big shot’. 01016/106s register là ngăn tiền tại quầy, không phải két sắt. 202s Locals chơi chữ pay attention; giữ giọng trêu và không gán xưng hô thân mật.

### V4 01017–01021: Noah, Jeremy và Kingfishers
- 01017 Noah nói với Jeremy rồi Jason chào; Noah sửa cách gọi tinh tinh. 01018 ghi lời Noah về nơi tự xưng sanctuary là lời nhân vật; không xác nhận các suy đoán của anh ấy.
- 01019/130s Handler và Noah có tag sáng riêng; 298s Noah nói đã cứu một mạng, 322s Jeremy phản đối đưa tinh tinh lên thuyền. 01020 Noah gọi Jeremy; Local là cue khác. 01021/130,154s cùng nhãn nhóm Kingfishers nhưng hai bản ghi ambient, không gộp thành một người.

### V4 01022–01026: Boobie và các nhãn giao diện
- 01023/274s ‘under yo’ wing’ là đỡ đầu trong câu Boobie; không dịch từng chữ. 01022 tên loài rái cá và cá sấu trên HUD, các thông báo Tyler, Jason và Bret Vogel không là tag thoại.

### V4 01027–01031: Swamp Witch đổi nhãn trong khi nói
- Các nhãn loài ở 01027–01030 thuộc HUD. 01031/106–130s tag là Stranger, 154s trở đi hiện Swamp Witch. SQLite có thể xác định người nói nhưng không được dùng để thay tag hiển thị. 202s khoe tự lo/tự làm, sửa ‘self-sufficient’ ở patch 742. Đối thoại về hệ vi sinh/tảo là lời hư cấu của nhân vật.

### V4 01032–01041: chào tạm biệt, lời cảnh sát và đoạn ở nhà
- 01032/34s Swamp Witch nói lời tạm biệt, nhãn không quay lại Stranger. 01036/226s Cop có dấu ba chấm, khớp bản ambient thay vì câu cùng chữ có dấu chấm.
- 01037 Jason/Lucia đùa và tập động tác trong phòng, không gán UI radio cho một người. 01039/106s là Jason gọi; phần sau và 01040–01041 chủ yếu menu tủ đồ.

### V4 01042–01046: Tomás/Tommy và câu đáp mờ
- 01043/394s Lucia hỏi về tên Tomás/Tommy; 01044/58s Lucia khen hình. Hai hàng đều có phần đáp mờ, không gán cho Lucia dù cô nói câu sáng. Mẫu hình xăm và địa danh thuộc giao diện. 01045 các cue Lucia lúc lái tách khỏi các câu chửi quá ngắn chưa chọn đúng key.

### V4 01047–01051: gara và đường phố
- 01048/322s Dropped Stance thuộc dáng xe; dự kiến ‘Dáng xe hạ thấp’ ở patch 593, chưa sửa vì không có bản đối chiếu song song trong lượt này.
- 01050/322s ba tag sáng Local, Lucia, Driver cùng hiện. Không gộp thành một người hay gán theo vị trí. Patch 118 giữ giọng khinh miệt và nhịp ngắt; patch 223 là lời riêng của Driver.

### V4 01052–01061: Randy, Andrea và các lượt nói riêng
- 01054/106s ‘Zero down’ là không trả trước, không phải còn 0 chiếc. Cùng cụm SQLite CON_SHOW_T_SUNPA_CMPLT có ‘Got it for zero down’ và nhắc Banshee; đã sửa và đọc lại patch 794.
- 01055/13s Andrea tự giới thiệu tên khác trong lời thoại, nhưng tag vẫn Andrea. Các câu tiếng Tây Ban Nha do tag Stranger giữ riêng. 01056 Monty/Monterossa xuất hiện theo cue, không gộp dòng đáp mờ với Lucia.
- 01057 các lượt Andrea/Lucia/Raul/Karim tách riêng. 01060–01061 Tyler, Jason, Steve và Worker có từng lượt; thông tin kỹ thuật trong cảnh và UI không được ghi như hướng dẫn thực tế.

### V4 01062–01066: cuộc gọi Jason và cuộc gọi dì Lorena
- 01062/13s Lucia trêu Jason vì mới xa mấy tiếng đã ‘thành dân cực đoan’; giữ sắc thái đùa và anh–em ở cảnh này. 01063 Pete gọi, còn Locals là cue đường phố khác.
- 01065/106–130s Lucia cảm ơn vì chăm Tommy và ước có mặt cùng người nghe. SQLite ghép cả hai câu vào CONV_314_0459, người nghe Lorena; patch 865 sửa sang con–dì, không áp cho các cuộc gọi khác.

### V4 01067–01076: Yasmani, Marv và cuộc gặp Méndez
- 01067–01069 tách lời Yasmani, Raul và Lucia, không coi câu kể là tình tiết đã chốt. 01073 Marv và Boobie là các lượt riêng; dòng đáp mờ sau Boobie không mang tag sáng.
- 01074–01076 Boobie, San4San, Lucia, Ernesto, Jason và Local tách theo cue; giữ chỉ dấu Tây Ban Nha. Jason 01076/346s nói suýt chạm mặt Méndez, không phải suýt va xe. Đã sửa đúng bản ghi Jason chứ không áp cho variant Lucia.

### V4 01077–01081: Dimez và sự kiện Sprunk
- 01077 Lucia nhắc lời Raymond, không phải Raymond đang nói. Boobie gọi đồ của mình ‘my babies’; không suy quan hệ gia đình. Contact trong 01078 có variant trùng.
- 01079–01080 Announcer, Tourists và Security Guard là ba loại cue riêng quanh sự kiện quả trứng trong game; hashtag phải giữ nguyên. 01081 Local xin để yên cùng lúc Tourists phản ứng, hai tag sáng tách riêng.

### V4 01082–01086: Jeff, Dodo và bác sĩ thú y
- Jeff nói với dodo và gọi nó ‘little one’; không gán tiếng đáp mờ hoặc tiếng kêu cho Jeff. Jason trấn an Dodo ở 01085/37s.
- 01084/250s vet là bác sĩ thú y ở Capri; 01086/82s chính Jason hỏi về quyên góp, không dùng bản ghi gần giống của Lucia. Lời về quyên góp là lời nhân vật.

### V4 01087–01091: Local/Yvonne và cuộc gọi Dre’Quan
- 01088 lời khen ‘Jason Dodo’ xuất hiện dưới Local; cue sau mới có Yvonne. Giữ nhãn theo khung, không dùng nhãn sau để sửa ngược. 01089 Dre’Quan hỏi thăm Jason, nhắc Boobie chứ không phải Boobie lên tiếng.
- 01090 Jason xác nhận vụ ngân hàng đã chốt, không phải đã làm. 01091 Kenton mô tả dự định cho thuyền, không coi là trang bị đã có.

### V4 01092–01101: Marv, Nicole và các lượt căng thẳng trong game
- 01094 Nicole nói ‘cellies’ là giả định thành bạn cùng buồng giam. 01098 Nicole nhắc giữ nhịp; Raul và Police có tag khác nhau. Lời thoại Tây Ban Nha giữ chỉ dấu đúng hàng, HUD nhiệm vụ không mang tag.
- 01100/130s Jason hỏi về đảo; 202s gọi Lu có hai bản ghi giống nhau, chưa chọn. 346s Raul đang chê chuyện người khác làm.

### V4 01102–01106: tên Walker, nệm mới và Tommy
- 01103 Valentina giới thiệu ông bà Walker, các lời về sản phẩm thuộc hư cấu. Lucia nói về khả năng rời đi, không chốt quyết định.
- 01104 Starlet Motel là mốc so sánh; Jason đùa kiểm tra nệm mới, đã xác minh vật được nói đến bằng các lượt cùng hội thoại. 01105 Lucia gọi con, Passenger nói tại một lượt khác; thông báo và Photo Studio không phải thoại.

### V4 01107–01111: Celine ở Y và nhãn người bán xe
- 01108/250s người gọi đồ uống là Guest theo phụ đề, dù SQLite biết Celine. 322s trở đi mới dùng Celine ở các cue xác minh. 01109 Score/Reps là HUD phòng tập.
- 01111 Santino nói với ông bà Walker. Người bán xe đổi từ Salesman sang Rob theo từng cue hiển thị, không dùng nhãn sau để sửa ngược. Canis Kamacho là tên mẫu xe.

### V4 01112–01116: xe, ông bà Walker và cuộc gặp Abe
- 01112 Jason trêu lúc chạy xe, 298s Lucia đáp theo anh–em trong riêng cảnh này. 01113 tin Valentina là giao diện, câu hỏi valet của Stranger là thoại riêng.
- 01115 Jason vào gặp Abraham Gonzalez theo hẹn. Abe nêu điều kiện và các phương án, không phải giao kèo đã chốt. 01116 Sandy nhắc hợp đồng Megamundo; lời Jason về người ra vào phòng vẫn là lời nhân vật, không chứng minh đang bị theo dõi.

### V4 01117–01121: dự tính, J-Wang và lời của Jason về Mattia
- 01117 những lời Jason là dự tính có điều kiện. 01118 giữ dòng mờ riêng, không đổi câu Lucia khi bản đang xuất đã tự nhiên.
- 01119–01120 Receptionist/J-Wang đổi nhãn theo từng khung dù nguồn biết Jalen. Jason ‘I got made’ là bị nhận ra. 01121 Lucia muốn Nate mắng cô ở quầy, không chỉ báo cho biết; Jason nói Mattia Tauro là người Ý sống ở đây, không phải Mattia trực tiếp nói.

### V4 01122–01126: Kordell, ổ cứng và Kyle
- 01122 Jason thuật lại lời về Kordell trước khi chính Kordell có cue. Lucia nêu khả năng tiếp cận; 01123 cô nói chưa rõ ổ cứng có gì. Không chuyển giả thuyết thành kết luận.
- 01124/202s lời gọi Kyle mang tag Jason; bản ghi Lucia trùng English giữ riêng. Lectro/Stanier là tên xe, không phải tag giọng.

### V4 01127–01131: lời mỉa tài xế và cuộc nói chuyện về luật sư
- 01128/370s Driver mắng người chắn đường; ‘get off on’ là lời mỉa ‘khoái’, không phải miêu tả hưng phấn. Lucia khen Jay ở cue trước có hai bản ghi trùng, giữ nguyên.
- 01131 Lucia nói không báo cho mẹ và nêu điều kiện liên quan luật sư, không phải việc đã chắc; các mẫu xe và mục tiêu trên map không phải thoại.

### V4 01132–01136: tiệc Megamundo và phát biểu
- Valentina giới thiệu người quen; Andrés nói networking là mở rộng quan hệ, Elonzo đáp riêng. Rolo, Petra và Gustavo không gộp với người nói trước.
- 01134 César nói ở lễ khánh thành trụ sở Megamundo. 01136 Andrés nhắc sự nghiệp; Gustavo nói về quyền điều hành, dòng phản bác mờ chưa quy người nói. Cop lấy lời khai ở cue khác. Các điều kiện và diễn biến chỉ là hư cấu trong game.

### V4 01137–01141: Abe, khách sạn và cuộc trao đổi về Tommy
- 01137/34s Abe nói phương án hợp túi tiền hơn; 250s Jason hỏi có muốn rút, không nhập với Celine ở 298s.
- 01138/82s Lucia phỏng đoán khoản chi tiêu, không khẳng định. 202–226s Andre ở Casa Andre; 346s Ceecee quản lý dịch vụ đỗ xe cho khách sạn, nói trong biến thể gặp cả ông bà Walker (1131/0x2D7CD28D).
- 01140/154–202s Lucia kể lại một đề nghị liên quan Jason, tên của cô và Tommy; đây là kể lại rồi trêu Jason, không phải một thỏa thuận đã ký. Khóa 1093/0x64CBC98A, 0x7F6B38DD, 0x077AC8FA đã được gắn tag; rà cách xưng hô cả chuỗi khi làm QA từng dòng.

### V4 01145–01156: nhãn đồng thời, RydeMe và các cuộc gọi qua điện thoại
- 01145/202s Locals và Security Guard là hai nhãn độc lập. 01146/250s Lucia nói “heat” khi HUD hiện truy đuổi, nghĩa là cảnh sát/áp lực chứ không phải nóng.
- 01147/130s RydeMe là dịch vụ gọi xe; “I’m the RydeMe” là tài xế giới thiệu mình, không phải đổi tên nhân vật. 01151/106–130s Yasmani chào, Lucia hỏi việc; 322s là tin nhắn Jason.
- 01153/202s Brian hỏi Jason đã ổn định ở Vice City chưa (870/0xB310AD2A). 250–274s Kirk nói qua lời ghi âm trong game, không nhập với Yasmani ở 298–322s.
- 01154/82–226s Swamp Witch nói về “thanh lọc” trong cảnh hài. 01155/106–178s M7 và Manager riêng; tag M7 gắn với nhiều voice ID nguồn. 01156/250s Final Chapter, 274s M7 có dấu chuyển sang tiếng Tây Ban Nha.

### V4 01160–01164: Todd và Paul, chuyển cảnh ngoài stream
- 01160/226s người bị thương hiện tag Hunter, đến 250s hai tag Hunter/Paul cùng xuất hiện, không gộp hai lời.
- 01161/37–53s Paul lo chi phí và lắp bắp giải thích về phản xạ; 45s HUD xác nhận ngữ cảnh bệnh viện. 01162/34–154s cùng voice ID với Hunter nhưng tag hiện là Todd tại cảnh này. Lời Todd buộc tội Paul là lời nói của nhân vật, không phải sự thật khách quan; 928/0x26CB8111 sửa việc Todd tự bôi lên người, không thêm ý bị ép.
- 01164/5s Lucia nói muốn gặp tận mặt những người đã được kể; mốc 13s trở đi là màn hình ngoài game của stream, không dùng để gán thoại.

### V4 01167–01176: nhãn đổi theo vai và đoạn quay của Andy
- 01168/21s bản ghi 281/0xB5D0DABB hiện Staff Member ở cảnh này nhưng đã có Hostage ở cảnh khác. Giữ cả bằng chứng, không đổi nhãn toàn cục. Sửa câu van xin cho tự nhiên. 01169/130s Lucia nói tình hình căng; câu hiện trên GitHub đã đúng, không tính thêm lượt sửa.
- 01173/130–178s Andy yêu cầu cầm điện thoại để quay và nói về vị mát khi thở ra, sau đó chọn nhạc kết; 370s là NPC mỉa ‘khó ở’, không phải Andy (102/0xF7598B92).
- 01174/178s Lucia gọi Jason thân mật. 01175/21s là hai tag Cops/Jason đồng thời; 37s phần cuối lời Hostage không thuộc tag Cops. 01176/106s Jason ‘I dig it’ = thích/ưng.

### V4 01178–01186: Yasmani, thời thế của lời kể và thư giãn
- 01178/298s Cop số ít theo tag, 322s Lucia báo cớm tiếp tục kéo tới; bản live đã đúng. 01181/58–82s Yasmani nói ở quầy, khác Locals ở 250s.
- 01182/58s người địa phương kể vụ ẩu đả một cách lưỡng lự, ‘it was a Tuesday’ bông đùa như chuyện thường ngày (838/0x0807FB45), không phải ‘mới thứ Ba’. 01183/106s câu giao tiếp của tài xế RydeMe.
- 01185/202s Lucia nói cụt lủn để ngắt lời, không tự gán người nghe nam. 226s Staff hướng dẫn thư giãn và Guest chen lượt độc lập. 01186/178–346s Reps trên HUD thể dục là số lần lặp, không phải số hiệp.

### V4 01187–01191: phòng tập, Billy gọi Lu và Andy chào thân mật
- 01187/10–34s Fitness Attendant là nhân viên phòng tập. 58–202s Celine than bài tập khó rồi nhại lời Fernando; tag vẫn là Celine, không phải Fernando trực tiếp nói.
- 01189/29–37s Billy gọi Lucia là Lu, ‘take tips’ là học hỏi, không phải tiền boa.
- 01190/245–252s căn theo câu Lucia ngay trước nên chọn đúng nhánh Yasmani nói với Lucia (784/0xE50045DD), không gán sang bản Jason cùng câu. 318–322s Tyrone nhắc tên Bare With Me, hai khóa Lucia đáp trùng lời chưa phân biệt. 365s trở đi là cuộc gọi riêng với Andy.
- 01191/2–10s Andy và Lucia chào thân thiết, không phải Lucia gọi Jason (CONV_314_0182). Khi QA cuối rà đồng bộ ‘thương/yêu bà’ với bản Andy hiện dùng ‘thương bà’. 34–58s Nail Tech hỏi mẫu móng, sau đó mở bảng kiểu (459/0x58B85AB1).

### V4 01192–01201: Santino, nhãn đồng thời và đoàn quay
- 01192/154s The Inked Mermaid là tiệm xăm trên bản đồ. 01194/274s Santino xác nhận tài xế sắp tới; 322s người địa phương gọi ông Walker, chỉ áp dụng cho lượt chào.
- 01196/154s Security Guard buông xuôi vì chuyện không đáng bỏ mạng (361/0xC5DDCF33); Staff Member van xin ở tag riêng ngay bên dưới. 01199/10s Cop và Lucia cũng có hai tag đồng thời.
- 01201/34–178s Dre’Quan nói về dàn cảnh và chuyển động khi quay; câu mờ sau ~n~~m~ ở 178s chưa gán người nói. Roxy 202s và Lucia 322s là các lượt riêng.

### V4 01202–01206: Bae-Luxe, Roxy và chi phí luật sư
- 01202/178s Roxy nói bên kia đông hơn; 250s Bae-Luxe nhấn hai bên đều trưởng thành trong lúc dàn hòa (746/0xC3FEE5BC). 274s Cash City Gang và Bae-Luxe có hai tag hiện riêng. 01203/21s ‘dawg’ là bạn/đồng bọn, không phải chó.
- 01204/106s thấy KD nhưng hai biến thể giống chữ; 154s Dre’Quan gọi cả nhóm; 178s Bae-Luxe nói vừa cứu người, còn trùng biến thể.
- 01205/202s nhân viên nói sắp cưới người giàu, không xác nhận giới người sắp cưới (459/0x16E6B561). 01206/106s Lucia lo gánh nặng phí luật sư, bản live đã đúng; 202–250s lời Cop ở cảnh khác.

### V4 01210–01224: Leaf Links, Diamond Plate và xe Toros
- 01211/202s ‘hole two’ là lỗ golf số 2; 298s Lucia nói về Mamba ở Leaf Links, Cop có tag riêng. 01212/34s Lucia nói người kia không thích hợp tác, không phải thiếu kỹ năng làm nhóm (1093/0xB176815F).
- 01218/21s Yasmani gọi món vừa nhận là Diamond Plate, đối chiếu thoại trước đó 01209/130s xác nhận dây chuyền Covgari. Đã sửa 784/0xEC23010D và ghi glossary theo cảnh; từ trùng trong ngữ cảnh vật liệu không áp quy tắc này.
- 01220/13s Randy nhìn xe Toros móp, chơi chữ bò tót rồi đánh dấu đã xong một chiếc (794/0x3FE665FE). 01223/226s Whitetail Doe là nhãn hươu đuôi trắng cái trên HUD, không phải tag nhân vật.

### V4 01225–01234: người dẫn trò và trường đua Beau
- 01226/10s vòng cổ trong lời đe dọa là thứ để người nói phòng bất trắc, không phải hợp đồng bảo hiểm (935/0xCACC8D5F). Cùng voice ID hiện Man trước rèm, Hunter từ 130s. 01227/130s Robot Voice là cue riêng với Hunter 106s; sau đó là cảnh Moreau River.
- 01230/226s Stranger xuất hiện trước tag Beau. 274s câu gọi đích danh Jason nên chọn biến thể Jason. 01231/34–82s vòng làm quen, vòng bấm giờ, rồi về khu pit; Wade mời vào nhóm chat, không phải lời Beau.
- 01234/13s Floyd Martin, 29s Chester Fuller. Chester chỉ tuyên bố nhắm ngôi đầu (1143/0xF706B914), không công bố đã đứng nhất.

### V4 01235–01244: khẩu ngữ đường đua và cuộc đua khác nhau
- 01235/82s ‘par for the course’ là chuyện thường xảy ra, không phải điểm golf. Beau Carson, Floyd Martin, Chester Fuller và Wade Howard hiện họ tên đầy đủ trong lượt đua; không mở rộng các tag chỉ có tên ở cảnh khác.
- 01237 nhìn HUD chuyển từ 5 vòng sang 3 vòng sau bản đồ; không gộp thành một cuộc. 01239/21s Lucia khiêu khích đối thủ; ‘get humbled’ = ‘bị dạy cho một bài học’, cập nhật đúng nhánh đua (1146/0x50CC47E8).
- 01241/34s ‘bring it home’ trong bản đua là lời khoe giành thắng, không phải đem một vật về nhà; không áp tự động sang khóa đối thoại chung.

### V4 01245–01264: đọc lời chọc theo nhánh tay đua
- 01247/29s Jason ‘open your eyes’ là mắng nhìn đường (1146/0xD409CC6C); 01248/154s lời Lucia là ‘cho cậu biết tay’ trong cuộc đua. 01249/5s Local và Locals cùng hiện nhưng khác nguồn.
- 01253/29s Lucia mỉa tay đua kia dở; 01255/106s Wade ‘up here’ là phía trước, không phải ở trên cao. 01260/5s Beau tuyên bố sẽ thắng, chưa phải kết quả.
- 01262/58s Floyd (1143/0xAFE5DC67, OVERTAKING_FM) mỉa đối phương giữ chỗ cho mình; 154s Wade (0xD64D0B79, DAMAGED_WH) tiếc xe vừa đánh bóng. 01264/154s Gellhorn Raceway, 274s Kingpin Bowling là địa danh.

### V4 01265–01279: cuộc gọi Andy, Lorena và luyện tập với Nate
- 01265–01266 Kolt & Associates là tag nhóm, không phải định danh giọng. 01268/202s Lucia xin lỗi Andy qua điện thoại (867/0xB27B6116), giữ cách gọi bạn bè đã kiểm ở 01190–01191.
- 01271/154–178s Lorena trấn an Lucia về Tommy; bé vẫn ổn, hay ngã rồi tự đứng dậy, hai đứa sinh đôi thấy ngộ (870/0x704EC20A). 01272/154s Stranger tự xưng lễ tân, 178s Homeowner là người khác.
- 01276/226–322s Nate hướng dẫn tập, quads/glutes là cơ đùi trước/cơ mông. 01277/82s Nate nói đang hướng dẫn Lucia thì Kordell đáp riêng. 01278/130s câu chào của Nate có phần mờ không xác định người đáp. 01279/178s Jason than đang ôm nhiều việc; không nhập với cuộc gọi Tyrone sau đó.

### V4 01293–01312: Andre, Kirk và Rocky Chavez
- 01295/82–130s Bret Vogel ở quầy; 322s Andre chơi chữ tên Ye và tiệc tùng. 01296/13s hai biến thể câu đồ bơi chưa chốt; 21s Andre mời đến tiệc.
- 01302/82s Cobia là tên cá (cá bớp, 523/0x00FA3742); 274s lời Tourists chỉ suy đoán có người bám đuôi. 01304–01305 Kirk suy đoán trong cảnh Mr. Mangrove, 01305/346s Cal chuyển sang lời đùa ‘fish-fluencer’ qua điện thoại. 01306/154s Adult American Alligator là nhãn loài.
- 01309/178–202s Joey nói về một bất ngờ; 274s tin nhắn Jason nhắc chiếc Phoenix. 01312/346s Jason và Tyrone có hai tag độc lập; 370s Tyrone nhắc Rocky trông như trên quảng cáo.

### V4 01313–01322: hồ sơ sân bay, Dre’Quan và buổi tập
- 01314/34s Omar nối theo câu điều kiện ngay trước ở AIR_SCOPE_MCS1_ARRIVE; ‘it’s on you’ là ông chịu trách nhiệm, không phải sân bay nằm trên vai (669/0x00049D30). 226s Baby Blues là cách Omar gọi Jason. 01316/10s Worker nói đã làm hai ca đêm.
- 01317/58s Dre’Quan nói cần chốt show, 154s yêu cầu đổi đồng hồ vì hàng lỗi. 01318/226–274s KD nói việc lẽ ra tìm hiểu kỹ và quan hệ qua chị gái; 346s ‘record’ là bài nhạc, phần sau mờ chưa gán.
- 01319/346s Nate hô cổ vũ lúc tập (729/0xA9125CEC), không dịch ‘pump it’ thành bơm cơ. 01321/34–58s Andy nói điều kiện hội viên, còn hai biến thể. 01322/154s Washington Beach không đồng nhất với Washington Island ở 226s.

### V4 01323–01342: giấy chấp thuận, Pete và nhãn nhóm San4San
- 01323/250–274s Judd nói về làm mẫu và giấy chấp thuận; 01324/202s Francisco cảm ơn giúp lấy tiền rồi khen Lucia diễn. 01325/274s Andrés hẹn ở Starfish Island, không nhập cuộc Dook ở 346s.
- 01327/418s Pete nói mình đã ngồi mòn ghế vì bay nhiều (784/0x472FE688). 01330 và 01331 các tên loài trên HUD không phải tag.
- 01335/154s Francisco và 322s Nate là hai lượt riêng; 01336/274s Coquette là mẫu xe chứ không phải biệt danh, 322s Stranger và Nate chào nhau. 01338/274s Worker báo hết sữa lắc dâu; 298s câu dưới Nate mờ và chưa gán.
- 01339/370–418s San4San là nhãn nhóm; 418s hai tag giống nhau không đủ kết luận cùng người. 01341/34s Stranger chửi người không để ý, không dịch sát hình ảnh ‘get your head out of your ass’ (218/0x41316821).

### V4 01343–01362: đường đua Marta, Andrés và nghi thức Cellerica
- 01345/13s Marta “Bebé” thốt lên lúc bị bỏ xa, cuộc đua còn vòng 1/2 (1147/0xCD76359B). 01347 quần áo theo yêu cầu của de León và quyền được vào nhà là các câu Security Guard riêng.
- 01349 Andrés khoe/đùa về phim; 01350/178s bands for the booth là vòng tay vào khu ghế riêng. 01351/250s Hector bảo Marti dẫn khách; 01353/274s Andrés khoe lượt xem, lời dưới dấu ~n~~m~ vẫn chưa gán. 01355–01357 phân biệt ‘rolling’ là phê và ‘coming down’ là tụt phê trong cảnh này.
- 01361/10s Bailey đọc PEACH, chữ dưới mờ chưa gán. 178s Truth Exchange là nghi thức của nhóm; Whisper là tên vai hội viên. 01362/10s Andy nói với Lucia thân mật (807/0x23EFC13E), 178s Felix hiện tag Tender nhưng tự xưng Ten riêng của Cecilia; không đánh đồng tag hiển thị với chức danh tự xưng.

### V4 01366–01390: Dre’Quan, Velvet Palm Motel, Mr. Mangrove và Rafa
- 01366–01370: Dre’Quan nói về băng ở nhà và công việc tạo mối ở hãng; 01367/274s có hai nhãn sáng Security Guard và Dre’Quan. 01370/154s Briana cảm ơn việc mang bản ghi kín đáo (745/0x6841B0A0); bản hiện hành đã đúng.
- 01374–01377: Andrea nói về nhập vai; Lucia đề cập máy ảnh và chi phí thi đấu; ở motel, tin nhắn Andrea là UI, nhãn Raina chỉ áp cho dòng sáng. 01377 tách cuộc trò chuyện với Kordell cạnh hồ bơi khỏi đoạn bay với Pete.
- 01378–01381: Không đồng nhất các biến thể của Pete qua giờ hẹn. Tag Mister Mangrove riêng với Kirk; lời về Sherrick là điều nhân vật nói hay đoán, không phải xác nhận độc lập.
- 01382/250–274s: Karim kể gửi đồ qua bưu điện tới nhà KG, Jason hỏi xác nhận người nhận; sửa cách hiểu “gửi thư” (871/0x6479E5D6). 
- 01385–01390: Petra nói Papi với César; chuyện mất trí nhớ và anh em sinh đôi là vai diễn do Andrés kể. Rafa gọi Andrés là bố ở 01388/226s; Andrés và Lucia cùng hiện tag sáng tại 01389/13s. Nhiều biến thể lời của Rafa về Diego chưa phân biệt được; không suy từ chữ trùng.

### V4 01391–01430: Vai diễn, cuộc gọi và nhãn động
- 01391/82s Valentina nói Petra sẽ tiếp quản phần của César tại Megamundo; 01392/274s Santino dùng they cho tài xế, không xác định giới tính. 01401/274s keep us on the hook là còn mắc vào vụ đó (1117/0x51F1166A).
- 01404/298s có hai nhãn sáng Receptionist/Jason; 01406/58s lay down for là chịu trận (673/0xA6A152A3). 01409/370s Jason hỏi ổ cứng; Yeah, I did là lời đáp mờ, không gán Jason. 01411/61s Omar và Karim đều có tag sáng riêng.
- 01414–01415: Pete kể Rusty từng bay rải thuốc; 01415/154s depth perception là khả năng nhìn xa gần (783/0x38327B76). 
- 01416–01422: Billy nói dự tính doanh thu từ vé; Final Chapter là tên nhóm. 01419/13s sửa câu hoảng hốt của Billy (799/0xA9F79860); 01422/298s Stranger và Staff Member là hai tag khác nhau.
- 01428/322s lời Lucia về quen biết rộng tách khỏi hai bản ghi Kordell; 01430/34s mamita không xác nhận quan hệ gia đình. Những bản ghi trùng câu chưa chắc biến thể vẫn để trong hàng chờ.

### V4 01444–01468: VYB, Andy, Janice và Pete
- 01444–01445: lời hát The Dimez, lời dẫn Stevie J và lời nói Royce/Lucia cần tách. 01446/370s Bailey chỉ nói Andy không còn làm với Cellerica, không nói lý do.
- 01448–01450: Nate tự giới thiệu Patrick nhưng hiện tag Nate. 01448/322s có hai tag sáng Janice/Nate. 01449/10s chưa đủ chứng cứ từ một khung để quyết định Janice là lời gọi hay giới thiệu trong vai; 01450 Lucia ví chỗ đi qua như nhà tù.
- 01453/226s Jason và Karim hiện hai tag sáng. 01456/34s Bartender gọi hai dừa tới ghế nằm số sáu; lời chưa chốt thỏa thuận là suy luận của Jason.
- 01458/10s Pete nói người kia không thể làm phần đã hứa (783/0xA5931F1E); câu về IAA không phải xác nhận sự kiện. 01463 Abe chưa chọn đối tác.
- 01460/82s và 01467/370s có ba tag sáng riêng cùng màn hình. 01468/21s unclench your ass là bảo bớt căng, chưa xác định biến thể do hai mã trùng.

### V4 01469–01508: Tagnames ở tiệm, Andy và Giorgio
- 01471 Bailey dùng honey trong cuộc gọi, không suy thân mật; 01472 xe mới làm cạn tiền chung. 01477–01479 Andy xin lỗi Lucia và nhắc Manifesticks như tên sản phẩm. Không đổi xưng hô đồng loạt chỉ từ vài đoạn.
- 01484/34s Locals và Tourists là hai lượt sáng khác nhau; 01485/21s hai lượt cùng Local không chứng minh cùng người. 01487/53s Jason hỏi Yasmani tin tức, sửa ear to the ground (785/0xCDF5583D).
- 01488/154s Jason gọi Valentina; phân biệt biến thể Lucia. 01491/178s chuyện Raul muốn chốt vụ ổ cứng chỉ là khả năng. 01498/394s Méndez dùng mã radio, còn hai mã nguồn trùng.
- 01500 Jason chỉ cân nhắc đi Cuba; 01501 Jason muốn có thêm thời gian đón Tommy. Giorgio nói tiếng Ý ở 01501/322s cùng lượt sáng khác của Lucia. 01502/370s Alexi và Burim “như anh em”, không xác nhận huyết thống.
- 01503 Giorgio gọi Kevin bằng biệt danh và nói quan hệ làm ăn với ORCA. 01504/34s show ponies/first rodeo là lối chê, không nói đến ngựa. 01507/226s quan hệ giữa ORCA, Giorgio và nhóm Balkan là lời Lucia tóm tắt, không tự suy vượt lời thoại.

### V4 01522–01556: BuckMe, nhãn động và lời trong cuộc gọi
- 01522/250s Jason đọc điều khoản chữ nhỏ của tài khoản BuckMe hai người (1095/0x19AADC58); Lucia khen đã tìm hiểu kỹ. Tin Mattia là tin nhắn.
- 01526/10s Jason gọi Méndez là đại úy VCPD rồi suy đoán về vụ đấu giá. 01531/346s Cal suy diễn hư cấu về chỉnh sửa gen (871/0x2204E54C), không ghi như sự thật của cảnh.
- 01535/58s she là chiếc xe vừa chỉnh. 01538/82s và /178s, 01540/10s, 01541/21s có nhiều lượt sáng: không ghép theo tag hoặc người đang được điều khiển.
- 01544 Lucia nói Lorena sẽ báo và đùa về thiệp Giáng sinh. 01546 trunks là quần bơi, hai lượt Staff Member có cùng nhãn nhưng không mặc định là một câu. 01550/154s nghe thấy người đang nói, không phải ảo giác.
- 01554/322s Lucia gọi Jason papi trong cuộc gọi thân mật. 01554/418s giữ ba biến thể trùng của Yasmani chưa chọn mã. Không áp cách gọi này cho nhân vật khác.

### V4 01557–01596: Ân xá, Buffalo Skull Chain và Alvan
- 01558/106s Jason nói sẽ gọi sau khi văn bản ân xá có chữ ký, rồi 01563/34s Abe nhấn chưa ký là chưa xong. 01561 tag xuất hiện lần lượt Stranger và Statewide Prosecutor, không hồi tố sang các cue chưa rõ.
- 01564/10s và /82s có hai lượt sáng riêng. 01567/34s Lucia trách Jay suýt làm mất tập tin; 01570 yêu cầu Abe sắp xếp cuộc gặp. 01571 credits không phải thoại, Everything changes có nhiều biến thể.
- 01574/226s hiện tên Buffalo Skull Chain; 01575/53s Jason nhắn ‘Got the buffalo chain’, 01576/250s Yasmani gọi là Tatanka chain. Giữ khác biệt giữa nhãn UI và lời nhân vật.
- 01581 và 01584 Kelly County Tip Line có câu ghi âm/lời đáp, nhiều bản ghi trùng. 01589/10s giọng cùng mã với Tipline hiện Alvan; 01590/130s tái xác nhận, không áp tag ngược cho toàn bộ đường dây.
- 01591/274–322s Lucia nói với Jason, đối chiếu xưng anh/em và sửa 823/0x13986164. 01592/34s Alvan gọi Jason, không lấy biến thể gọi Lucia. 01596/130s nhãn Stranger khác trường speaker Jaylah trong SQLite.

## V4 01600–01634 · cue đã xác minh
- 01600/10–58s Bud nêu giả thuyết và đoán tối nay họ không tới; 250–322s khi thiền thấy Donnie/Lucia là hai nhãn riêng. Hai bản ghi “little serious face” chưa phân biệt; không xác nhận quan hệ từ một câu.
- 01601/130–202s, 01603/346s và 01624/202s: SQLite khớp Marv nhưng tag hiển thị Stranger. Ví von “shoebox” là chỗ ở chật chội; “no hot water half the time” là nước nóng lúc có lúc không (live 728/0x7E65CD5E đã đúng). Tờ rao khách sạn 01612/274–346s (575/0xB42FD7AA) là văn bản đọc, không phải thoại; giữ chữ gạch và chuỗi mã gốc.
- 01606/322s Lucia ở trên lầu (930/0x31BE5F8C), không dùng biến thể của Jason; 01607/58s nhãn Corpse, câu không có “to me” là 929/0x2B54D8EC. 01612/58s Vagrant (348/0xC46F82F8) ngập ngừng xin một đô, khác tag Local 01615/58s dù REA dùng chung mã giọng.
- 01616/58–130s Man nói kiểu diễn văn, tách từng đoạn ~sl~; 935/0x3174B1A0 “salute” là chào trang trọng. 01620/106–130s Scientist ghi giả thuyết về mùi và nhiễu điện, không xác nhận nguyên nhân. 01621/34s Jason nhắc Lucia về tòa nhà trong giấc mơ qua điện thoại (834/0xB1EFF491).
- 01628/226–250s anh–em trong chuyện mẹ Lucia và lúc mang thai; “might'a told her” là lời Lucia kể về điều đã nói, không xác nhận Jason không muốn có con. 01631/418s đồng thời hiện hai dòng sáng Staff Member/Jason; đây không phải một tag áp lên dòng mờ.
- 01632/394–418s cùng mã giọng REA nhưng chuyển Local → Dr. Merle. 01633–01634: theo dõi thiết bị, nghi vấn ở cơ sở xử lý và vị trí phía dưới; lời Merle về giới cầm quyền, phe Node, hai tuần làm tiến sĩ là lời nhân vật, không xác nhận. Câu trùng nhiều biến thể giữ pending.

## V4 01635–01652 · chốt lượt rà mẫu
- 01635/10s Dr. Merle nói lắp trong cảnh sàn lưới; 250/346s Stranger quay lại chuyện căn hộ/xây dựng, không nhập hai mạch. 01636/178s Randy dùng “aim high” về chọn việc/món giá trị hơn, không phải nhắm bắn.
- 01637/394–442s Andy nói trại từ tục; Lucia bận rồi kể lời mời đến địa điểm mới và giúp giao hàng, 869/0xBC2D992A. Các câu Andy trùng text chưa chốt variant. 01638/10s địa chỉ là tin nhắn; /274s Lucia đùa về dơi trông như chuột nhìn quỷ quái (1096/0x04CFB09B), không mô tả mối nguy thật.
- 01644/10s Kolt & Associates dùng lời mắng không có giới tính trong câu gốc, 381/0x0F17596B. 01645/322s Area 69 Parking Permit là chữ trên vật thể; 01646/10–106s nhật ký Firewatch Tower (542/0x683C4B32) ghi về thời tiết và lời đồn, không xem là chuyện đã xảy ra. 01648/58s Jason gọi Lucia và /298s Lucia nói ‘Yup, got it’ ở nhóm khác, không nối hai câu khi thiếu lượt trung gian. 01649–01652 có menu ảnh, tương tác chó và tin nhắn Jason, không nhầm các lớp chữ đó với tag thoại.
- Chốt lượt **rà mẫu** 1.653 clip; không phải nghe liên tục hay QA đủ mọi câu, kể cả đoạn bị lớp phủ stream che. Qua QA từng dòng dùng tiếp nguồn SQLite và mốc cue theo record; câu chưa rõ giữ riêng.
