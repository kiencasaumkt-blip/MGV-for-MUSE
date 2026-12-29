---
name: photo-edit99
description: Dùng khi xử lý ảnh tải về, mặt nạ, chỉnh phối cảnh, màu sắc, bóng và điểm xoay.
---

# Xử lý cục bộ

Giữ ảnh gốc và SHA256. Chọn vùng theo tỷ lệ khung cuối, không crop mất tay hoặc vật đang chạm. Dùng Pillow để đọc đúng EXIF. Nếu góc sai nhẹ dùng perspective là 8 tọa độ nguồn theo góc trái trên, trái dưới, phải dưới, phải trên của vùng sau crop. Đừng kéo méo mặt, chữ, tỷ lệ hàng. Nếu đổi góc lớn, tìm ảnh khác hoặc model 3D khớp.
 
Chọn mask=isnet cho hình đặc tách được. PNG trong suốt giữ alpha sẵn có. Ảnh có dây mảnh, tóc, kính, lỗ khóa cần kiểm cả nền xám, đen, đỏ ở 100%. Dùng mask PNG xám riêng khi lẫn bóng sàn hoặc mất chi tiết. Dụng cụ tròn có thể dùng disc với tâm chuẩn hóa theo rộng/cao và bán kính theo rộng. Không khoét tròn cho mọi ảnh. Khi đế dính rác, loại vùng rời hoặc sửa mask. Không dùng blur để che nền sót.
 
Với web99.py, crop là [left,top,right,bottom] pixel, color=0 cho đơn sắc, 1 cho màu gốc, contrast thử 1.02–1.12, gain 0.94–1.15. Kiểm lại histogram, da, phản xạ và viền sau sắc nét. proof=true giữ màu và bỏ chỉnh tương phản ảnh chứng cứ. Các giá trị là điểm bắt đầu. Không tăng gain cả cảnh chỉ vì chữ chìm. Đặt bóng trên lớp riêng theo mặt nhận. Ánh sáng chính trong cùng phòng nhất quán. Chọn hình đã có ánh sáng đúng trước khi bù bằng shader.
 
Đo lại tâm trên PNG sau tách nền, ví dụ trục đồng hồ nằm ở (0.40,0.733) trong một file có alpha thừa. Tuyệt đối không bê tọa độ đó sang ảnh khác. Đặt pivot theo tọa độ chi tiết chia kích thước hộp PNG thực. So khung đầu, lúc quay 90 độ và lúc zoom cao nhất. Với zoom vào chi tiết nhỏ, kiểm số pixel thực trên chi tiết và thay bằng nguồn cận trước khi bể nét. Ghi nguồn và cách xử lý để tạo lại được.
