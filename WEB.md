## Antigravity Remote trên web

Chọn **Remote Agents** trên [Antigravity Web](https://antigravity.google.com/remote) theo [tài liệu Google](https://antigravity.google/docs/remote-agents/). Dùng một dự án Remote riêng, cùng hội thoại cho hai lượt A và B. Mọi lệnh chạy trong môi trường Google quản lý. Không dùng Remote Control, không ghép laptop, không dùng ổ D của máy cá nhân. Không đưa token hoặc dữ liệu khách vào repo.

Gửi cho Neon Medium yêu cầu sau khi tạo dự án.

> Lấy MGV-for-MUSE v5.0 từ GitHub trong Remote Agent. Đọc WEB.md, kiểm gói rồi chạy thiết lập Linux trong dự án. Chỉ dùng VoiceStudio Fish Drama 3. Kiểm tra có đủ đĩa, bộ nhớ, khả năng tải mô hình và chạy Chromium. Nếu chưa sẵn sàng, báo bước lỗi và dừng trước khi dựng. Không đăng.

### Lệnh trong terminal của Remote Agent
Nếu đã gắn repo thì dùng bản checkout đúng commit v5.0, bỏ bước clone. Với ca mới trên máy Linux x86-64, dùng Python 3.12, git, uv, npm, curl và cmake. Cần chỗ cho trọng số 17,05 GB, runtime, cache và video. Dành khoảng 30 GiB khi cài mới. Đọc điều kiện Fish Audio trước khi tải. Runtime mặc định nằm ngoài repo. Chạy lần đầu từ thư mục gốc MGV.

    python3 verify_bundle.py
    export S="$PWD/Motion-Video-11.0/.agents/skills/motion-video-11-0"
    export MV11_FISH_HOME="$HOME/.cache/MGV/Fish3"
    export MV11_FETCH_WINDOW=390 MV11_WINDOW=480
    bash "$S/scripts/cloud5.sh" --install   # lặp lại khi có mã 75
    source "$MV11_FISH_HOME/activate.sh"
    python "$S/scripts/remote5.py" --test-voice

Chỉ chạy thử khi xác minh giọng, nghe WAV và đọc cờ review. Nếu chỉ cài thì bỏ dòng test. Lần sau khôi phục S, MV11_FISH_HOME và source activate.sh trong mỗi shell, chạy remote5.py khi cần. Dùng thư mục công việc ngoài repo. Lưu giọng đã duyệt, cues, JSON, ảnh đã xử lý và MP4 vào Drive riêng trước khi môi trường bị thu hồi. Kiểm tra tệp thực mỗi lần nối lại, không giả định cache tồn tại giữa hai dự án.

Script cài riêng môi trường Python, FFmpeg, FFprobe và Chromium headless, thử audio.cpp CPU portable có kiểm hash, tự biên dịch v0.9.7 khi binary không hợp glibc. Nếu thiếu thư viện hệ thống, xác minh quyền trước khi cài. Không tải weights cùng lúc với render. Khi tải bị chặn hoặc không đủ tài nguyên, báo BLOCKED_VOICE kèm lỗi thực, không đổi model hoặc lén dùng máy cá nhân. Không đưa model vào GitHub. Dùng [hướng dẫn Muse](Motion-Video-11.0/.agents/skills/motion-video-11-0/MGV5.md) cho hai lượt giao ảnh.

### Tiếp tục khi bị ngắt
Nếu lệnh cài kết thúc sớm, xem fetch.log trong MV11_FISH_HOME và trạng thái tiến trình trước khi chạy lại. Tải song song tối đa bốn phần 16 MiB, kiểm dải byte, lưu trạng thái sau từng phần. Chạy lại cùng lệnh và cùng thư mục để tiếp tục. Không xóa tệp đang tải. Sau khi đủ, kiểm SHA-256 trước khi đổi tên. Đừng ghi môi trường ảo hay model vào Git. Theo dõi qua tác vụ nền của Remote thay vì giữ một lệnh chờ quá giới hạn thời gian.

Để kiểm tra kết xuất mà không phải thu lại, thay WAV bằng đường dẫn audio/voice.wav từ bài kiểm tra một câu, chọn tên MP4 chưa tồn tại. Lệnh sau dùng đúng mã vẽ của press99, font, phụ đề và âm thanh, xuất 30 khung thử. Không dùng làm phim giao khách.

    python "$S/scripts/cloud_video5.py" WAV check5.mp4

### Cửa sổ lệnh 600 giây
Trong môi trường có giới hạn 600 giây, chạy các bước riêng. Khi thấy RESUME_DOWNLOAD hoặc RESUME_SETUP và mã 75, chạy lại lệnh cài cùng biến môi trường, không chuyển sang thử giọng cho tới khi cài xong. Khi RESUME_VOICE, gọi lại voice.py ở cùng thư mục công việc. Khi mở shell mới cần xuất lại MV11_WINDOW=480. Bộ dựng ước lượng thời gian câu kế theo các câu đã hoàn tất, kết thúc lô trước giới hạn nếu cần. Một câu quá dài vẫn có thể vượt thời gian. Không hủy lệnh còn chạy. Chỉ đặt hai biến bằng 0 khi phiên cho phép một lệnh dài. Khi giám sát, ghi log vào tệp trong dự án, không chuyển stdout qua tee của phiên khác.
