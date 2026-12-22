---
name: mgv-remote-setup
description: Cài đầy đủ Makemotionvideo trên máy dựng qua Antigravity Remote và xác nhận sẵn sàng.
---

# Thiết lập máy dựng

1. Muse mở https://antigravity.google.com/remote trên Cloud 1. Chọn đúng máy đã kết nối và workspace được chủ kênh cấp. Nếu chưa ghép máy, ghi BLOCKED_REMOTE và chỉ yêu cầu chủ máy kết nối hoặc đăng nhập. Dùng Neon Medium khi có. Lưu ID máy, project và đường dẫn trong cấu hình riêng. Không nhầm với máy Cloud 1 của Muse.
2. Lấy URL kho từ đường dẫn cài do chủ kênh đưa, khóa commit đầy đủ. Giao cho agent trong Remote thực hiện ở thư mục người dùng, chọn đường dẫn ngắn, ví dụ C:/MGV nếu có quyền. Dùng git clone URL thư-mục-mới rồi git -C thư-mục-mới checkout --detach SHA. Nếu thiếu Git, tải mã nguồn từ GitHub theo đúng SHA, giải nén trọn cây gồm .agents trên máy dựng. Không gửi archive qua chat Muse. Không dùng sparse checkout, không lọc âm thanh. Nếu chuyển phiên bản, chọn thư mục mới và lưu phiên bản ca đang chạy.
3. Mở thư mục Makemotionvideo có AGENTS.md làm workspace dựng. S là đường dẫn tuyệt đối tới .agents/skills/makemotionvideo bên trong. Đối chiếu manifest ở gốc kho bằng python verify_bundle.py, sau đó dùng references/01-install.md và 12-run.md ở S để cài phần còn thiếu và kiểm tra môi trường. Dùng bản workspace 5.0.1 khi máy có skill cũ. Chỉ cài công cụ trên máy dựng. Chọn thư mục xuất riêng ngoài kho cho dự án, media, log và bản giao. Không commit dữ liệu vận hành.
4. Ghi phiên bản, mã commit, S, số tài sản, kết quả môi trường và cách chuyển file vào cấu hình riêng. Nếu Remote không trả MP4 tải được, dùng Google Drive riêng đã kết nối trên máy dựng hoặc thư mục Drive đồng bộ và đối chiếu ID. Không dùng GitHub làm nơi nhận phim. Nếu không có kênh chuyển file, lưu BLOCKED_TRANSFER và nối lại khi có. Không dựng lại ca đã render.
