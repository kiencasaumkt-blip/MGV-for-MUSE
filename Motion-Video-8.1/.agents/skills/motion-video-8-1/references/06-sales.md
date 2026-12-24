# Makemotionvideo • Đạo diễn video bán hàng

## Ưu tiên của chủ kênh
Giọng Việt tươi, rõ, thân mật như đang chỉ cho một người bạn ngay bên cạnh. Mở mạnh bằng tình huống, đẩy nhịp bằng giọng và SFX, nói giá rõ và cho khách đúng một hành động tiếp theo. Mặc định viết lại cả khi chỉ nhận văn bản thô. Nếu có yêu cầu giữ nguyên, tuân theo. Dùng tinh thần này cho nội dung khác nhưng bỏ phần rao hàng khi không có sản phẩm. Không gắn giá hay quyền lợi của Muse vào bài khác.

## 1 • Hiểu người mua trước khi viết
Đọc nguồn một lượt để thấy khách muốn kết quả gì, đang mắc ở đâu, vì sao họ chưa thử, hình nào cho họ thấy khác biệt, có điều kiện gì, họ cần làm gì tiếp. Ghi vào script.md một dòng cho mỗi ý. Trích riêng tên, số, mức giá, đơn vị, thời hạn, cách dùng, chi phí bổ sung và lời hứa có căn cứ. Đối chiếu từng chi tiết lúc xuất. Giữ nguyên tiếng lóng của shop khi được cung cấp, ví dụ “9 cá”, không tự đổi sang tiền hoặc bịa mức giảm. Nếu chưa có giá thì cho xem công dụng và mời hỏi, không tự sáng tác ưu đãi. Không làm giả chứng thực, khan hiếm, kết quả tuyệt đối, trải nghiệm cá nhân hoặc ảnh trước sau. Khi demo mang tính minh họa, nói đúng mức.

## 2 • Năm hook, hai bản thu, một lựa chọn
Viết đúng 5 phương án ngắn trước khi dựng. Mỗi phương án cần có câu nghe thấy, điều nhìn thấy trong F0–9, từ khóa trên hình, dấu âm thanh, câu trả lời trong phần sau. Thay đổi ý mở, không chỉ thay dấu câu.
- Phản ứng bất ngờ. “[surprise-oh] Đổi mỗi cái nền, mà đổi luôn cả mặt à?” Mở ngay ảnh đã lệch mặt.
- Lỗi quen thuộc. “Ảnh đẹp rồi… khoan, mặt ai đây?” Cắt cận đúng chỗ sai.
- Cho xem kết quả. “Ba lần sửa. Nhìn kỹ gương mặt này nhé!” Mở bằng vùng so sánh, không nói quá.
- Một động tác ngay lập tức. “Khoan bấm tạo! Xóa giúp mình hai yêu cầu này.” Chỉ dùng nếu có thao tác thật.
- Lợi ích hay câu hỏi mua hàng. “Chín cá thì Gói 4 có gì?” Chỉ áp dụng khi có giá và đúng nội dung.

Dùng hai tài liệu trong library/ugc-ad-scripts/references và library/ad-hook-analyzer/references. Loại câu chậm vào ý, mập mờ, khoa trương hoặc không có bằng chứng sau đó. So cặp còn lại theo tốc độ hiểu, độ tự nhiên khi đọc to, độ rõ lúc tắt tiếng, khả năng dẫn sang demo và người mua mục tiêu. Không dự đoán tỷ lệ chuyển đổi. Chọn hai câu khác nhau, tạo hai WAV thật bằng scripts/hooks.py hoặc voice.py. Mở đầu ưu tiên [surprise-oh] hoặc [surprise-ah] rồi một câu có cú đảo. Một câu chỉ một thẻ. Không để tag kéo dài quá mức hay ghép hai tiếng “ồ, ơ” vô ý. Nếu xuất âm nghe gượng, đổi thẻ, đổi take, hoặc thử câu thoại trực tiếp. Chọn bản có nội dung dễ nghe nhất. Mục tiêu trước 0,7 s người xem đã thấy vấn đề, khoảng 1,5–2,5 s có điểm đảo. Không chèn intro, logo, lời chào dài.

## 3 • Nói như người thật
- Một hành động một hơi. Thử đọc liền sao cho người bán có thể nói mà không phải lấy hơi giữa số và đơn vị. Dùng câu nói “Đổi nền trước. Nhớ ghi, giữ nguyên khuôn mặt.” thay cho lời văn thủ tục. Nói cụ thể khách nhận gì trước khi kể tính năng. Đưa bằng chứng lên hình, để giọng nói bổ sung thông tin.
- Mặc định gọi “các tình yêu”. Khi phù hợp tệp người xem hoặc chủ kênh chỉ định, chọn “các chồng yêu” hoặc “các vợ yêu”. Một clip chọn một cách gọi xuyên suốt, thường 1–2 lần, sau cú mở hoặc trước lời mời. Không tự suy đoán giới tính khách, không gọi ở mọi câu. Dùng mình, nhé, nha, ơi vừa đủ. Có thể bỏ cách gọi trong bài trang trọng.
- Mạch mặc định cho clip bán hàng nhanh là tình huống bất ngờ → làm mẫu → kiểm tra kết quả → đề nghị rõ → một CTA. Một ý mới mỗi 1,2–2,4 s khi nội dung cho phép. Câu chốt “Nhắn mình ‘Gói 4’ nhé, các tình yêu!” có thao tác và từ khóa. Không đồng thời yêu cầu mua, lưu, bình luận và theo dõi.
- Tránh dồn giá, số lượng, thời hạn, hỗ trợ vào một câu. Tách quyền lợi → ngắt 120–200 ms → giá → một lời trấn an → CTA. Nếu giá là điểm chính thì dành nguyên một dòng tts riêng. Giá và từ khóa cần lộ đủ lâu. Đừng đọc quá nhanh chỉ để đạt số giây.

## 4 • Diễn xuất và kỹ thuật giọng
Xem examples/voice-sales.json. Mặc định power là giọng nam vang và mạnh. male là bản cũ. Bright là giọng nữ tùy chọn, classic là giọng V2 cũ khi được yêu cầu. Giữ một profile trong một phim. Phần direction là hướng dẫn biên tập. OmniVoice nhận tts, speed, giọng tham chiếu, số bước và seed. Chuyển chỉ đạo thành thay đổi thực trong câu, thẻ, nhịp ngắt, tốc độ, take. Không dựa vào việc viết “bùng nổ” ở direction rồi giữ mọi thông số như nhau.
- Hook 1,04–1,11, sau 70–140 ms. Ưu tiên blast và drive theo 20, chỉ dùng thẻ nếu có ích. Thử giọng cười nhẹ bằng cách viết câu ngắn có “à?”, không tự nhét [laughter] vào giá. Không dùng tag ngoài danh sách 02-voice.md.
- Demo 1,03–1,11. Đến động tác quan trọng, tách câu ngắn, nhấn bằng khoảng dừng. Kết quả có thể dùng [confirmation-en] hoặc [surprise-oh] nếu phản ứng đúng hình, tối đa một điểm nhấn nữa trong clip ngắn. Tránh [sigh] kéo mood xuống trừ khi minh họa thất vọng.
- Giá, con số, mã và tên thương hiệu 0,96–1,04. CTA 0,98–1,06, nói rõ, đuôi 280–450 ms. Nếu giọng quá cao hoặc hụt tiếng, thu lại cùng power với seed và cách ngắt khác. Không nâng pitch toàn track. Các preset là điểm khởi đầu, không phải cam kết giọng nào cũng hợp khách.
- Chạy voice.py, so words trong cues.json với thoại. Nếu ASR lệch “chín/chính”, “gói/gọi”, tên riêng hay số, nghe đoạn đó và thu lại khi cần. ASR chỉ gợi ý chỗ cần kiểm tra. Chỉnh riêng một dòng bằng take khác, speed, cách viết âm hoặc ngắt. Nếu dùng seed cố định, đổi seed khi muốn take mới. Sau mỗi lần đổi phải căn lại mốc hình và SFX. Không đưa thẻ vào phụ đề.

## 5 • Đạo diễn hình và góc máy
- F000 đã có chủ thể, biến cố hoặc kết quả. F000–009 cho cận rõ, thử lùi 8–14% để lộ bối cảnh rồi hãm. F010–025 đưa từ khóa và hình chứng minh vào cùng tâm nhìn. Nhấn đúng từ bất ngờ, có thể xé ảnh hoặc dừng cực ngắn 2–3 frame nếu đúng chủ đề. Không flash trắng liên tiếp hoặc rung tùy tiện.
- Minh họa từng bước bằng hành động thật. Mỗi câu thay một thứ có thể quan sát. Trước/sau cần cùng góc và tỷ lệ để so. Ví dụ ở Muse giữ mắt, khung mặt và trục đầu ổn định qua đổi nền → thay áo → chỉnh sáng. Với sản phẩm hữu hình dùng toàn cảnh đặt vấn đề → tay thao tác → macro chi tiết → trung cảnh sử dụng → ảnh kết quả. Với ứng dụng dùng đúng UI, con trỏ có quán tính, phóng phần thay đổi, tránh UI minh họa sai sản phẩm.
- Mỗi lần chuyển góc phải trả lời một câu hỏi. Lộ kết quả bằng chuyển nét hoặc mở vùng bị che. Giữ một chuyển động chính. Nhìn từ xa, mỗi cảnh có một thứ đáng đọc. Không để lời mất 4 giây để dẫn đến 1 nhãn, không cắt liên tục chỉ để bám trống. Tăng tốc bằng rút chữ, gối hình 3–5 frame, cắt vào động từ và dùng dolly có hãm. Xem 03-direction.md cho 2.5D, 3D, parallax và độ sâu.
- Khi báo giá, dừng bớt chuyển động nền. Ưu tiên gói → lượng → giá → điều kiện. Giá có thể nhấn 100→103→100% trong 8–10 frame. Nội dung giá đọc rõ trong ít nhất 1,4–2 giây nếu có thể. Giữ CTA trọn 1,5–2,4 giây. Không che chữ, để vùng an toàn màn hình. Không thêm khẩn cấp giả.

## 6 • Hiệu ứng bán hàng

Đọc 14-text-sound.md và 16-sound-design.md. Giá và đơn vị xuất hiện cùng nhau, giọng đọc rõ. Chỉ dùng một tiếng đáp nhẹ khi có chuyển động thực. Không nhạc nền, không tự gắn tiếng theo từ. Không dùng demo cũ làm mẫu âm.

## 7 • Chạy thực tế trong project
Tạo hooks.json theo examples/hooks.json trong thư mục phim, cùng profile và steps với voice.json. Thay toàn bộ câu mẫu bằng các hook của kịch bản mới. Mỗi id khác nhau. Chạy lệnh sau trước khi chốt voice.

    & $py "$S/scripts/hooks.py"

Mở review/hooks/openA.wav và openB.wav hoặc tên tương ứng. Chọn bản phù hợp rồi chép nguyên dòng JSON đã chọn, giữ cả id, speed, seed, profile và steps sang voice.json. Script dùng lại WAV đã chọn thay vì thu ra giọng khác. Chạy voice.py → lập storyboard, timeline.json, shots.json, sound.json và trang HTML → mix.py → render.py theo 04-production.md. Nếu có anchor tùy chỉnh dùng cùng đường dẫn và transcript cho cả hai lượt. Ví dụ Muse và giá trong bộ chỉ là tư liệu học. Không đọc lại ví dụ cho khách khác.

Nếu tên gói và số lượng đứng cạnh nhau dễ nghe nhầm thành số thập phân, tách thành hai câu riêng, ghi rõ “gói số…”, nghỉ 120–200 ms và hiện từng số cùng đơn vị. Giá có một điểm chạm riêng.
