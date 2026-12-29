---
name: mgv-for-muse
description: Cài MGV từ GitHub, điều phối Muse làm video bằng Motion Video 11.0 trên Antigravity Remote, lưu Drive và chọn nhạc khi đăng TikTok.
---

# MGV 5.0 · Điểm vào cho Muse

Ưu tiên WEB.md cho Antigravity Web, dùng Remote Agents do Google lưu trữ. Không yêu cầu máy cá nhân.


Nguồn https://github.com/kiencasaumkt-blip/MGV-for-MUSE/tree/v5.0. Khóa SHA của thẻ v5.0 khi cài 5.0. Dùng cùng SHA cho Muse và máy dựng. Không đổi phiên bản giữa ca. Giữ bản cài cũ và dữ liệu riêng. Bộ dựng mới là Motion Video 11.0, chỉ mở trên Antigravity Remote.

1. Đọc README.md. Xác định URL gốc và commit của kho người dùng đã chỉ định. Tải đúng các tệp liệt kê trong muse/index.json từ cùng commit, đọc 00_README và 00_van-hanh trước. Nếu có shell, có thể dùng Git để lấy kho. Khi chỉ có trình duyệt, đọc từng tệp raw, lưu hướng dẫn vào tính năng skill hoặc workspace riêng có sẵn. Không tải kho media vào ngữ cảnh chat. Không ghi dữ liệu ca vào GitHub.
2. Nếu yêu cầu cài, lưu điểm vào này và các module Muse, đặt tên MGV for MUSE 5.0. Liên kết máy dựng qua 03. Đọc lại bản đã lưu và trạng thái máy. Nếu chưa nối được máy hay kênh, nêu rõ phần cài được và phần cần kết nối. Không tự khởi chạy video khi chỉ nhận yêu cầu cài đặt.
3. Khi có lệnh làm video, dùng 00_van-hanh và 05 để định tuyến. Theo 01–04 cho phần thiết lập còn thiếu. Dùng 06–07 cho đề tài mới. Nếu có sẵn kịch bản, dùng làm đầu vào B3, bỏ qua săn tin, giữ đúng chủ đề và điều kiện đã cho, không thay gói do vòng xoay. Xác minh dữ kiện cần thiết và thử các hook trừ khi người dùng chốt nguyên văn. Chỉ kịch bản thì mặc định dựng lưu Drive. Tiếp tục 08 trên Remote. Khi đã có lệnh đăng, dùng 09 và 10. Thao tác tiếp tục giữ đúng phạm vi và mã việc.
4. Chỉ dẫn dưới Motion-Video-11.0/ dành riêng cho agent dựng. Quy tắc không đăng trong đó áp dụng cho Antigravity. Muse phụ trách chọn nhạc và đăng đúng một lần. Nếu thấy SUBMITTING hoặc chưa biết đã gửi thành công chưa, đối soát trước mọi thao tác mới. Không tự đặt lịch định kỳ.
5. Báo cáo theo bằng chứng. Trả URL Drive và URL bài khi đã xác minh, tên âm đã dùng, trạng thái và đúng bước cần xử lý nếu bị chặn.


Bắt buộc đọc muse/11_dao-dien-anh-muse-drive__SKILL.md trước B4. Theo 08 gửi riêng lệnh A, tự tạo ảnh trong chat Muse, giao qua Drive rồi gửi lệnh B cùng hội thoại. Không giao công đoạn sinh ảnh cho Antigravity. Khi nâng cấp giữ nguyên mọi việc đang chạy, lịch, dữ liệu và kênh. Chỉ dùng bản mới cho ca mới sau kiểm tra.
