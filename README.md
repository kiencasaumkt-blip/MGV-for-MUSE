# MGV for MUSE · 5.0.1

Từ một chủ đề hoặc kịch bản đến video dọc có giọng nam, hiệu ứng theo hành động và một bài nhạc được chọn ngay trên TikTok.

## Cài từ một liên kết

Gửi URL kho GitHub này cho Muse kèm câu **“Cài MGV for MUSE từ repo này.”** Muse đọc [SKILL.md](SKILL.md) và [hướng dẫn cài](muse/00_README-HUONG-DAN-MUSE.md). Nếu chỉ nhận được giao diện GitHub, mở bản Raw của từng tệp. Đọc qua cùng commit. Không cần chuyển gần 150 MB qua chat.

- Muse lưu hướng dẫn trong [muse](muse). Khi có quyền ghi, tự lưu vào workspace riêng và giữ bản cấu hình đang dùng. Nếu chỉ có chat, cho biết giới hạn của phiên.
- Máy dựng nhận toàn bộ [Makemotionvideo](Makemotionvideo) qua [Antigravity Remote](https://antigravity.google.com/remote). Làm theo [bước 03](muse/03_setup-antigravity-makemotionvideo__SKILL.md). Cần máy đã kết nối, công cụ dựng và model. Gói gồm tệp gốc, 244 nguồn âm và tài liệu. Không dùng Git LFS hoặc gói ZIP lồng.
- Drive lưu MP4 gồm giọng và hiệu ứng. Muse ghép một bản Việt remix/DJ, Trung remix/DJ hoặc phonk phù hợp khi đăng qua TikTok. Chọn theo [quy tắc nhạc](muse/10_chon-nhac-tiktok__SKILL.md). Cần trình chỉnh sửa TikTok hỗ trợ chọn nhạc trên tài khoản đích.
- Cấu hình, nhật ký thật và sản phẩm ở workspace riêng. Tệp công khai chỉ là mẫu. Kiểm tra bảng giá đang dùng trước khi chạy.

## Lệnh hằng ngày

| Bạn gửi | Muse thực hiện |
|---|---|
| Cài MGV for MUSE | Cài và ghi nhận phần còn thiếu |
| Chỉ viết 1 kịch bản | Dừng sau lời và caption |
| Dựng thử 1 video, không đăng | Tạo MP4 có giọng và SFX, lưu Drive |
| Chạy 1 video Muse AI | Tìm tin, viết, dựng, thêm nhạc, đăng một lần và trả link |
| Tiếp tục ca | Nối từ trạng thái đã lưu và đối soát trước khi gửi |

Nếu chỉ gửi một kịch bản, dựng thử và lưu Drive. Khi yêu cầu đăng rõ ràng hoặc chạy trọn ca, dùng kênh đã gắn. Lệnh cài không phát sinh bài đăng.

## Bản 5.0.1

Tiêu đề và phụ đề dùng bóng rõ hơn. Nhóm trên dịch xuống 16 px và nhóm phụ đề dịch lên 16 px ở khung 1080×1920. SFX mặc định tăng 1 dB trước master. Bản dựng có 30 fps, mục tiêu video 15 Mbps. Mọi tệp của Makemotionvideo 5.0 được giữ trong cây thư mục, với các cập nhật tại chỗ cho quy tắc, CSS và mixer. Chạy python verify_bundle.py ở gốc để đối chiếu manifest.

Giấy phép và nguồn thư viện nằm trong Makemotionvideo/.agents/skills/makemotionvideo/library. Mẫu giọng, video và âm thanh do chủ bộ cung cấp. Kho công khai không cấp thêm quyền tái sử dụng tài sản bên thứ ba.
