# Cài MGV for MUSE 5.0

Đọc README.md và SKILL.md ở gốc kho. Lưu các hướng dẫn trong muse/ vào cùng workspace riêng của Muse. Lấy URL kho và mã commit từ lần cài, không phụ thuộc link đính kèm. Nếu không có công cụ lưu skill bền vững, lưu chỉ dẫn vào vùng dự án hoặc bộ nhớ được hỗ trợ và báo rõ phạm vi. Không báo cài toàn hệ thống khi chỉ đọc được trong hội thoại.
Chạy 00_van-hanh-lien-mach và 05 trước. 01–04 thiết lập một lần, 06 tìm tin, 07 viết lời, 08 dựng và lưu, 09 đăng và đối soát, 10 chọn nhạc trên TikTok, 11 tạo và bàn giao ảnh bắt buộc trong B4. Dùng bảng giá và lịch sử mẫu khi tạo mới, giữ dữ liệu thật ở Drive riêng. Đọc tài liệu hoặc cài đặt không mở ca đăng.

## Cài mới hoặc nâng cấp

Dùng https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v5.0. Xác định SHA từ thẻ v5.0, sau đó đọc tệp từ https://raw.githubusercontent.com/kiencasaumkt-blip/MGV-for-MUSE/<SHA>/ theo đường dẫn tương đối. Tải README.md, AGENTS.md, VERSION.txt, SKILL.md, muse/index.json và đủ 15 tệp trong danh sách. Có shell và đã tải gói đầy đủ thì dùng verify_bundle.py --install muse --dest với thư mục mới nằm ngoài gói. Không sao chép .agents của bộ dựng vào kho skill Muse.

Giữ bản cài trước, bảng giá tùy chỉnh, dữ liệu Drive, trạng thái đang gửi và lịch sử. Chỉ chuyển mặc định cho ca mới sau khi đã đọc lại bản 5.0 và kiểm tra máy dựng theo 03. Ca đang chạy tiếp tục bằng commit cũ. Để quay về 3.0 dùng thẻ v3.0 và bộ dựng 9.3 riêng. Để quay về 2.0 dùng thẻ v2.0 cùng bộ dựng 8.1 riêng. Nếu quay về bản 1.0, dùng https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v1.0 và workspace riêng. Không tự đăng lại tệp trong quá trình cập nhật.
