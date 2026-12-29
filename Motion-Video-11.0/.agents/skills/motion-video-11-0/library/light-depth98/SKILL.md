---
name: light-depth98
description: Dùng khi thiết kế hậu cảnh nhiều lớp, ánh sáng định hướng, bóng tiếp xúc, vật liệu và kiểm tra phơi sáng cho ảnh ghép.
---

# Dàn ánh sáng từ ý nghĩa

Chọn vật cần nhìn đầu tiên, mặt nhận bóng, hướng đèn, chất liệu và một cạnh cần tách khỏi nền. Nếu bỏ chữ mà không biết nhìn đâu, giảm độ tương phản phần phụ trước khi tăng sáng chủ thể.

## Dựng theo lớp

- Nền xa. Giấy trung tính, một vùng sáng có tâm riêng rooms96.x/y theo phần trăm khung. pool cho vật nhỏ, rim tách đường biên tối, stage cho bệ, slit dẫn mắt chéo. Không đặt một tấm trắng đục che đèn. Nếu dùng rect.paper98 làm nền kín cho portal thì chính nó thay nguồn nền trong vùng che. Chọn tâm theo bố cục mới, tránh lặp nguyên giấy mẫu.
- Rìa xa. Hai hoặc ba cụm nhỏ có quan hệ với chủ đề như số thứ tự, đường đo, chú giải, vòng quỹ đạo, ảnh phụ cắt góc. Đặt lệch nhau, giảm tương phản theo độ xa. Một góc để thở. Không lấp cả bốn góc bằng chữ vô nghĩa, QR giả hay thương hiệu của mẫu.
- Trung cảnh. Mảng đỏ định hướng, có thể chỉ lộ một phần. Chủ thể đen trắng hoặc giữ đúng màu hàng. Cho phép vai, thân hoặc mép máy tràn khung. Giữ mắt, logo thật hoặc điểm thao tác trong vùng dễ thấy. Tiêu đề Poppins bám vào đường viền, chia trước/sau người nếu không che dấu tiếng Việt. Chữ phụ đổi vai và cỡ vừa đủ, không giành trọng tâm.
- Tiền cảnh. Có thể dùng một chữ cực lớn mờ cắt biên, một bóng chữ không có thân hoặc cạnh vật thể đi ngang. Bám tọa độ thế giới. Chỉ dùng khi nó báo chiều sâu hay che mối nối. Chừa vùng phụ đề ở cả trạng thái đọc và lúc tăng tốc.
- Thay đổi giữa các ý bằng quan hệ hình học. Thử khối nặng đè lên người nhỏ với tiêu đề chồng mặt khối, rồi bệ cao và một bóng dài trong vùng sáng cô lập, rồi chân dung lớn tràn trái với đối tượng phụ bên phải. Thay bằng ẩn dụ phù hợp sản phẩm. Giữ trục sáng hợp lý trong một phòng.

## Đèn và bóng

1. Khi xin ảnh 1K, mô tả góc máy, vùng rõ, hướng nguồn sáng lớn, độ nhám, phần tiếp đất, khoảng bù khi crop. Xin tách chủ thể khỏi nền, không chữ và không bóng nền đóng cứng. Chọn góc có chuyển sắc từ sáng tới tối. Ảnh gốc đã cháy hay tối bệt thì thay nguồn. Chỉ dùng phiếu theo image-economy97.
2. Đặt lighting8.key như [0.24,0.22] cho đèn trái trên hoặc đảo X khi ảnh thật sáng bên phải. key8 riêng chỉ để sửa hướng riêng của ảnh. rooms96 tạo vùng sáng phía sau, không tự đổi hướng đèn trên từng vật. Giữ hướng bóng chữ và vật nhất quán. Không đảo trái phải khi chưa đổi phòng.
3. Ảnh alpha có bóng sát biên và bóng đổ xa theo shadow98. Vật sát nền thử {"height":0.12,"softness":0.85}, vật cách nền thử {"height":0.65,"softness":1.15}. height 0–1 làm tăng khoảng lệch và giảm độ đậm ở chân. softness 0.6–1.6 đổi độ tán bóng xa. Tăng khoảng lệch khi vật cao hơn, không đen hóa toàn cảnh.
4. contact98=[0.50,0.94,0.38] là tâm X, Y và độ rộng tương đối trên hộp ảnh sau khi fit. Đặt vào đáy thật của đế, không phải đáy file trong suốt. Bỏ nếu vật bay, đã có bóng thật, bị crop hoặc không có mặt nhận. Với hai chân tách xa dùng mask riêng theo dấu chân thay cho đĩa rộng. Bóng dài longShadow81 chỉ cho điểm nhấn, chiếu cùng chiều và giữ gốc tiếp xúc khi camera chạy.
5. Chọn portrait cho da, fabric cho vải, metal cho vành kim loại, glass cho kính, matte cho bề mặt nhám. Shader dùng tương phản cục bộ của ảnh để nhấn gờ phản quang, không suy ra hình học thật. Dùng proof8 cho bằng chứng UI, giữ chữ và màu thật. Chỉ tạo bóng cho khung bên ngoài UI. Nếu có mesh thật thì dùng normal, roughness đúng vật liệu, AO nhẹ ở khe, đèn chính có bóng và fill yếu, đọc hướng dẫn threejs-lighting, threejs-materials, threejs-shaders. Không phủ AO và hai bộ bóng lên cùng một vật.
6. Chọn lens81.focus trên mắt hoặc nhãn. Giảm blur vùng đọc. Làm mờ lớp gần và xa theo khoảng cách, không nhân thêm blur toàn khung khi đã dùng lấy mẫu theo thời gian. Dùng bloom rất hạn chế ở phản sáng thực sự, không áp lên chữ trắng hoặc toàn nền.

## Chẩn đoán

Đóng băng ở khung dễ đọc. So ba vùng giấy không vật cản. Với cảnh sáng thử vùng nhấn 240–253, rìa 185–220 trên thang 0–255, không áp cho cảnh tối hoặc vùng đỏ. Nếu trắng phẳng, kiểm tấm phủ đục, nguồn fill và điểm trắng. Nếu xám bẩn, tắt từng lớp vignette phụ, ghost, bóng dài, grain. Nếu halo trắng quanh viền, sửa matte và alpha trước khi tăng shadow. Nếu vật bay, kiểm chân và hướng bóng. Nếu bóng thành hộp, ảnh chưa tách nền. Xem cả ở 25% và 100%, rồi phát tại tốc độ thật để bắt nhấp nháy.
