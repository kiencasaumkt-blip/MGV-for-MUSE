Đọc trước [quy tắc ưu tiên 11.0](../director10/12-11.md).

# Dựng không gian trước khi di chuyển máy

## Đặt mắt người xem
- Vẽ ba thumbnail ở khung dọc. Một bản nặng bên trái, một bên phải và một bản cận có chi tiết tràn mép. Che phụ đề, nhìn nhanh ở 25%. Chọn bản mắt gặp vật chứng rồi đi theo hành động tới chữ. Trọng tâm nằm vùng dễ nhìn, đường viền vật có thể vượt khung. Không ép toàn bộ hình vào một hộp giữa.
- Nền giấy sáng có vùng sáng chính sau chủ thể lệch một chút theo nguồn đèn. Dùng mảng đỏ để tạo tương phản, không lặp vòng tròn cho mọi câu. Dải chéo dẫn mắt theo đường bay, khung hợp kiểm tra, vạch số hợp phép đo, vùng trống hợp cảnh cô lập. Ở góc xa dùng nhãn nhỏ có nghĩa, đường mảnh ngắt, vật lướt hoặc bóng chữ mờ. Chừa ít nhất một vùng thở. Không đặt thông điệp thiết yếu ở chỗ dễ bị giao diện TikTok che. Nếu tắt trang trí mà đọc tốt hơn, bỏ bớt.
- Trật tự xa → gần đi từ nền, khung đỏ, tiêu đề sau nếu có, vật chính, chi tiết, tiêu đề trước, vật gần mất nét, phụ đề. Người xem phải phân biệt được trên thumbnail. Dùng Poppins cho tiêu đề, Be Vietnam Pro khi thiếu dấu, serif nghiêng cho vế phụ, nhãn nhỏ sans. Thử chữ dài nhất trước khi chốt fontSize và ty. Cấm cắt dấu khi chữ đã ổn định. Chữ sau có thể bị che một phần có chủ ý. Không để phần tạo nghĩa bị che.
- Phụ đề độc lập camera, đầy đủ lời, một dòng tối đa năm từ, trắng nghiêng có bóng, không nền, hiện theo từng tiếng. Tâm x=540, vị trí y=1412 trong press99. Dùng THANMD khi có tệp hợp lệ, báo Manrope nếu phải dự phòng. Đừng đặt ổ khóa hay con số quan trọng đúng dải phụ đề lúc đang đọc. Xem từ dài nhất và cụm trước, sau khi đổi dòng.

## Sáng và vật liệu
1. Xác định nguồn đèn bằng cạnh sáng của ảnh thật. Giữ phía sáng trong cùng phòng. Bóng sang phía đối diện, chân đậm sát, càng cách bề mặt bóng càng rộng, mềm và nhạt. Đo cast, height, soft theo pixel sân khấu. Thử vật gần tường với độ lệch 10–24 px và mềm 12–24, vật xa hơn có thể 30–65 và 25–50. Đây là điểm bắt đầu, điều chỉnh theo ảnh. floor chỉ khi có tiếp xúc. Kiểm trên cả đỏ lẫn giấy. Tránh nhân đôi bóng có sẵn.
2. Với kim loại cần dải phản chiếu hẹp, giấy cần sáng tản, kính cần giữ khoảng trong. Dùng texture và mặt nạ từ ảnh khi có thể. Không áp globe cho người. Giữ lõi sáng không cháy, đọc được chi tiết ở phần tối. Nếu bẩn, thử bỏ grain rồi halo rồi lớp bóng thứ hai, mỗi lần chỉ đổi một biến. Không chữa bằng tăng trắng toàn khung.
3. Tiền cảnh có thể mờ hơn. Trọng tâm nét lúc âm nhấn. Chuyển nét giữa hai vật có lý do. Chỉ blur khi vận tốc lớn, kết thúc trước lúc đọc. Nếu cần khẩu độ theo bản đồ sâu hoặc thấy cạnh bên khi xoay, dùng lớp chiều sâu hay mô hình thật. Canvas phối cảnh là 2,5D, không tự tái tạo bề mặt khuất.

## Đường máy
Đặt điểm đến trước. Push khi phát hiện, pull khi mở bối cảnh, arc khi đổi góc nhìn. Trong phần giải thích giữ trôi chậm liên tục, tăng tốc ngắn trước giao điểm rồi hãm theo hướng cũ. Dùng 80% hành trình liên tục và 20% đổi nhịp làm định hướng cảm nhận. Không quay ngẫu nhiên. Mỗi đường có điểm vào, điểm nét, cửa ra, hướng và tỉ lệ vật ở cả hai đầu. Lớp gần lướt nhiều hơn lớp xa. Khi chỉ cần đọc số, giữ trục số ổn định và trôi hậu cảnh.

Với portal, đánh dấu tâm lỗ/viền trước rồi đặt gate trên beat đến. Với match, so hình dáng và kích thước ở f−1, f, f+1. Với sweep, dùng cạnh che chạy cùng hướng và đổi độ sâu. Nếu đập trắng hoặc đổi trục vô cớ, sửa cửa nối trước, giảm quãng đi rồi thử lại. Chỉ dùng cú giật khi nội dung đảo chiều. Khi cần camera đi vòng nhiều vật và che khuất thật, chuyển tuyến Three.js ngay từ bước chia lớp, dùng cùng thoại và kiểm chứng đầu ra.