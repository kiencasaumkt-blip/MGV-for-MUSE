---
name: mgv-remote-setup
description: Cài đầy đủ Motion Video 8.1 trên máy dựng qua Antigravity Remote và xác nhận sẵn sàng.
---

# Thiết lập máy dựng

1. Muse mở https://antigravity.google.com/remote trên Cloud 1. Chọn đúng máy đã kết nối và workspace được chủ kênh cấp. Nếu chưa ghép máy, ghi BLOCKED_REMOTE và chỉ yêu cầu chủ máy kết nối hoặc đăng nhập. Dùng Neon Medium khi có. Lưu ID máy, project và đường dẫn trong cấu hình riêng. Không nhầm với máy Cloud 1 của Muse.
2. Lấy đúng commit của thẻ v2.0 theo bước 00, kiểm SHA đủ 40 ký tự hex. Bảo agent Remote lấy nguồn từ https://github.com/kiencasaumkt-blip/MGV-for-MUSE trên máy dựng. Dùng thư mục ngắn mới. Với Git, dùng git clone --branch v2.0 --depth 1 https://github.com/kiencasaumkt-blip/MGV-for-MUSE.git C:/MGV/src-2.0 rồi kiểm git -C C:/MGV/src-2.0 rev-parse HEAD. Không có Git thì tải mã nguồn ZIP theo SHA, giải nén đủ cả .agents và tìm gốc có verify_bundle.py. Không gửi gói qua chat. Nếu đã có cùng commit và đủ tài sản, dùng lại.
3. Tại gốc gói chạy python verify_bundle.py. Sau đó chạy python verify_bundle.py --install renderer --dest C:/MGV/renderer-2.0 hoặc chọn đường dẫn mới có quyền ghi. Thư mục đích chỉ chứa bộ Motion Video 8.1. Có thể dùng ngay thư mục con Motion-Video-8.1 trong gói đã kiểm. Không mở gốc MGV làm workspace dựng, không cài SKILL.md của Muse lên máy dựng. Không ghi đè bản cũ.
4. Mở thư mục đích có AGENTS.md và VERSION.txt bằng 8.1. S là đường dẫn tuyệt đối đến .agents/skills/motion-video-8-1 trong đó. Kiểm tên skill, references/36-giong-bong-chuyen-dong.md, assets/power.wav, 244 nguồn SFX và đường dẫn bộ dựng thực tế. Dùng references/01-install.md cùng 12-run.md để cài công cụ còn thiếu và kiểm tra máy, Nano Banana 3, OmniVoice, FFmpeg, trình duyệt và font. Đọc 21 về ThanMD. Giữ dự án, log và bản giao ngoài kho. Chưa đủ phụ thuộc thì ghi đúng phần còn thiếu, không nhận đã sẵn sàng.
5. Ghi phiên bản, mã commit, S, số tài sản, kết quả môi trường và cách chuyển file vào cấu hình riêng. Nếu Remote không trả MP4 tải được, dùng Google Drive riêng đã kết nối trên máy dựng hoặc thư mục Drive đồng bộ và đối chiếu ID. Không dùng GitHub làm nơi nhận phim. Nếu không có kênh chuyển file, lưu BLOCKED_TRANSFER và nối lại khi có. Không dựng lại ca đã render.
