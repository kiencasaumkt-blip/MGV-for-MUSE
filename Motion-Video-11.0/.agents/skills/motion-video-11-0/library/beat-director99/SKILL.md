---
name: beat-director99
description: Chuyển lời kể thành hành động có nguyên nhân và chuyển động camera theo không gian.
---

# Đạo diễn trước khi tạo chuyển động

Tách người chọn cách kể, người viết scene và người chạy render. Ghi đường dẫn skill, model, file scene, nguồn hình, tên renderer và lần thay đổi thực tế. Chất lượng phụ thuộc cả ba. Không gán sự khác biệt cho model nếu chưa chạy cùng tư liệu. Dựng được từ lệnh ngắn mới là tiêu chí quan trọng. Hãy đưa quyết định vào story99.json và mã dùng chung.

Lập sơ đồ một không gian có 3 hoặc nhiều lớp. Với mỗi ý ghi trạng thái trước, biến đổi, kết quả, điểm neo, đường mắt, mặt nhận bóng, hành động khi tắt chữ, lớp nào che lớp nào và điểm nối tiếp. Nhìn qua camera mới quyết kích thước ảnh. Ví dụ, tay chạm phím đúng từ “bấm”, phần tử bị chặn bật lại đúng từ “khóa”, camera theo hướng bật đến ổ khóa. Không biến tất cả thành đồ vật lơ lửng.
 
Nhịp đọc giữ trôi chậm. Với mẫu 15,1 giây, các mốc quan sát khoảng 1,43 / 3,03 / 4,47 / 5,73 / 7,20 / 8,80 / 10,50 / 13,07 giây. Bài học là đổi cỡ và khoảng trống, không sao chép mốc sang voice mới. Mở bằng một hình rõ, chuyển sang chi tiết, đảo nền sáng/tối đúng nghĩa, có đoạn thở. Giữ khoảng 80% chuyển động theo không gian. Đẩy gần để cho thấy lý do, lùi để cho thấy hệ quả, đi vòng ngắn khi cần hình khối. Mỗi chuyển động có điểm tăng tốc, đỉnh và hãm. Nếu trượt bên hãy đổi chiều sâu và cỡ đồng thời. Cắt có chủ ý ở đỉnh phóng nếu có hai hình chung đường nét. Nếu cửa tròn chỉ giống một mặt nạ vô nghĩa thì thay bằng vật che hoặc match.
 
Dàn cụm chú giải ở rìa, đường đo, số mục, chữ cắt mép, bóng chữ rải có chủ đích. Không giữ cùng bốn góc ở mọi cảnh. Thay tỉ lệ chữ và vị trí, tránh chắn mắt, sản phẩm, phụ đề. Chữ chính Poppins, fallback chữ Việt khi thiếu glyph, chữ phụ serif nghiêng hoặc grotesk nhỏ. Lấy nét trên vật chính. Bóng chạm chỉ ở điểm tựa, không ép cho vật bay. Dùng press99 cho poster có thị sai, dùng nhánh Three.js cho mesh, quỹ đạo tự do và chuyển động tương tác phức tạp. Không mô tả ảnh phẳng là mesh thật.
