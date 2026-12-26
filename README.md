# MGV 3.0 cho Muse

Muse điều phối từ kịch bản đến Drive và TikTok. Antigravity Remote dựng bằng **Motion Video 9.3**. Cả ba phiên bản đều công khai.

| Phiên bản | Bộ dựng | Mã nguồn | Tải về |
|---|---|---|---|
| **MGV 3.0** | Motion Video 9.3 | [Mở bản 3.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v3.0) | [ZIP 3.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/releases/download/v3.0/MGV-3.0.zip) |
| MGV 2.0 | Motion Video 8.1 | [Mở bản 2.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v2.0) | [ZIP 2.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/releases/download/v2.0/MGV-2.0.zip) |
| MGV 1.0 | Makemotionvideo 5.0.1 | [Mở bản gốc](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v1.0) | [ZIP 1.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/archive/refs/tags/v1.0.zip) |

## Cài bằng một tin nhắn

> Cài MGV 3.0 từ https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v3.0

Muse đọc [SKILL.md](SKILL.md) rồi [hướng dẫn cài](muse/00_README-HUONG-DAN-MUSE.md). Muse lưu các hướng dẫn điều phối. Máy dựng chỉ mở thư mục Motion-Video-9.3 theo [bước 03](muse/03_setup-antigravity-makemotionvideo__SKILL.md). Tải gói từ GitHub trên máy dựng để không phải chuyển kho media qua chat. Cài đặt không khởi động ca sản xuất hay đăng bài.

## Khi đã cài

| Bạn gửi | Muse thực hiện |
|---|---|
| Chỉ viết 1 kịch bản | Dừng sau lời và caption |
| Một kịch bản hoặc “Dựng thử, không đăng” | Dựng, kiểm và lưu MP4 vào Drive |
| Chạy 1 video Muse AI | Tìm tin, viết, dựng, chọn nhạc trên TikTok và đăng một lần theo kênh đã gắn |
| Tiếp tục ca | Đọc trạng thái và đối soát lần gửi trước |

## Điểm mới

- Antigravity tạo ảnh trực tiếp bằng Nano Banana 3, dùng đủ ảnh sản phẩm theo đúng lời và tìm thêm tư liệu. Thời lượng theo kịch bản. Hình, chữ và SFX bám vào mốc từ trong bản đọc cuối.
- Máy dựng cần quyền tạo ảnh tích hợp và trọng số VoxCPM2 riêng. Gói có mẫu giọng và mã chạy. Xem [thiết lập Gấp 8](Motion-Video-9.3/.agents/skills/motion-video-9-3/references/39-gap8.md) và [tạo ảnh](Motion-Video-9.3/.agents/skills/motion-video-9-3/references/40-antigravity.md).

- Hình đen trắng, nền giấy sáng, màu đỏ, tiêu đề Poppins và phụ đề một dòng gõ theo giọng. Máy trôi liên tục, bóng vật thể thay đổi theo hướng sáng, thỉnh thoảng thêm bóng chữ và biến hình.
- Giọng nam Gấp 8 dùng VoxCPM2 với tám cách diễn. Máy dựng dùng kho 233 hiệu ứng, xuất MP4 1080 × 1920, 30 fps và không ghép nhạc. Muse chọn một âm thanh được phép trên TikTok khi có lệnh đăng.
- [Quy trình vận hành](muse/05_workflow-tong-auto-run__SKILL.md) giữ mã việc, phiên bản và kết quả kiểm tra. Nếu chưa có ThanMD, xem hướng dẫn ở bước 08 trước khi dùng bản giao.

## Cài từ gói tải về

Giải nén đủ cả thư mục ẩn .agents. Chạy trong thư mục chứa verify_bundle.py bằng Python 3.10 trở lên. Chọn đúng một lệnh cài theo vai trò trên từng máy. Nếu dùng trực tiếp thư mục Motion-Video-9.3 bên trong gói, có thể bỏ qua lệnh sao chép.

    python verify_bundle.py
    python verify_bundle.py --install muse --dest ../Muse-MGV-3.0
    python verify_bundle.py --install renderer --dest ../MGV-3.0-renderer

Bộ cài kiểm tra dữ liệu trước khi sao chép. Thư mục đích đã có nội dung khác sẽ được giữ nguyên. Công cụ dựng, mô hình giọng, quyền tạo ảnh, tài khoản và kết nối Drive, TikTok, Remote được kiểm tra riêng. Cấu hình cá nhân, lịch sử thật và sản phẩm luôn nằm ngoài repo. Không đưa khóa vào chat hoặc GitHub.

Nguồn và giấy phép thư viện đi kèm bộ dựng. Việc công khai kho không cấp thêm quyền sử dụng tài sản của bên thứ ba. Kiểm tra bảng giá hiện hành và quyền dùng tư liệu cho từng ca.
