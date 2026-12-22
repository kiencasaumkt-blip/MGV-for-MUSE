---
name: mgv-b4-b5-dung-video-antigravity-drive
description: "B4 và B5 của ca MGV. Chuyển lời sang Neon Medium, xuất giọng và SFX qua Remote, kiểm tra MP4 và lưu Drive."
---

# B4–B5 · Dựng và giao đúng tệp

Mở https://antigravity.google.com/remote, chọn máy và dự án đã lưu theo 03, dùng **Neon Medium**. Mỗi mã việc một hội thoại riêng, lưu liên kết và tên dự án ngay. Nếu đã tồn tại, tiếp tục đúng hội thoại. Gửi phần sau với biến thật. Dùng SKILL.md tại S nếu không có lệnh /makemotionvideo.

> /makemotionvideo — MGV [mã việc], bản [rNN]. Dùng bộ tại [S]. Dữ liệu cố định gồm [gói, loại, số token, giá cá, điều kiện], [điểm cần chứng minh và tư liệu có quyền], [lời B3]. Giữ nội dung đã biên tập, không viết lại toàn bài. Chỉ ngắt nhịp và chỉnh nhẹ để đọc tự nhiên nếu được phép. Đặt chỉ dẫn diễn xuất ở bản thu riêng. Không đọc tên thẻ, không thay giá. Dùng OmniVoice male, mở bất ngờ rõ chữ, hạ nhịp để chứng minh rồi nâng năng lượng ở CTA. Ưu tiên khoảng 40 giây, 30–48 giây nếu không có yêu cầu khác.
>
> Đọc 15, 16, 17 trong references. Chọn một không gian chủ đạo, máy di chuyển theo hành động, so sánh giữ cùng người và góc. Áp dụng bóng chữ 5.0.1, nhóm trên xuống 16 px, phụ đề dưới lên 16 px. Dùng kho sfx5 với hook phù hợp, dành khoảng nghỉ. music=false, giọng và SFX duy nhất, gain mặc định +1 dB đã có trong spot.py. Chạy đầy đủ artcheck, text_sync, mix và kiểm MP4. Trả music_enabled=false và gợi ý nhịp cho Muse.
>
> Xuất đúng chuẩn 1221 bằng render.py all. Từ thư mục phim, dùng Python của skill chạy scripts/mgv_qc.py tại S với đường dẫn MP4 và --job [mã việc]. Đọc báo cáo, tự kiểm hình, nghe đầu–giữa–cuối, sửa lỗi. Trả MP4 bản cuối có thể tải, mã việc, bản, SHA-256, số byte, thông số thực, kết quả kiểm tra, báo cáo SFX và xác nhận không nhạc, lời cuối và mốc bìa. Chỉ giao thành phẩm cho Muse. Không đăng mạng xã hội.

**Theo dõi.** Ưu tiên tín hiệu hoàn tất. Nếu cần kiểm tra, đọc trạng thái sau 30, 60 rồi 120 giây, sau đó cách khoảng 2 phút khi còn tiến độ. Khi 10 phút không đổi, xem log hoặc hỏi trạng thái trong chính hội thoại. Nếu 30 phút không có tín hiệu mới, lưu chờ và làm phần khác. Không gửi lại lệnh dựng khi chưa biết kết quả. Sau lỗi đã rõ, sửa đúng khâu tối đa hai lượt, tăng rNN, giữ bản cũ và chỉ dùng bản đạt kiểm tra mới nhất.

**Kiểm tra.** Kiểm tra 1080×1920, 30 fps CFR, H.264 Main 4.0, mục tiêu 15 Mbps, BT.709 limited, AAC-LC 44,1 kHz stereo. Bitrate đo được tùy cảnh. Đừng loại clip chỉ vì kích thước. Đọc báo cáo cho đúng bản. FAIL phải sửa trước khi chuyển bước. REVIEW cần tự xem đoạn cảnh báo rồi ghi kết quả. PASS vẫn cần kiểm tra nội dung. Nghe rõ giọng nam và hiệu ứng, xác nhận không có nhạc nền, hình đúng dữ kiện, không sai dấu hoặc che số, không cắt tiếng cuối. Cảnh tối dài được gắn cờ thì xem đoạn đó. Nếu lẫn nhạc hoặc tiếng sai, sửa ở Antigravity rồi kiểm lại. Báo cáo máy không thay được bước xem, nghe và so giá.

**Lưu.** Tên `muse-<ngày>-<mã việc>-rNN.mp4`. Nếu đã ở Drive đúng ID, kích thước và nội dung thì dùng lại. Nếu cần chuyển, tải bản gốc, đối chiếu hash khi công cụ có, nếu không thì khớp tên, số byte, thời lượng, khung đầu và cuối. Tải đúng một lần vào thư mục ngày. Khi Drive còn xử lý preview, kiểm tra bản tải gốc thay vì upload lại. Lưu ID và link riêng, ghi READY. Không đưa bản proxy, video demo hay bản cũ lên Studio.
