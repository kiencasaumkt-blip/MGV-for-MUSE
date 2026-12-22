# Biên tập lời, diễn xuất nam và âm thanh mở đầu

## Lời phải khiến người xem muốn thấy khung kế tiếp

Đầu vào là tư liệu. Tách dữ kiện, lợi ích đã chứng minh, điều kiện giá và phần còn nghi ngờ. Không biến một câu hỏi thành sự thật. Đừng tự suy ra dùng nhiều thì chắc chắn tốn bao nhiêu, không bịa khan hiếm. Bỏ mở bài “Ôi các tình yêu ơi, hôm nay…”. Đưa ngay điều trái kỳ vọng, hậu quả hoặc chi tiết đáng kiểm tra. Xưng hô thân mật sau khi người xem đã biết lý do ở lại.

Tự viết 5 câu mở khác cơ chế. Ví dụ cho chủ đề giữ mặt khi đổi phông, chỉ dùng nếu đúng với demo.

- Nghịch lý — “Đổi nền thôi, sao đổi luôn mặt?”
- Chỉ điểm — “Nhìn vào mắt trái, thấy khác chưa?”
- Kết quả trước — “Hai nền khác nhau. Còn gương mặt thì sao?”
- Vào thẳng thao tác — “Dừng ở khung này. Phóng to lên!”
- Gợi phép thử — “Bạn nhận ra tấm nào vừa bị đổi mặt không?”

Chấm mỗi câu từ 0 đến 2 theo năm điểm — nghe 1 giây hiểu vấn đề, chứng minh bằng hình, có lý do xem tiếp, tự nhiên khi nói thật, đúng dữ kiện. Loại câu sai dù tổng cao. Thu hai ứng viên có nhịp khác nhau bằng hooks.py. Kiểm độ rõ phụ âm đầu, nghe trên loa nhỏ, xem hình mở có trả đúng lời hứa không. Chọn một, giữ nguyên seed, profile, id, speed, steps khi chuyển sang voice.json. Không ghép cả hai câu mở.

## Giọng mặc định và diễn xuất

Dùng OmniVoice tiếng Việt **male**, giọng nam tổng hợp đã có anchor assets/male.wav. Ghi profile trong cả hooks.json và voice.json. Dùng cùng một giọng xuyên suốt. Không đổi giới tính vì một ví dụ trong thư viện. Không dùng giọng người sáng tạo tham khảo. Chỉ dùng giọng khác theo yêu cầu cụ thể.

- Hook A có thể dùng [surprise-ah] ngay trước câu như người vừa phát hiện điều gì. Hook B vào thẳng động từ không thẻ. Nếu phát âm “à” quá lâu, bỏ thẻ. 1,05–1,11×, ngắt 70–140 ms sau điểm đảo. Viết direction để giải thích nhịp, còn TTS chỉ nhận tts, tốc độ, thẻ, mẫu giọng và seed. Không dùng [angry], [shock], [excited] hoặc đọc chỉ dẫn sân khấu.
- Đoạn giải thích hạ một mức, giữ sáng bằng câu ngắn, nhấn từ hữu ích và bỏ từ đệm. Dùng nghỉ 110–180 ms trước kết quả. Giá, tên riêng, số, thời hạn ở 0,97–1,03×. CTA là một hành động, cuối còn 280–420 ms. Không hét đều toàn bài. Nghe so giọng đầu–giữa–cuối và tạo lại câu nghe khác nhân vật.
- Câu thao tác đồng bộ trực tiếp theo cues.json. Nếu nghe không được, dùng ASR và so transcript, xem waveform, ghi rõ giới hạn. Không coi ASR nhầm tên riêng là bằng chứng duy nhất. Rà cả âm lọt thẻ, cắt âm đầu, hụt hơi và chữ “tỷ / triệu / cá”. Nếu đổi giọng hoặc tốc độ phải làm lại cue, timeline và mix.

## Bài học từ ba đoạn mở của Quạ HD

Phân tích hình và tín hiệu bản trộn, không có stem riêng. Mốc là ước lượng, đỉnh tần cao có thể gồm cả phụ âm. Tham khảo cách đặt điểm nhấn, không lấy tiếng của kênh để dùng lại.

- [Cách chèn Sound Effects](https://www.tiktok.com/@quahd/video/7697298099387026696). Nhân vật lao vào hình và chỉ vào máy từ đầu. Khoảng 2,2 giây hình chuyển gần đơn sắc với công tắc SFX tắt, chữ nhấn xuất hiện khi nói cảm giác thiếu. Khoảng 4,7–5 giây máy đẩy cận để đổi trạng thái, vùng 7 giây có cụm đỉnh cao tần rõ hơn. Dùng tương phản “thiếu → có” để người xem tự cảm được sự khác biệt. Đừng đánh chuông đều xuyên suốt.
- [Thử bốn công cụ xử lý giọng](https://www.tiktok.com/@quahd/video/7652379123142233345). Đầu clip là khuôn mặt rất gần có nhòe rồi lùi nhanh. Hai cụm chữ đỏ và xanh đổi nghĩa ở khoảng 2–3 giây. Có đỉnh cao tần gần 0,06 và 2,42 giây. Đặt một nhấn đầu, để người xem nghe vấn đề, đánh dấu thao tác sửa bằng màu và âm khác.
- [Hiệu ứng tan biến](https://www.tiktok.com/@quahd/video/7536796476983315730). Đưa ngay tấm ảnh vào cận, nhân vật trong ảnh vỡ thành hạt đỏ khoảng giây 1, đến khoảng 2,3 giây mới chuyển về giải thích. Có đỉnh cao tần khoảng 0,04 và 1,22 giây. Cho hiệu quả xuất hiện trước lời hướng dẫn. Khi hạt vỡ, chọn âm ngắn có texture ăn theo vật liệu thay vì tiếng bấm nút chung chung.



## Phối bản 5

Dùng 16-sound-design.md và 14-text-sound.md. Giữ giọng nam và khoảng thở. Chọn âm trên hình thật. Không nhạc nền.
