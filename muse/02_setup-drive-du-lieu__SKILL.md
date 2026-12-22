---
name: mgv-setup-02-drive-du-lieu
description: "Thiết lập Drive, bảng giá và nhật ký MGV một lần, bảo toàn lịch sử cũ."
---

# Drive làm nơi lưu kết quả và điểm tiếp tục

- Dùng ID đã lưu của thư mục Data Agent Automation. Lần đầu, tìm đúng thư mục thuộc tài khoản đã chọn, ưu tiên bản có dữ liệu đang hoạt động. Nếu có nhiều thư mục trùng tên, đối chiếu liên kết dự án và lịch sử. Chỉ tạo khi chắc chắn chưa tồn tại. Không công khai Drive, không đổi quyền chia sẻ.
- Ở thư mục gốc giữ bang-gia-muse-ai.md và lich-su-tin.md cùng các thư mục ngày YYYY-MM-DD. Khởi tạo từ mẫu chỉ nếu thiếu. Nếu chủ kênh chỉ định bảng giá .docx mới hơn, dùng nó làm nguồn giá duy nhất và ghi ID nguồn đang dùng. Không ghi đè bảng giá hoặc gộp giá từ hai phiên bản.
- Nếu nhật ký cũ có năm cột, giữ nguyên toàn bộ hàng cũ. Nối phần “Cấu hình MGV” và bảng “Bài đã xác minh” từ mẫu mới một lần nếu thiếu. Bỏ qua dữ liệu nhạc cũ và dòng trống. Khi bảng mới rỗng, lấy gói từ bài cũ có URL thật gần nhất, phân biệt gói tài khoản với nâng token theo tên và giá lịch sử. Nếu không thể nhận ra, bắt đầu từ gói 1 và ghi chú một lần. Không lặp lại bước chuyển đổi ở mỗi ca.
- Dùng đúng ID tệp để cập nhật. Nếu giao diện chỉ cho tải xuống, sửa bản vừa tải rồi dùng cập nhật phiên bản của chính tệp hoặc công cụ ghi được cấp quyền. Trước khi ghi so phiên bản, hợp nhất phần thay đổi theo mã việc và post ID, đọc lại sau ghi. Không tạo nhiều bản cùng tên. Nếu không ghi được, lưu tiến độ trong workspace bền vững và xử lý quyền Drive trước khi đăng. Chuyển 03.
