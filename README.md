# MGV 4.0 cho Muse

Muse điều phối từ kịch bản đến Drive và TikTok. Antigravity Remote dựng bằng **Motion Video 9.4**. Cả bốn phiên bản đều công khai.

| Phiên bản | Bộ dựng | Mã nguồn | Tải về |
|---|---|---|---|
| **MGV 4.0** | Motion Video 9.4 | [Mở bản 4.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v4.0) | [ZIP 4.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/releases/download/v4.0/MGV-4.0.zip) |
| MGV 3.0 | Motion Video 9.3 | [Mở bản 3.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v3.0) | [ZIP 3.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/releases/download/v3.0/MGV-3.0.zip) |
| MGV 2.0 | Motion Video 8.1 | [Mở bản 2.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v2.0) | [ZIP 2.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/releases/download/v2.0/MGV-2.0.zip) |
| MGV 1.0 | Makemotionvideo 5.0.1 | [Mở bản gốc](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v1.0) | [ZIP 1.0](https://github.com/kiencasaumkt-blip/MGV-for-MUSE/archive/refs/tags/v1.0.zip) |

## Cài bằng một tin nhắn

> Cài MGV 4.0 từ https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v4.0

Muse đọc [SKILL.md](SKILL.md) rồi [hướng dẫn cài](muse/00_README-HUONG-DAN-MUSE.md). Muse lưu các hướng dẫn điều phối. Máy dựng chỉ mở thư mục Motion-Video-9.4 theo [bước 03](muse/03_setup-antigravity-makemotionvideo__SKILL.md). Tải gói từ GitHub trên máy dựng để không phải chuyển kho media qua chat. Cài đặt không khởi động ca sản xuất hay đăng bài.

## Khi đã cài

| Bạn gửi | Muse thực hiện |
|---|---|
| Chỉ viết 1 kịch bản | Dừng sau lời và caption |
| Một kịch bản hoặc “Dựng thử, không đăng” | Dựng, kiểm và lưu MP4 vào Drive |
| Chạy 1 video Muse AI | Tìm tin, viết, dựng, chọn nhạc trên TikTok và đăng một lần theo kênh đã gắn |
| Tiếp tục ca | Đọc trạng thái và đối soát lần gửi trước |

## Điểm mới

1. Antigravity khóa giọng Gấp 5, mốc lời và kế hoạch ảnh. Máy dựng xuất danh sách cùng ảnh tham chiếu lên Drive riêng.
2. [Muse tự tạo ảnh trong chat](muse/11_dao-dien-anh-muse-drive__SKILL.md), kiểm từng góc và giao cả lô qua Drive. Muse quay lại đúng hội thoại Antigravity để gửi link và xử lý riêng tệp lỗi.
3. Antigravity kiểm ticket và ảnh, phối chữ theo bố cục 9.0, dựng với 233 SFX. Muse chỉ thêm nhạc trên TikTok khi có lệnh đăng.

Cần chat Muse hỗ trợ sinh ảnh từ tham chiếu và lưu tệp gốc, Drive riêng hai bên đọc được, cùng [trọng số VoxCPM2 trên máy dựng](Motion-Video-9.4/.agents/skills/motion-video-9-4/references/39-gap5.md). Gói có sẵn mẫu giọng. Không tự đổi dịch vụ khi hết lượt.

## Cài từ gói tải về

Giải nén đủ cả thư mục ẩn .agents. Chạy trong thư mục chứa verify_bundle.py bằng Python 3.10 trở lên. Chọn đúng một lệnh cài theo vai trò trên từng máy. Nếu dùng trực tiếp thư mục Motion-Video-9.4 bên trong gói, có thể bỏ qua lệnh sao chép.

    python verify_bundle.py
    python verify_bundle.py --install muse --dest ../Muse-MGV-4.0
    python verify_bundle.py --install renderer --dest ../MGV-4.0-renderer

Bộ cài kiểm tra dữ liệu trước khi sao chép. Thư mục đích đã có nội dung khác sẽ được giữ nguyên. Công cụ dựng, mô hình giọng, quyền tạo ảnh, tài khoản và kết nối Drive, TikTok, Remote được kiểm tra riêng. Cấu hình cá nhân, lịch sử thật và sản phẩm luôn nằm ngoài repo. Không đưa khóa vào chat hoặc GitHub.

Nguồn và giấy phép thư viện đi kèm bộ dựng. Việc công khai kho không cấp thêm quyền sử dụng tài sản của bên thứ ba. Kiểm tra bảng giá hiện hành và quyền dùng tư liệu cho từng ca.
