# 7.1 · Phụ đề trắng nghiêng, không nền

> Về mỹ thuật, ưu tiên [35 · Chuyển động, phối chữ, bóng và vùng nét](35-motion-va-khau-do.md). Kiểm cả review/travel81.json trước khi xuất.

## Đọc mẫu trước khi quyết định

[Video Hội An do người dùng cung cấp](https://drive.google.com/file/d/1ZSEWHzuv72CRjVmYYwcR-F5S243REDbW/view?usp=sharing) có khung ngang 3840×2160. Đã đối chiếu 05:05 (đường và cây), 08:37 (phố), 12:58 (quầy nước), 16:23 (chữ trên đường sáng) và 20:38 (cảnh đêm). Chữ thon, trắng, nghiêng phải, bóng đen xuôi xuống phải. Khe chữ hở, giữ màu và chi tiết cảnh gốc. Không nối bóng thành mảng. Chỉ học cách vẽ chữ. Khung dọc giữ vị trí hiện tại và một dòng dù bản ngang có hai dòng.

Ở 16:23, cạnh dọc của H lệch khoảng 7 px sau 40 px chiều cao, tương đương nghiêng gần 10°. Thân nét chính khoảng 7 px với chữ H cao khoảng 56 px. Ước lượng trên nền đường sáng bằng mặt nạ chữ và mô hình mờ Gaussian cho lệch phải khoảng 6,2 px, xuống 6,9 px và sigma khoảng 8,2 px ở bản 4K. Đây là phép đo từ hình nén. Tên phông, thông số CapCut gốc và độ đục chính xác chưa được xác nhận. Không dùng số pixel 4K trực tiếp trên video dọc.

## Áp dụng trên khung 1080×1920

1. Dùng đúng một lớp subtitles6 bên ngoài .mv7 và WebGL. Tên font Than Medium, trọng lượng 500, cỡ 58 px. Khi không có font độc lập xem mục 3 tài liệu 21. Manrope 460 cỡ 54 chỉ để xem thử. Không lấy font trong cache ứng dụng. Để chữ nghiêng tựa mẫu, áp skewX(-10deg) một lần lên phần chữ. Không xoay cả dòng. Nếu công cụ có sẵn kiểu nghiêng tương đương thì không xiên thêm.
2. Tâm phần chữ đang thấy luôn ở x=540 kể cả khi mới gõ một tiếng. Lề hộp 129 px mỗi bên, chừa thêm khoảng thở cho dấu và nét xiên. Đáy hộp ở y=1432 (cách mép dưới 488 px). CSS bottom 440 px và translate -48 px đã tạo khoảng cách này. Không cộng thêm khoảng an toàn lần nữa. Khung và trục cố định. Không dùng chuyển động bù nào khi thay từ.
3. Màu #FFFFFF, độ đục 100%, viền 0, không tô nền, không thẻ bo, không quầng hay mặt nạ ellipse. Đổ bóng lên alpha từng ký tự, không lên hộp. type-depth.css đã đặt hai bóng đen cùng hướng. Với cỡ 58 px, mỗi bóng lệch khoảng 3,7 px ngang trước khi xiên và 5 px dọc. Bán kính CSS khoảng 11,9 và 10,7 px, alpha 0,98 và 0,87. Khi tính cả xiên, bóng dịch ngang hiệu dụng khoảng 4,6 px. Hai bóng mềm chồng nhau tạo vùng gần đủ đậm và rìa tan dần. Không cộng bóng của tiêu đề vào đây.
4. Nếu dùng CapCut, chọn toàn bộ phụ đề, bỏ nền và viền. Đặt chữ trắng, ThanMD, nghiêng phải, tâm ngang 50%, đáy hộp khoảng 72,60% chiều cao. Dùng bóng đen, kiểm qua ảnh xuất 1080 px thay vì coi số thanh trượt là pixel. Mở nền đường sáng 16:23 cạnh một khung giấy sáng. So nét dọc, độ tối ngay dưới chữ và khoảng bóng tan. Chỉ chỉnh bóng nếu nét đúng mà chữ thiếu tách bạch. Nếu nét đặc kín, giảm độ đậm font trước, không xóa bóng. SRT không mang thông số hình thức.
5. Khoảng trắng tách từ, dấu câu bám tiếng trước. Ưu tiên 3–5 từ, cấm 6 từ, cấm xuống dòng. Xem đủ từng tiếng theo giọng. Không dồn chữ để đủ 5. Ví dụ “Khi mắt bạn nhìn thấy” / “não sẽ nhớ điều gì?” đều có năm từ. Số và đơn vị đi cùng nhau khi còn chỗ. Đo sau khi nạp font, chia sớm nếu quá dài. Không bóp chiều ngang, không đổi cỡ từng câu. Hiện từng cụm ký tự đầy đủ dấu tại mốc tiếng. Không tạo SFX theo từng chữ.
6. Tại các frame đọc, kiểm dải y=1324–1464. Nếu có đường tròn đỏ, chân bàn, giá tiền, bàn tay, mắt người hoặc đường tương phản cao cắt qua chữ thì sửa vị trí hoặc kích thước vật. Có thể tận dụng vùng trống tự nhiên hoặc vùng áo đồng màu. Cấm thêm một mảng sáng hoặc tối đi theo độ dài chữ. Không đẩy phụ đề lên xuống theo cảnh.

## Kiểm chứng

Chạy text_sync.py. Kiểm review/subtitles6.json và review/text-cues.json. Kiểm tra tầng chữ thực tế, số tiếng và thứ tự, độ rộng, trục giữa, đáy, nền trong suốt, độ xiên và sự hiện diện của bóng. Kiểm thêm bằng mắt một câu 5 từ, một từ rất ngắn, câu có dấu kép, vùng sáng nhất và vùng tối nhất ở 100% và trên màn hình 360 px. Nếu phải hoàn thiện ngoài CapCut thì xem lại bản đã in chữ. Không coi kết quả kiểm tra bản nền là xác nhận phông trong bản giao.
