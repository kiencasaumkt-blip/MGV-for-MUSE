---
name: lens-path98
description: Dùng khi lập đường camera, chọn điểm nối hình, thay tiêu cự, zoom xuyên và kiểm tra quỹ đạo trong video dọc.
---

# Thiết kế đường nhìn

1. Nghe bản Nam11 cuối. Gạch động từ, từ đổi ý và từ xác nhận. Gắn mỗi từ với vật cụ thể và khung hình đọc được. Đừng coi dấu phẩy là lệnh chuyển cảnh. Nếu hai câu cùng chỉ một vật, chuyển chú ý từ toàn thể tới một chi tiết của vật đó.
2. Vẽ ba khung cho mỗi mối nối. Khung A cho biết đang nhìn gì. Khung giữa cho thấy hình nào che đường ghép. Khung B cho biết mắt đáp ở đâu. Chọn chung tâm, hướng cạnh hoặc đường nhìn. Khi chưa có lý do đổi trục, giữ hướng chuyển động qua đường ghép. Nếu không có hình nối hợp lý, dùng cắt khớp hành động.
3. Bắt đầu với khoảng 80% thời lượng do camera và chiều sâu dẫn, 20% cho cắt, biến hình hoặc che khuất. Trong các nhịp máy, tham khảo 45% tiến/lùi, 25% ngang hoặc dọc kèm thay cỡ, 15% vòng cung và 15% nhấn. Đây là gợi ý cho cả loạt. Không ép tỷ lệ từng clip. Đổi cỡ, cao độ và điểm đáp trước khi nghĩ tới thêm hiệu ứng.

## Chọn theo ý câu

- Khám phá, bí mật, con số nhỏ. Tiến dọc Z đến nút, lỗ kính, mặt đồng hồ hoặc lòng chữ. Đặt ảnh chi tiết ở sau, đúng tâm. Dùng portal nếu lỗ thực sự làm khung. Với màn hình vuông, để viền màn hình tràn khung rồi cắt khớp thay vì khoét tròn.
- Giải thích bối cảnh. Lùi từ chi tiết để lộ chủ thể, tiếp tục lùi nhẹ trong lúc đọc. Với portal out, đặt cụm cũ trên cụm mới, cho nó thu về đúng chi tiết của ảnh toàn. Tiếp tục cùng hướng sau khi mặt nạ khép.
- So sánh. Hai cụm ở hai tọa độ trong cùng thế giới. Dịch eye và aim cùng hướng, thay khoảng cách 8–20%, cho một vật gần lướt qua rìa nhanh hơn hậu cảnh. Không trượt cả trang đều tốc độ. Lên cao để lộ mặt bàn, hạ thấp để nhấn chiều cao.
- Chất liệu, kích thước. Đi vòng ngắn quanh điểm ngắm cố định. Với ảnh cắt chỉ dùng góc nhỏ, đổi ảnh đúng góc khi thấy cạnh bị bẹt. Vòng lớn cần mesh hoặc nhiều góc chụp có thật. Không dựng mặt sau từ tấm ảnh phẳng.
- Đảo kỳ vọng. Giữ cỡ chủ thể khi đổi khoảng cách và bù tiêu cự. Nền thay tỷ lệ tương đối mới thấy hiệu quả. Với nền trống bỏ thủ pháp này. Chỉ giật nhẹ đúng một từ đắt, hồi về vận tốc trôi, không rung cả câu.

## Cài đặt

Trong paper7.json, world95 phủ [0,frames), mỗi segment có khóa cuối tại out. eye và aim là tọa độ thế giới, Y hướng xuống, Z dương về máy. space95 là độ dời so với tâm lớp. Đừng cộng tọa độ màn hình hai lần. zoom95 tăng làm hẹp góc nhìn. Tiến eye tạo thị sai. lens81 chỉ kiểm soát vùng rõ trong ảnh. Để phụ đề ngoài thế giới. 

move98 trên khóa ĐÍCH tác động đoạn đi tới khóa ấy. arc và lift là độ lệch X/Y theo đơn vị thế giới, push dương kéo máy gần thêm ở giữa, âm lùi thêm, giới hạn ±0.45. Thử arc 25–85, lift 10–40, push 0.02–0.08. Biên độ về 0 và đạo hàm bằng 0 ở hai đầu. Tránh push quá lớn làm máy lùi trước khi đáp. Với lockSize true đặt zoom cuối bằng zoom đầu nhân khoảng cách eye–aim cuối chia đầu, sai số tối đa 1%. Ví dụ giữ aim ở gốc, Z từ 1800 tới 1350, zoom từ 1 tới 0.75. Kiểm tra hình thật vì công thức chỉ giữ cỡ quanh điểm ngắm.

Ở 30 fps, bắt đầu thử 14–22 frame cho chuyển lớn, 30–65 frame cho nhịp đọc. Trôi 2–5% cỡ hình mỗi giây lúc đọc, tăng tốc ở giữa chuyển rồi giảm trước từ khóa. Không nhân tốc độ voice để ép khớp. Nếu gấp, rút ngắn quãng đường. Tránh để một lớp xuyên sau camera, cạnh lớp lộ ra, hoặc chữ chưa kịp đọc đã bị cuốn qua.

## Mở cảnh

Xem ../../examples/lens98.json. portals98 dùng tọa độ pixel trên màn hình 1080×1920 sau chiếu và sau dịch CSS. center là tâm đầu, finish tùy chọn là tâm cuối. Mặt nạ tròn tăng từ 0 đến phủ mọi góc với mode in, thu ngược với out. Danh sách layers phải gồm cả nền kín và các lớp thuộc cụm chuyển. Mỗi ID chỉ thuộc một mặt nạ. Chia lớp theo thời gian nếu cần hai lần. Đặt order cụm bị cắt trên cụm còn lại. Giữ tất cả lớp bị cắt từ start tới hết end. Kiểm trước, giữa, sau ở cỡ thật. Mặt nạ không tự bám vật. Nếu hướng tâm cong rõ, chọn đường thẳng ngắn ở đoạn ghép hoặc che bằng tiền cảnh thật.

Với cảnh WebGL thật, có thể import {portal98} từ ./portal98.mjs trong mã dựng riêng. Tạo p=portal98(renderer) một lần, gắn p.texture lên vật liệu màn hình không chiếu sáng của cảnh A. Trước khi vẽ A gọi p.draw(sceneB,cameraB) chỉ khi nhìn thấy cửa. B không chứa mặt lấy mẫu chính texture này. Khớp aspect ảnh, đặt UV đúng, không áp tone mapping hai lần. Sau lượt cuối gọi p.dispose(). Không dùng cho lớp HTML. Ưu tiên mask CSS trong motion7 với ảnh cắt. Không chạy cả hai đường cho cùng một cửa.
