# 6.0 · Giọng nam uy lực là mặc định

> Đọc [36 · Giọng đanh, bóng động và hiệu ứng](36-giong-bong-chuyen-dong.md) trước. Ưu tiên 36 khi có khác biệt.

Các cách đọc cũ vẫn dùng được sau khi chọn nhịp diễn theo mục 36. Khi chỉ nhận kịch bản, chọn profile power cho cả hooks.json và voice.json. Video quảng bá mở như người đang đứng cách vài mét gọi lớn để người khác dừng lại. Dùng tiếng Việt, giọng nam dày, lên tiếng dứt khoát, nhấn bật, chữ rõ. Hơi đủ để âm tiết cuối không xẹp. Lấy cảm giác quyết liệt như tranh luận gay gắt, chĩa sự bực vào sự cố và nói thẳng đến người nghe. Không thêm câu xúc phạm hoặc hạ nhục khách hàng.

## Chọn năng lượng

Hình dung đang nói ngoài khoảng sân, có người bạn sắp bấm nhầm. Chọn một cụm ngắn mà người thật sẽ gọi lớn. Câu sau giải thích ngay vì sao. Nếu không có tình huống nguy cấp, dùng chính phát hiện hoặc kết quả làm tiếng bật. Đừng thêm “dừng lại” vào mọi bài. Cho đối phương nghe điều quan trọng trong giây đầu.

- **Bùng lên** — emotion blast, tốc độ mặc định 1.065, mức câu +2.8 dB, nhấn tối đa +3.1 dB, ngắt sau 150 ms. Viết một câu hô ngắn, từ cần nhấn xuất hiện sớm. Nếu cả dòng chỉ là tiếng gọi thì dùng stress rỗng và để lực câu xử lý. Có thể viết HOA một cụm quen thuộc bằng tiếng Việt và một dấu chấm than. Nghe nếu máy đánh vần, lập tức trả về chữ thường. Dấu chấm than là gợi ý, không bảo đảm tiếng hét.
- **Dồn câu** — drive, 1.085, +1.15 dB, trọng âm +2.15 dB, nghỉ 105 ms. Dùng cho mệnh đề cảnh báo hoặc thao tác nhanh. Nói từng cụm 5–12 tiếng có nguyên âm rõ. Không dồn tên riêng và số.
- **Nện kết quả** — verdict, 0.975, +1.8 dB, trọng âm +2.55 dB, nghỉ 180 ms. Cho khán giả hiểu câu trước rồi bật vào đáp án. Không cắt mất dấu cuối.
- **Giá và lời mời** — dùng price cho số với level_db khoảng +0.4 và tốc độ 0.96–1.00. Chốt bằng verdict hoặc invite, giọng rõ và mở, dứt ở hành động. Giữ khoảng nghỉ cuối 320–450 ms. Không tự thêm lời hứa hay sự khan hiếm.
- **Câu mềm đi** — hạ từ mức hô xuống giọng nói vang bình thường. Dùng explain, warm hoặc reassure để đổi sắc thái, không chuyển sang hơi thì thầm. Với bài bán hàng, không mặc định confide, [sigh], whisper hay giọng sát micro. Chỉ dùng sắc thái buồn, hờn hoặc dịu theo tình huống thật. Dù lời nhỏ đi vẫn giữ hơi và đồng nhất nhân vật.

Khi một đoạn bị mệt, thử đối lập một câu bùng lên với hai câu ngắn có lực thấp hơn rồi một câu kết quả nhấn rõ. Không ép mọi câu đạt cùng đỉnh. Giữ một người nói xuyên video. Sự to nhỏ là tương quan giữa các nhịp. Dùng mã điều khiển trong 18 cho phần tinh chỉnh.

## Mẫu cùng một thông tin

- Lỗi chỉnh ảnh. “KHOAN ĐÃ! Bạn chỉ đổi cái nền thôi mà!” → dồn “Sao cái mặt cũng đổi theo luôn vậy?” → nhả nhịp “Tách ra. Mỗi lượt, sửa đúng một thứ.” → dừng cho so sánh. Không dựng lỗi giả làm bằng chứng.
- Cách làm nhanh. “NHÌN KỸ ĐÂY!” chỉ dùng nếu khung đầu có chi tiết nhìn được. Đặt tay sẵn ở nút. Nêu kết quả, sau đó để cảnh thao tác kể tiếp. Nếu xóa câu hô mà đoạn đầu mạnh hơn, mở thẳng bằng kết quả.
- Bán hàng. Đưa lợi ích có căn cứ vào nhịp đầu, nhấn động từ ở bước sử dụng, phát âm tách bạch ở điều kiện, kết bằng một câu mời. Chọn câu có thể nói thành tiếng thật, không ghép một chuỗi khẩu hiệu.

## Vòng thu và xử lý

1. Dùng examples/hooks.json. A là câu hô có chủ đích, B vào thẳng tình huống, cùng profile power. Thu ít nhất ba phương án, C đổi điểm rơi hoặc cách ngắt. Nếu cả hai nghe như đọc nhỏ, thu lại câu đầu với seed mới và mở bằng cụm ngắn, đặt dấu câu rõ. Nếu câu hô thiếu hơi, chia ngay trước mệnh đề giải thích. Không chuyển sang mẫu male cũ để chữa một từ sai. Chọn bản chắc giọng và phát âm đúng. Thẻ phản ứng chỉ thêm khi thực sự cần, tránh tiếng “ồ” dài làm mất lực đầu.
2. Mở review/hooks/<id>.wav. Nghe phụ âm đầu, nguyên âm có thân tiếng, đuôi có bị nuốt hay vỡ không. Nếu như đang ghé tai nói, loại. Nếu như đang đọc tên từng chữ, sửa cách viết. Nếu cao và chói, không nâng pitch. Thử cách nói ngắn gọn, tốc độ chậm hơn 0.03 hoặc seed khác. Nếu chạm trần, đừng đẩy master vào clipping.
3. Chuyển nguyên dòng được chọn vào voice.json. Để profile power. Khi dự án cũ có anchor và anchor_text, bỏ hai trường đó nếu muốn giọng mặc định mới. Không trộn anchor cũ với transcript mới. File cache phụ thuộc chính byte âm giọng, lời, speed và seed. Chạy lại voice.py, cập nhật cues.json rồi dựng lại theo mốc thật.
4. Dành 3–6 frame đầu cho giọng khi câu hô đi trước cú lộ hình. Chọn SFX ngắn cuối phụ âm hoặc đúng sự kiện lộ lỗi. Nếu chữ và tiếng đụng nhau, giảm từng SFX 2 dB hoặc dời theo hành động. Giữ tiếng mạnh riêng ở kết quả. Không tăng nhạc vì bản này không nhạc nền.
5. Mục tiêu chủ quan là giọng nam phát ra xa, gần như quát tại hook, nhưng lời phải rõ trong loa điện thoại. Đo mức chỉ để kiểm đỉnh và lệch âm, không chứng minh diễn viên đang quát. OmniVoice 0.2.1 không có tham số được đảm bảo tạo tiếng hét theo lệnh. Mẫu mới, lựa chọn câu, cách nảy từ, nhịp và phối âm cùng tạo hiệu quả. Không tuyên bố đã nghe khi chỉ có phép đo. Nếu bản thu chưa đủ lực phải ghi rõ và thử lại câu quan trọng.


## Chỉnh lực sau Gói 3

Mục tiêu là một người đàn ông gọi lớn để ngăn bạn bấm nhầm, dứt đến mức gần như quát. Đặt người nghe cách vài mét. Đẩy phụ âm đầu gọn, mở nguyên âm chính, kết câu dứt thay vì thở xì. Nói thẳng vào vấn đề. Giữ tôn trọng người nghe và thông tin thật. Thử một bản đi thẳng vào động từ, một bản hô ngắn, một bản hỏi gắt rồi tự trả lời. Viết lời để người thật có thể nói mạnh, đừng nhồi chữ hoa và dấu chấm than vào từng từ.

1. Đọc kịch bản và khoanh chỗ đổi cảm xúc. Cản hành động dùng snap hoặc blast, chứng minh dùng drive, dừng cho mắt kiểm bằng explain, thông báo kết quả dùng verdict. Một hook gọn thường chỉ có một động từ đắt. Nếu nói “Khoan đã!” thì hình đầu phải có hành động đáng để dừng. Nếu chỉ để gây sốc, thử bỏ cụm đó. Tên sản phẩm, giới hạn và giá cần đủ hơi. Không nói như cùng hét ở một cao độ suốt bài.
2. Với tình huống chờ AI, thử “Khoan đã! Sao cứ phải chờ nó nói hết vậy?”, “Ngắt lời luôn đi! Thử xem nó có bắt kịp không!”, “Nó đang nói à? Ngắt lời luôn!”. Đây là các cách thử, không khẳng định tính năng của sản phẩm khác. Chọn bản giữ thanh điệu, có lý do để to, người nghe biết mình cần nhìn vào đâu. Loại bản gằn mất tiếng, hụt đầu, giọng gió, hoặc đổi âm sắc. Nghe các take ở mức phát tương đương, so diễn xuất trước âm lượng. Nếu chưa nghe được, báo là đo tự động.
3. Đừng bỏ qua review/delivery6.json. Bản Gói 3 có bốn vùng nhấn bị mất do căn từ. Khi ASR sai chính tả, script thử mốc ép theo lời rồi script_timing dựa vào vùng có mốc thực. Cờ kiểm tra vẫn còn. So âm thật với từ cần nhấn, ưu tiên stress_ms chính xác khi có nghi ngờ. Đọc attack_db cho lực đầu câu, applied_db cho riêng cụm cần nhấn. Rà từng trường hợp bằng 0 có stress. Nếu nhấn cả câu ngắn thì mức câu đã đảm nhiệm. Không nhấn thêm vào vị trí đoán.
4. Tính tiếng bật từ nơi bắt đầu có năng lượng thật, không tính từ khoảng lặng đầu WAV. attack_db tối đa +1.65 dB cho blast, +0.65 cho drive, +0.90 cho verdict. Nếu từ chính cũng nằm ở đầu, giảm lực bật còn 45% để tránh cộng đúp. Hạ dần sau 95 ms và hết ở khoảng 265 ms. Tăng độ rõ ở dải 2,25 kHz một lượng nhỏ. Giữ giọng trước hiệu ứng, bỏ hoặc dời tiếng va nếu nuốt phụ âm. Đây là các chỉnh trước chuẩn hóa, không cộng các con số này thành độ to của MP4.
5. Khi nghe như thì thầm, đổi cách viết, dấu ngắt, seed và lấy lại câu. Đừng chỉ tăng gain vào hơi thở. Nếu OmniVoice vẫn thiếu lực ở cả ba take, thu lại câu ngắn hơn, đổi seed và chọn bản giọng ổn định. Không bịa thẻ [shout]. Không ép cao độ vì dễ phá dấu hỏi/ngã. Nếu thiếu RAM, giữ file take đã tạo, dùng lại lệnh. Mô hình tạo lời chỉ nạp khi thiếu take và giải phóng trước khi căn mốc. Kiểm âm trên loa điện thoại với AAC thật.
