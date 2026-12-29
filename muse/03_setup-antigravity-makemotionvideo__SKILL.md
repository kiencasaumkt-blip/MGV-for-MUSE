---
name: mgv-remote-setup
description: Cài đầy đủ Motion Video 11.0 trên máy dựng qua Antigravity Remote và xác nhận sẵn sàng.
---

# Thiết lập máy dựng

1. Muse mở https://antigravity.google.com/remote trên Cloud 1. Chọn đúng máy đã kết nối và workspace được chủ kênh cấp. Nếu chưa ghép máy, ghi BLOCKED_REMOTE và chỉ yêu cầu chủ máy kết nối hoặc đăng nhập. Dùng Neon Medium khi có. Lưu ID máy, project và đường dẫn trong cấu hình riêng. Không nhầm với máy Cloud 1 của Muse.
2. Lấy đúng commit của thẻ v5.0 theo bước 00, kiểm SHA đủ 40 ký tự hex. Bảo agent Remote lấy nguồn từ https://github.com/kiencasaumkt-blip/MGV-for-MUSE trên máy dựng. Dùng thư mục ngắn mới. Với Git, dùng git clone --branch v5.0 --depth 1 https://github.com/kiencasaumkt-blip/MGV-for-MUSE.git C:/MGV/src-5.0 rồi kiểm git -C C:/MGV/src-5.0 rev-parse HEAD. Không có Git thì tải mã nguồn ZIP theo SHA, giải nén đủ cả .agents và tìm gốc có verify_bundle.py. Không gửi gói qua chat. Nếu đã có cùng commit và đủ tài sản, dùng lại.
3. Tại gốc gói chạy python verify_bundle.py. Sau đó chạy python verify_bundle.py --install renderer --dest C:/MGV/renderer-5.0 hoặc chọn đường dẫn mới có quyền ghi. Thư mục đích chỉ chứa bộ Motion Video 11.0. Có thể dùng ngay thư mục con Motion-Video-11.0 trong gói đã kiểm. Không mở gốc MGV làm workspace dựng, không cài SKILL.md của Muse lên máy dựng. Không ghi đè bản cũ.
4. Mở workspace có AGENTS.md và VERSION.txt bằng 11.0. S là .agents/skills/motion-video-11-0 tại đây. Đọc SKILL.md, references/01-install.md, 12-run.md, 39-gap5.md và 40-muse.md. Kiểm 245 SFX bằng scripts/spot.py --check. Kiểm FFmpeg, font ThanMD, scripts/drive94.py và quyền Drive riêng của hai đầu. Muse kiểm tra công cụ tạo ảnh và gắn tham chiếu ngay trong chat hiện tại, khả năng tải tệp gốc vào Drive và mở lại đúng URL Remote. Không tiêu lượt khi cài. Đọc đủ 11 trước ca. Không yêu cầu máy dựng có model tạo ảnh.
5. Trên máy Remote đọc director10/11-GPU-101.md, kiểm tra runtime VoiceStudio, GGUF Q2_K và audio.cpp CPU. Chạy python scripts/voice.py --setup. Thiếu thì báo BLOCKED_VOICE, không dùng engine thay thế. Kiểm tra quyền tạo ảnh và Drive, thiếu thì báo BLOCKED_IMAGE.
6. Ghi phiên bản, mã commit, S, số tài sản, kết quả môi trường và cách chuyển file vào cấu hình riêng. Nếu Remote không trả MP4 tải được, dùng Google Drive riêng đã kết nối trên máy dựng hoặc thư mục Drive đồng bộ và đối chiếu ID. Không dùng GitHub làm nơi nhận phim. Nếu không có kênh chuyển file, lưu BLOCKED_TRANSFER và nối lại khi có. Không dựng lại ca đã render.

## Cài và kiểm tra trên máy Remote

Thực hiện trong thư mục skill motion-video-11-0 trên máy dựng đã kết nối. Máy đã có runtime thì giữ nguyên. Trên máy mới, cài Git, Python 3.12, FFmpeg, Chrome và phụ thuộc VoiceStudio backend trong cùng môi trường Python với bộ dựng. Sau khi xem điều kiện sử dụng Fish Audio, chạy lệnh cài riêng nếu cần. Lệnh tải backend đã khóa phiên bản, audio.cpp CPU Windows x64 nếu thiếu và Q2_K. Hỗ trợ dùng sẵn bản audio.cpp CUDA tương thích. Chọn thư mục ghi được trên SSD qua MV11_FISH_HOME. Không tải GGUF qua Drive.

    python scripts/setup_fish5.py --install
    python scripts/remote5.py

Khi cần xác minh đầu cuối, chạy python scripts/remote5.py --test-voice trên đúng máy dựng và nghe WAV mới. Không dùng kết quả trên máy khác thay cho phép thử này. Đọc MGV5.md trước khi chạy. Hãy giữ cùng thư mục dự án và revision khi nối lại phiên.
