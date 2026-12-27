---
name: mgv-b4-b5-dung-video-antigravity-drive
description: "B4 và B5 của ca MGV. Chuyển lời sang Neon Medium, xuất giọng và SFX qua Remote, kiểm tra MP4 và lưu Drive."
---

# B4–B5 · Dựng và giao đúng tệp

Mở https://antigravity.google.com/remote, chọn máy và dự án đã lưu theo 03, dùng **Neon Medium**. Mỗi mã việc một hội thoại riêng, lưu liên kết và tên dự án ngay. Nếu đã tồn tại, tiếp tục đúng hội thoại. Đọc trọn 11. Tách hai tin A và B, tuyệt đối không gửi cùng lúc. Kiểm mã commit MGV 4.0 và S theo 03. Dùng đúng workspace 9.4, không gọi skill toàn máy cũ.

### Lệnh A · Dừng tại danh sách ảnh

> MGV 4.0 [mã việc], bản [rNN], commit [SHA]. Mở [S]/SKILL.md của motion-video-9-4. Lời B3 [lời sạch], dữ kiện khóa [gói, số token, giá, điều kiện], tư liệu được phép [tệp và nguồn], giới hạn [thời lượng, nguyên văn hay cho phép biên tập]. Giữ đúng chủ đề và dữ kiện. Nếu không chốt lời, cải thiện hook và cách nói. Nếu chốt lời, giữ nguyên văn. Đọc 39 và 37. Dùng Gấp 5 qua VoxCPM2, snap cho câu chặn ngắn, heated cho lỗi, drive cho thao tác, price cho giá và slam để chốt. Không đọc thẻ. Nghe lại câu bị gắn cờ trong review/voice9.json, sửa vấp và mốc từ. Khóa voice.wav và cues.json trước khi dựng. Thời lượng theo lời nếu không có yêu cầu riêng.
>
 > Đọc 38, 26, 27 và 40. Nhận [link 01-input và ánh xạ câu]. Tìm ảnh bổ sung, ghi products9, plan71 và hits9, kiểm nguồn rồi fetch. Chạy drive94.py export [mã việc] [rNN]. Gửi requests.json và từng thư mục ref được liệt kê vào [link 02-requests]. Trả WAITING_MUSE_IMAGES, số lượng, link và ticket. Dừng tại đây, không tự sinh ảnh hoặc dựng trước.

### Muse thực hiện công đoạn hình

Theo 11, tạo ảnh trong chat hiện tại. Xác minh từng tệp gốc và delivery.json trong 03-results, lưu liên kết và trạng thái. Trở lại đúng URL Remote của lệnh A.

### Lệnh B · Nhận ảnh rồi tiếp tục

> Tiếp tục MGV 4.0 [mã việc] [rNN] [SHA] trong dự án cũ. Nhận [link riêng 03-results] gồm [N] ảnh và delivery.json. Tải tệp gốc, chạy drive94.py receive [mã việc] [rNN] --folder [thư mục tải]. Trả review/receipt94.json. Thiếu hoặc sai thì chỉ rõ id, ticket, lý do và chờ IMAGE_FIX. Khi đủ, inspect, kiểm từng ảnh trên ba nền và khớp câu, rồi ready. Báo FILES_RECEIVED và kết quả duyệt, tiếp tục dựng. Đọc mục 41, chữ chính Poppins 84/96/112, dòng phụ 56.
>
> Theo 35–36 và 21–34. Hình chính có chiều sâu, chuyển động liên tục, nền giấy sáng, đỏ và đen trắng. Poppins cho chữ chính. ThanMD trắng nghiêng, không nền, phụ đề đủ lời, một dòng tối đa năm từ, tâm 540 đáy 1432. Giọng và SFX, music=false, gain_db=2.3. Khớp hình và SFX theo từ. Mục tiêu −10,3 LUFS-I, AAC tối đa −1 dBTP.
>
> Theo mục 12, chạy direct9.py sync, plan71.py verify, detail8.py, artcheck.py, text_sync.py và mix.py. Kiểm review/sync9.json, master93.json, sfx-plan.json, sau đó render.py all. Đối chiếu hình, lời, số và mốc phụ đề. Khi thiếu font dùng quy trình CapCut ở 21. Không gửi nền trống, bản thử Manrope hoặc SRT như bản chính. Nếu chưa thể hoàn tất, trả BLOCKED_FONT kèm dự án để nối lại. Tại thư mục phim chạy Python của skill với [S]/scripts/mgv_qc.py [MP4] --job [mã việc], dùng --min-seconds và --max-seconds tương ứng khi được yêu cầu thời lượng khác mặc định. Kiểm lại chính file cuối sau mọi thay đổi.
>
> Trả mã việc, bản, commit, đường dẫn S, phiên bản 9.4, nguồn MP4 tải được, SHA-256, số byte, thông số thật, báo cáo kiểm tra, trạng thái font, xác nhận music_enabled=false, báo cáo SFX, lời đã dùng, mốc bìa và gợi ý nhịp. Không đăng mạng xã hội.

Chỉ đánh dấu RENDERED khi đúng mã việc, đúng bộ dựng và có bản giao hoàn chỉnh. Với BLOCKED_IMAGE, BLOCKED_VOICE, BLOCKED_FONT hoặc thiếu tài nguyên, lưu đường dẫn, trạng thái trả về và bước cần nối tiếp. Không đăng bản nháp, không dựng lại từ đầu.

**Theo dõi.** Ưu tiên tín hiệu hoàn tất. Nếu cần kiểm tra, đọc trạng thái sau 30, 60 rồi 120 giây, sau đó cách khoảng 2 phút khi còn tiến độ. Khi 10 phút không đổi, xem log hoặc hỏi trạng thái trong chính hội thoại. Nếu 30 phút không có tín hiệu mới, lưu chờ và làm phần khác. Không gửi lại lệnh dựng khi chưa biết kết quả. Sau lỗi đã rõ, sửa đúng khâu tối đa hai lượt, tăng rNN, giữ bản cũ và chỉ dùng bản đạt kiểm tra mới nhất.

**Kiểm tra.** Kiểm tra 1080×1920, 30 fps CFR, H.264 Main 4.0, mục tiêu 15 Mbps, BT.709 limited, AAC-LC 44,1 kHz stereo. Bitrate đo được tùy cảnh. Đừng loại clip chỉ vì kích thước. Đọc báo cáo cho đúng bản. FAIL phải sửa trước khi chuyển bước. REVIEW cần tự xem đoạn cảnh báo rồi ghi kết quả. PASS vẫn cần kiểm tra nội dung. Nghe rõ giọng nam và hiệu ứng, xác nhận không có nhạc nền, hình đúng dữ kiện, không sai dấu hoặc che số, không cắt tiếng cuối. Cảnh tối dài được gắn cờ thì xem đoạn đó. Nếu lẫn nhạc hoặc tiếng sai, sửa ở Antigravity rồi kiểm lại. Báo cáo máy không thay được bước xem, nghe và so giá.

**Lưu.** Tên `muse-<ngày>-<mã việc>-rNN.mp4`. Nếu đã ở Drive đúng ID, kích thước và nội dung thì dùng lại. Nếu cần chuyển, tải bản gốc, đối chiếu hash khi công cụ có, nếu không thì khớp tên, số byte, thời lượng, khung đầu và cuối. Tải đúng một lần vào thư mục ngày. Khi Drive còn xử lý preview, kiểm tra bản tải gốc thay vì upload lại. Lưu ID và link riêng, ghi READY. Không đưa bản proxy, video demo hay bản cũ lên Studio.
