# 7.1 · Tám cách đặt chữ trong không gian ảnh

> Về mỹ thuật, ưu tiên [35 · Chuyển động, phối chữ, bóng và vùng nét](35-motion-va-khau-do.md). Kiểm cả review/travel81.json trước khi xuất.

## Vì sao cảnh bộ não có chiều sâu

Trong bản xem thử minh họa cũ nếu có, dừng ở khoảng 3,8 s. Mặt giấy tạo khoảng thở. Tấm đỏ xoay nhẹ và quỹ đạo mảnh cho biết góc và kích thước. Chữ “nhớ” nằm sau não, một phần dưới nét bị che. Thể tích, rãnh, ánh sáng trên bề mặt và bóng lệch xuống khiến khối não tách khỏi nền. Chữ “điều gì?” nhỏ hơn, trắng, phía trước vùng xám đậm. Mắt đi theo thứ tự từ khóa → vật → phần kết. Dòng phụ đề tách khỏi cụm này. Màu, thứ tự che khuất, phối cảnh, lấy nét và tốc độ cùng chỉ về một trật tự xa gần.

Đọc examples/paper7.json trong skill. Nhóm signal, orbit, b1, brain, b2 minh họa order 3, 4, 6, 10, 15. order điều khiển ai che ai, z điều khiển phối cảnh và độ lệch tiêu điểm. Tăng z không thay cho đổi order. Đừng dán chữ lên một ảnh đã có cả bối cảnh. Lấy ảnh tách lớp theo 26–27. Trong kế hoạch mỗi nhịp ghi tên vật, vùng cần giữ rõ, chữ xa, phần bị che, phần đọc gần, khoảng trống, điểm nối, chuyển động duy trì. Xem cả đầu và cuối quỹ đạo trước khi duyệt.

## Chọn bố cục theo hành động

1. **Kẹp chủ thể giữa hai lớp chữ.** Dùng khi câu có một động từ và kết quả. Từ xa cao 180–310 px, đặt sau vật 80–160 đơn vị z. Vật chính chiếm khoảng 55–78% bề ngang. Cụm gần cỡ 75–115 px ở vùng tương phản, z gần tiêu điểm. Cho vật che khoảng 8–18% phần dưới của từ xa nếu vẫn nhận ra. Giữ đủ dấu Việt. Bỏ hiệu ứng nếu làm sai nghĩa. Dùng khi cần hiểu một khái niệm qua vật cụ thể.
2. **Nhìn theo mắt nhân vật.** Đặt người ở một phần ba khung và xoay vào trong. Để cụm chữ dẫn nằm dọc đường nhìn. Chữ lớn đi sau vai, một nhãn nhỏ bên cạnh vật đang cầm. Cận tay vào trước đỉnh từ nhấn, máy dịch cùng hướng. Nếu nhân vật đổi hướng, đổi bên chữ theo. Không lật ngược nhãn sản phẩm.
3. **Vật xuyên qua cửa sổ màu.** Đặt một khung chữ nhật đỏ phía sau sản phẩm. Dùng mặt nạ cho phần thân ở trong và alpha cho đầu vật vượt ra mép. Giữ điểm tiếp xúc và bóng cùng hướng khi trôi. Đặt nhãn phía sau cạnh nhô ra, thông số quan trọng ở vùng nguyên vẹn. Hợp với thao tác mở nắp, cắm cáp, đeo tai nghe.
4. **Toàn cảnh nối cận chi tiết.** Đặt chữ xa theo trục chính vật. Chọn điểm nối như vành ống kính hay cổng cắm. Cho điểm ấy cùng vị trí ở hai ảnh. Hình toàn rời nét khi chi tiết gần tới nét. Tiêu đề chuyển từ toàn thể sang chức năng. Dùng ảnh macro đã tuyển riêng, không phóng ảnh nhỏ đến vỡ.
5. **Chữ chạy dưới bàn tay.** Tách thân người, tay hoặc dụng cụ tiền cảnh và vật được thao tác. Đặt động từ giữa thân và tay. Bàn tay đi qua che một phần chữ rồi lộ đúng lúc người xem cần đọc. Bóng tiếp xúc theo mặt nhận bóng, không dán hai bàn tay trùng nhau. Phải có ảnh đúng tư thế hoặc chuyển động thật. Không kéo méo một bàn tay phẳng.
6. **Hai vật đối chiếu chung một mặt phẳng.** Giữ cùng tiêu cự, kích thước, đường chân và nguồn sáng. Hai nhãn ngắn cùng vai trò. Điểm nhìn thay đổi nhờ vệt đo, chi tiết phóng đại hoặc mảng đỏ phía sau trôi chậm. Khóa vật chứng và con số để không bóp méo kết quả. Nếu nhấn mạnh khác biệt, chỉ đổi biến đã xác minh.
7. **Tỷ lệ lớn nhỏ.** Dùng chữ số lớn hoặc danh từ phía sau để biểu đạt quy mô, thêm chủ thể nhỏ ở chân chữ với bóng chạm. Để phần số và đơn vị đọc đủ, đừng che giá hoặc thời hạn. Mảng xa dịch ít, vật gần dịch nhiều hơn một chút. Hợp với lượng, thời gian, lựa chọn gói. Tránh biến ảnh chính thành một icon bé không kể được gì.
8. **Nối hình qua cùng đường nét.** Khớp hai đường cong, cạnh máy, vòng ống kính hoặc đường chéo qua hai nhịp. Giữ hướng di chuyển. Đưa lớp cận lướt qua điểm nối, đổi ảnh đúng lúc bị che, sau đó lộ ra hình mới. Chỉ morph lưới có tương ứng đỉnh. Với ảnh chụp dùng che cắt, bám mục tiêu hoặc thay tiêu điểm. Không kéo dãn khuôn mặt.

## Từ kế hoạch tới khung dựng

- Chọn 2–4 kiểu phục vụ câu chuyện. Có thể giữ một bố cục qua hai câu khi câu sau bổ sung chi tiết. Khi đổi, giữ lại một thứ ổn định như nền, trục, điểm nhìn hoặc đường nét. Không đổi đồng thời phông, màu nền, góc, vị trí và tốc độ.
- Đo hình bóng của vật trên nền trắng và tối. Tắt tiêu đề, kiểm xem hành động còn hiểu được không. Bật chữ xa để soi phần bị che. Bật chữ gần, rồi phụ đề. Xem ở 360×640. Nếu phải đoán dấu, dịch chữ 20–40 px hoặc thu vật 3–6% trước khi tăng bóng. Không để các mép vừa chạm nhau. Hoặc có khoảng trống rõ hoặc chồng lớp rõ.
- Khi đổi thứ tự trước/sau bằng cross, đặt mốc đổi lúc không giao nhau, bị che kín hoặc đã khuất nét. Đừng đảo z-index ngay trên mặt người. Lớp chữ, hình và nền tiếp tục đi qua điểm cắt cùng trục theo 31.
- Đầu cảnh xác lập quan hệ, giữa cảnh dành chỗ cho mắt đọc, cuối cảnh giữ một điểm nối. Tránh để hai ảnh bán trong suốt chồng nhau quá lâu. Dùng travel81 và kiểm vùng giao hình theo mục 35. Ở điểm nối, cho ảnh đi trước, tiêu đề cũ rời trước khi tiêu đề mới đủ rõ. Không rung khung để tạo cảm giác nhanh.
