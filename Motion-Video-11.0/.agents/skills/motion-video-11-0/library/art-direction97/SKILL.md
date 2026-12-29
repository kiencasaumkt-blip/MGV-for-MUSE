---
name: art-direction97
description: Dẫn mắt bằng bố cục biên tập dọc, ảnh tràn khung, chữ đa tầng và camera trong không gian Three.js.
---

# Trước khi viết keyframe

Đọc 43, 41, 42, camera-direction95, spatial-composition. Mỗi ý cần một câu mô tả người xem sẽ nhìn gì trước, nhận gì sau, từ nào trong voice chốt nhận thức. Ví dụ “đừng bấm” → ngón tay sát phím, đường đỏ chặn khoảng tiếp xúc, tựa nằm sát đường, vệt nhìn trượt từ phím sang đồng hồ khi nghe “mười giây”. Không đẩy một ảnh khác từ dưới lên mỗi câu.

## Vẽ bối cảnh có chủ đích
- Canvas 1080×1920. Dựng 6 lớp khi cần: giấy sáng liên tục, nguồn sáng, chỉ dấu mép, mảng đỏ hoặc chữ lớn phía xa, ảnh và từ khóa chia trước sau, tiền cảnh gần ống kính. Tách tối thiểu 3 cao độ z, thường thử nền −550, chi tiết −260, chủ thể 0, chữ +80 và tiền cảnh +250. Đổi lại theo FOV và điểm chiếu. Luôn kiểm tại vị trí đọc. space95 là tọa độ thế giới; tính theo aim của trạm, không nhập lại tọa độ màn hình hai lần.
- Nền không chỉ là gradient. Chọn 2–3 vùng biên có liên hệ: mã chương trên trái, vạch đo cạnh phải, đường kẻ mảnh cắt góc, số tràn cạnh dưới, ảnh phụ ở góc xa. Dùng rect style bars97 cho dải nhịp dạng mã trang trí, dots97 cho lưới, keyline97 cho khung mảnh, outline97 cho nét đỏ. Không dùng mã giả như dữ liệu thật. Kích thước nhỏ và tương phản phụ. Đặt silent:true cho nhãn tĩnh. Ít nhất một vùng yên. Không rải đủ bốn góc như dấu đóng sẵn. Không lộ số bản dựng hoặc chữ nội bộ. Thay đổi cấu trúc và mật độ giữa các phòng, giữ màu, lưới và hướng sáng nối nhau.
- Ba công thức để biến đổi: (a) tay cắt mép phải, điểm chạm tại 56% x 49%, tựa trái trên, số lớn mờ sau tay, vạch dọc trái; (b) vật nhỏ đặt trên bệ lệch 1/3, khoảng thở rộng, vòng mảnh hoặc đường dẫn tràn góc, tựa ngay trên điểm lấy nét; (c) hai hình chênh cỡ, một lớn đi khỏi khung và một xa hơn, lời chốt nằm trong khoảng trống giữa hai đường viền. Luân phiên gần – xa – cận, không lặp hai cảnh liên tiếp cùng bố cục, không ép ảnh vào khung đỏ.
- Đo hộp alpha bằng detail8.py. Bề rộng hữu dụng = w đặt × bề rộng chủ thể / bề rộng file khi giữ tỉ lệ, tiếp đó tính scale và phối cảnh. Chọn theo phần có nghĩa, thường 45–85% khung hoặc 90–130% cho cận. Phép cắt chủ ý được phép ở cổ tay, vai, thân máy, đạo cụ. Bảo vệ mắt, ngón nhấn, giá, logo và bộ phận được mô tả. Không phóng cho tới khi bể ảnh. Với ảnh ít pixel dùng chi tiết chuyển động hoặc đổi góc thay vì phóng thêm.
- Poppins đậm cho từ quyết định. Kết hợp một họ phụ, dùng Lora nghiêng cho dẫn chuyện hoặc Manrope cho chức năng. Có thể chia tựa thành lớp đen sau và chữ trắng trước, tránh che dấu tiếng Việt. Đọc thử ở rộng 270 px. Phụ đề tách khỏi world, giữ chuẩn 41. Không lặp nguyên câu phụ đề lên tiêu đề. Không có nền elip.

## Chuyển máy, VFX và điểm rơi
1. Lập bản đồ phòng trước. Đặt các điểm đọc dọc, ngang, chéo và sâu, hạn chế hành trình thẳng một trục. Chọn trước vị trí rời và điểm đáp cho mắt. Kiểm tra vùng nhìn ngay trước và sau key để vật ở phòng bên không ló mép vô nghĩa.
2. Tiến gần để phát hiện, lùi để so sánh, arc nhẹ xem góc khác, lia để nối vật, đổi nét để đổi trọng tâm. Nhỏ dần trong khung nhờ camera lùi khác với zoom quang học. Không kết hợp cả hai mạnh khi đang đọc. Tại khoảng đọc, trôi 1–3% bề ngang mỗi giây làm mốc thử, tốc độ không bằng 0. Chỉ tăng trong khoảng giữa ý, thường 10–18 frame. Vào trước từ khóa để đến điểm rõ đúng tiếng. Kiểm tra tốc độ bằng hình chiếu thật. 80/20 là định hướng cảm nhận, không ép đủ số lần cắt.
3. Điểm chạm chỉ giật ngắn, hồi êm. Blur do vận tốc ở đường nối, giữ nét tại điểm đọc. Dùng occlusion hoặc match cut khi hình có trục chung. Không bóp méo bàn tay, logo hoặc làm giả góc sau từ một ảnh phẳng. Chỉ dùng hình học thật khi cần góc nhìn lộ mặt bên. Để shader tiền xử lý chất liệu, không chạy lại shader toàn ảnh mỗi frame. Giới hạn wipe/fold/iris theo 8.1, không flash cả màn hình.
4. Xem frame đầu, các điểm đọc, frame có vận tốc lớn nhất, hai phía chuyển cảnh và frame cuối. Nếu cảnh lặp, thử thay góc và khoảng âm trước khi gọi tạo ảnh. Nếu thấy mờ, tắt từng lớp halo, DOF, echo, kiểm pixel nguồn, giảm vận tốc. Nếu chồng chữ, chỉnh neo và thời điểm ra trước khi thu chữ. Thấy hình không liên quan phải thay bằng hình có chức năng.
