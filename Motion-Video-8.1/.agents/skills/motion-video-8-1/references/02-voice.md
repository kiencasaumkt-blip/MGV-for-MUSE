# Từ bản nháp đến lời có diễn xuất

## Đọc để hiểu trước khi rút
Lưu nguyên văn trong source.txt. Xác định ai đang xem, họ gặp tình huống nào, điều gì thay đổi sau khi xem, câu nào chứng minh điều đó. Lập bảng ngắn gồm dữ kiện phải giữ, tên riêng, số, đơn vị, điều kiện, mức chắc chắn và CTA người dùng muốn. Đánh dấu câu có thể rút và chỗ dễ hiểu nhầm. Giữ quan điểm và cách xưng hô. Không biến “có thể” thành “chắc chắn”, không thêm số liệu, lời chứng thực hay hứa hẹn chưa có căn cứ. Đối với lời trích nguyên văn, giữ đúng lời và chỉ biên tập phần dẫn. Nếu người dùng yêu cầu đọc nguyên văn thì tôn trọng.

## Viết lại
1. Viết năm câu mở cho video bán hàng theo 06-sales.md. Với các chủ đề khác, viết ba câu mở khác nhau trong script.md. Một câu chỉ thẳng tình huống quen thuộc, một câu bắt đầu bằng kết quả hoặc mâu thuẫn thật, một câu cho khán giả thử ngay một thao tác. Chọn câu cụ thể nhất, nói được trong một hơi, minh họa được ngay từ F0 và có lời giải trong nội dung. Bỏ “Xin chào”, “Hôm nay mình sẽ…” và câu kéo dài để gây tò mò giả.
2. Lập đường cảm xúc theo ý. Mở móc sự chú ý → đặt vấn đề → đổi góc nhìn → cho thấy ví dụ hoặc bằng chứng → chốt bằng việc làm được hoặc một hình ảnh quay về đầu. Với chuyện kể có thể bắt đầu giữa hành động. Với hướng dẫn cho thấy kết quả ngay rồi mới giải thích. Với chủ đề nhạy cảm, mạnh bằng sự cụ thể, nói bình tĩnh.
3. Mỗi nhịp có một động từ chính, một từ nhấn và một hình gợi được. Xen câu rất ngắn với câu đủ giải thích. Đưa từ đắt về trước hoặc cuối nhịp. Đọc liền mạch, loại câu lặp. Kết trả lời đúng điều đã mở. Không tự thêm “like, follow”. So lại bảng dữ kiện và sửa lệch nghĩa.
4. Chưa có thời lượng thì giữ đủ ý, không kéo dài hoặc ép 12 giây. Dự trù khoảng 3,5–4,5 tiếng Việt/giây để lên kế hoạch, chốt bằng WAV thật. Nếu người dùng giới hạn thời gian, cô đọng ý phụ và thu lại trước khi tăng speed. Kịch bản dài chia chương, giữ giọng và màu thống nhất, thay đổi cỡ cảnh và nhịp theo từng chương, tránh dồn mọi thứ vào một short.

## Đạo diễn giọng OmniVoice
Đọc examples/voice-sales.json khi bán hàng. examples/voice.json là ví dụ trung tính. Viết voice.json mới trong project, UTF-8. Mỗi line có id chuỗi duy nhất, direction (chỉ đạo cho Neon), tts (lời máy đọc), caption (cụm trên hình), stress (nguyên cụm cần nhấn trong tts), speed và after_ms. direction phải cụ thể như “Hạ giọng sau chữ mất, chờ nửa nhịp rồi trả lời”. Ghi emotion theo 20 và 18. Bộ điều khiển dùng emotion, speed, stress và các trường âm lượng, không đọc ghi chú đạo diễn. Hiện thực hóa direction bằng cách chia câu, dấu, tag, tốc độ và khoảng nghỉ. Lưu thêm bản lời sạch trong script.md.

Ưu tiên hook gọi lớn trực tiếp. Chỉ thử một phương án có thẻ khi hợp tình huống. Một tiếng phản ứng có thể chiếm cả nhịp nên luôn nghe lại. Ưu tiên thử một hook có thẻ và một hook nói thẳng. Dùng 'take': 2 (viết dấu ngoặc kép trong JSON) để thu lại cùng lời. Phản ứng phải đúng người nói. Không rải tiếng thở, cười hay ngạc nhiên vào mọi câu. Không dùng tiếng cười trên tin buồn. Nếu tag bị đọc thành tiếng, phát âm lạ hoặc phá câu, thay bằng nhịp nghỉ và thu lại. Không bao giờ đưa tag vào caption, chữ trang trí hoặc phụ đề.

Thẻ gốc của OmniVoice (tối đa 1 thẻ mỗi câu là quy ước biên tập của bộ này)
- [question-oh], [question-ah], [question-en], [question-ei], [question-yi] tạo âm phản ứng nghi vấn. Thử ở khoảnh khắc phát hiện điều lạ. Đây là âm phát ra, không phải lệnh lên giọng cả câu.
- [surprise-oh], [surprise-ah], [surprise-wa], [surprise-yo] cho một phát hiện có lý do. Nếu câu mở cần vào ngay, chuyển thẻ tới bước ngoặt.
- [sigh] khi hụt hẫng, [laughter] khi thực sự vui, [confirmation-en] khi nhận ra, [dissatisfaction-hnn] khi không hài lòng. Tránh [excited], [angry], [whispers], SSML và lời đạo diễn trong ngoặc.
- Câu mở thử speed 1,04–1,10, nghỉ 70–150 ms. Đoạn dẫn 1,00–1,06. Trước tiết lộ thử nghỉ 140–260 ms. Câu chốt 0,94–1,00, đuôi 300–550 ms. Đây là điểm khởi đầu. Có thể mở rất chậm cho câu chuyện căng thẳng. Để mỗi dòng đủ một hơi, tránh tách từng từ gây mất ngữ điệu.
- Viết số, ngày, đơn vị và tên tiếng nước ngoài theo cách đọc trong tts khi cần. Caption giữ chính tả và số chuẩn. Dùng dấu chấm để chốt, dấu phẩy cho ngắt nhỏ, tránh nhiều dấu ba chấm. Khi bắt đầu bị cụt, kiểm tra WAV nguyên trước khi cắt im lặng.

Mặc định dùng profile power ở assets/power.wav. Có thể chọn bright hoặc classic theo 06-sales.md. Script tự chọn giọng và transcript theo profile. assets/anchor.wav chỉ dùng cho classic. Nếu có giọng yêu cầu khác, dùng anchor và anchor_text trong JSON với mẫu được phép sử dụng. Nếu cần giọng mới, tạo một anchor sạch 4–8 giây bằng Voice Design, ví dụ model.generate(text=loi_mau,language="vi",instruct="male, young adult, moderate pitch",num_step=24), lưu 24 kHz và khóa cùng anchor cho mọi câu. Thay giọng toàn bài khi có yêu cầu. Không dựa vào việc trộn instruct với voice_clone_prompt để điều khiển cảm xúc từng câu.

## Chạy và căn nhịp
    & $py "$S/scripts/voice.py"

Đầu ra audio/voice.wav và cues.json. Bộ đệm theo nội dung giúp chỉ thu lại dòng đã sửa. Các lần chạy trước vẫn ở audio/. Giữ lựa chọn cuối trong voice.json. Mặc định CPU, dùng NEON_DEVICE=cuda khi đã xác minh CUDA tương thích. Nếu căn tiếng lỗi, có thể chạy lại --no-align để lấy ranh giới câu thật rồi nghe, kiểm tra dạng sóng và gán mốc nhấn thủ công. Không phỏng đoán thời điểm từng từ rồi ghi là đã đo. ASR là ước lượng, đối chiếu số, dấu, tên riêng và tiếng đệm với bản gốc.
Lấy frame nhấn bằng round(giây thực × 30). Đưa chuyển động vào trước 3–5 frame, chọn điểm ảnh đạt đích trong ±2 frame quanh âm nhấn. Nếu nhân vật đọc sai, lẫn giọng, quá vội, tiếng nền lấn hoặc tag nghe giả, sửa chính dòng đó rồi cập nhật lại toàn bộ mốc sau nó. Khi không có khả năng nghe trực tiếp, dùng ASR, khoảng lặng, waveform và ghi rõ giới hạn.
