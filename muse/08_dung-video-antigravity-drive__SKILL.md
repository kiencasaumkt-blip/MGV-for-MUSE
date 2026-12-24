---
name: mgv-b4-b5-dung-video-antigravity-drive
description: "B4 và B5 của ca MGV. Chuyển lời sang Neon Medium, xuất giọng và SFX qua Remote, kiểm tra MP4 và lưu Drive."
---

# B4–B5 · Dựng và giao đúng tệp

Mở https://antigravity.google.com/remote, chọn máy và dự án đã lưu theo 03, dùng **Neon Medium**. Mỗi mã việc một hội thoại riêng, lưu liên kết và tên dự án ngay. Nếu đã tồn tại, tiếp tục đúng hội thoại. Gửi phần sau với biến thật. Kiểm mã commit MGV 2.0 và S theo 03. Dùng đúng workspace 8.1, không gọi skill toàn máy cũ.

> MGV 2.0 [mã việc], bản [rNN], commit [SHA]. Mở [S]/SKILL.md của motion-video-8-1. Lời B3 [lời sạch], dữ kiện khóa [gói, số token, giá, điều kiện], tư liệu được phép [tệp và nguồn], giới hạn [thời lượng, nguyên văn hay cho phép biên tập]. Giữ đúng chủ đề và dữ kiện. Nếu không chốt lời, cải thiện hook và cách nói. Nếu chốt lời, giữ nguyên văn. Thử ba cách diễn, dùng power, delivery81 heated theo mục 36. Chọn snap, challenge, heated và slam theo ngữ cảnh. Giữ phần chứng minh, điều kiện và giá rõ. Không đọc thẻ. Mặc định khoảng 40 giây trong 30–48 giây.
>
> Đọc 36, 35 rồi 26–34, 21 và 12. Lập bảng cảnh theo lời, tìm đủ tư liệu hợp lệ, dùng Nano Banana 3 cho ảnh minh họa theo 27. Tách riêng bằng chứng thật. Giữ nền giấy sáng, điểm đỏ, ảnh đơn sắc, Poppins cho chữ lớn, shader và vùng nét theo vật. Từng ảnh luôn trôi nhẹ, nhanh hơn vừa phải khi nối cảnh. Bóng chữ trang trí và bóng vật dài dần chỉ thỉnh thoảng. Wipe, iris, fold khoảng 5–15% lần chuyển. Không cộng lại khoảng lề. Phụ đề đủ lời, ThanMD trắng nghiêng, không nền, gõ theo tiếng, tối đa năm từ, tâm 540 đáy 1394. Giọng và SFX, music=false. Dùng mục 15–16 và 36, không thêm nhạc ở máy dựng.
>
> Chạy kiểm tra và dựng theo 12, 34–36 gồm plan71, artcheck, text_sync, mix, render.py all, xem review/travel81.json, lighting8.json, motion71.json, cadence71.json và delivery6.json. Đối chiếu hình, lời, số và mốc phụ đề. Khi thiếu font dùng quy trình CapCut ở 21. Không gửi nền trống, bản thử Manrope hoặc SRT như bản chính. Nếu chưa thể hoàn tất, trả BLOCKED_FONT kèm dự án để nối lại. Tại thư mục phim chạy Python của skill với [S]/scripts/mgv_qc.py [MP4] --job [mã việc], dùng --min-seconds và --max-seconds tương ứng khi được yêu cầu thời lượng khác mặc định. Kiểm lại chính file cuối sau mọi thay đổi.
>
> Trả mã việc, bản, commit, đường dẫn S, phiên bản 8.1, nguồn MP4 tải được, SHA-256, số byte, thông số thật, báo cáo kiểm tra, trạng thái font, xác nhận music_enabled=false, báo cáo SFX, lời đã dùng, mốc bìa và gợi ý nhịp. Không đăng mạng xã hội.

Chỉ đánh dấu RENDERED khi đúng mã việc, đúng bộ dựng và có bản giao hoàn chỉnh. Với BLOCKED_FONT hoặc thiếu tài nguyên, lưu đường dẫn, trạng thái trả về và bước cần nối tiếp. Không đăng bản nháp, không dựng lại từ đầu.

**Theo dõi.** Ưu tiên tín hiệu hoàn tất. Nếu cần kiểm tra, đọc trạng thái sau 30, 60 rồi 120 giây, sau đó cách khoảng 2 phút khi còn tiến độ. Khi 10 phút không đổi, xem log hoặc hỏi trạng thái trong chính hội thoại. Nếu 30 phút không có tín hiệu mới, lưu chờ và làm phần khác. Không gửi lại lệnh dựng khi chưa biết kết quả. Sau lỗi đã rõ, sửa đúng khâu tối đa hai lượt, tăng rNN, giữ bản cũ và chỉ dùng bản đạt kiểm tra mới nhất.

**Kiểm tra.** Kiểm tra 1080×1920, 30 fps CFR, H.264 Main 4.0, mục tiêu 15 Mbps, BT.709 limited, AAC-LC 44,1 kHz stereo. Bitrate đo được tùy cảnh. Đừng loại clip chỉ vì kích thước. Đọc báo cáo cho đúng bản. FAIL phải sửa trước khi chuyển bước. REVIEW cần tự xem đoạn cảnh báo rồi ghi kết quả. PASS vẫn cần kiểm tra nội dung. Nghe rõ giọng nam và hiệu ứng, xác nhận không có nhạc nền, hình đúng dữ kiện, không sai dấu hoặc che số, không cắt tiếng cuối. Cảnh tối dài được gắn cờ thì xem đoạn đó. Nếu lẫn nhạc hoặc tiếng sai, sửa ở Antigravity rồi kiểm lại. Báo cáo máy không thay được bước xem, nghe và so giá.

**Lưu.** Tên `muse-<ngày>-<mã việc>-rNN.mp4`. Nếu đã ở Drive đúng ID, kích thước và nội dung thì dùng lại. Nếu cần chuyển, tải bản gốc, đối chiếu hash khi công cụ có, nếu không thì khớp tên, số byte, thời lượng, khung đầu và cuối. Tải đúng một lần vào thư mục ngày. Khi Drive còn xử lý preview, kiểm tra bản tải gốc thay vì upload lại. Lưu ID và link riêng, ghi READY. Không đưa bản proxy, video demo hay bản cũ lên Studio.
