---
name: camera-direction95
description: Chọn đường máy theo lời, phối zoom, dolly, đổi trục, giật chuyển cảnh và kiểm tra chống lặp.
---
# Đọc trước 42 khi chọn đường máy
Ưu tiên hướng dẫn này hơn mẫu trượt ngang trong world95.example.json. Dùng 42 cho kỹ thuật và đọc cinematic-shot-direction/guide.md cho bố cục. Không áp một đường máy cố định cho nhiều phim.
## Mẫu 453 frame
Đây là quan sát trên hình, không xác nhận phần mềm, tiêu cự hay camera thật. 0–0,9s người và bàn đi lên, thu nhỏ, mở rộng khung. 1,43s cắt sang não, trượt ngang rồi chậm. 2,67–3,03s hình quét lên nhanh, chữ tiền cảnh lướt qua. 3,03–3,67s mở rộng trở lại và nghiêng nhẹ. 3,67–4,47s đổi sang phóng sát chữ, cắt sang toàn cảnh người trên bục. 5,33–5,9s lướt ngang, 6,67–7,5s đổi hướng rồi hãm. 8,8–10s kéo lùi và dịch dọc, 10,5–12s dịch ngang kèm tiến sát mũ phi hành gia, 13,07s cắt sang chữ nhỏ dần. Khung đứng cuối mẫu không áp dụng, vẫn trôi nhẹ.
## Quyết định cho từng câu
Ghi review/director95.json trước dựng, mỗi đoạn gồm từ nhấn, frame chạm, điểm nhìn đầu/cuối, hướng, chuyển động chính, lớp che, lý do, số frame đọc rõ. Lập 2 đường máy ứng viên. Loại phương án chỉ thay X giữa các cụm. Cho video từ ba ý, cần ít nhất hai họ chuyển động khác nhau và một thay đổi tỷ lệ thấy rõ. Không lặp hai lần kéo ngang cùng chiều liên tiếp. Hành trình chính có thể xuyên qua nhiều ý. Tỷ lệ 80/20 là định hướng chứ không ép đủ số cú cắt.
- Khơi tò mò bằng cận rồi mở bối cảnh. Tăng eye.z 15–25% qua 18–32f, hạ điểm ngắm để đưa nhóm ảnh từ dưới lên, giữ chân trời ổn định. Muốn tiến sát vật thì giảm khoảng cách eye–aim. Đặt tiền cảnh trước vật để thấy thị sai.
- Nhấn đúng một chữ bằng zoom95 (mặc định 1), không dịch vật. Zoom quang học đổi kích thước ở mọi lớp nhưng không tự sinh thị sai. Tăng 1 lên 1,08–1,16 trong 4–7f, trả về 1,02 trong 7–11f. Lệch góc roll95 1–3 độ rồi trả 0. Không rung ngẫu nhiên. Gắn SFX vào điểm đạt đỉnh, giảm âm nếu che giọng.
- Đổi ý lớn bằng đẩy xuyên chữ rồi cắt. Đặt chữ ở tâm ngắm, tăng zoom tới 2–3 lần trong 8–12f cuối. Cắt khi nét chữ hoặc vật che đủ khung, mở sang toàn cảnh đồng tâm. Nếu thiếu độ phủ thì thay bằng cắt theo hình dáng, không ép chữ méo. Giữ phụ đề ngoài máy.
- Hướng dẫn theo bước dùng quét dọc. Chênh Y giữa các cụm, không xếp thành hàng ngang. Cho eye và aim cùng đi xuống để ảnh chạy lên. Đẩy nhanh 10–18f giữa hai khoảng trôi. Không chuyển trục lúc đọc giá.
- Đổi góc nhìn bằng cung ngắn quanh chi tiết. Dịch eye.x hoặc y 120–240px khi aim giữ gần điểm chứng minh, điều chỉnh z theo cung. Chỉ quay nhỏ với cutout. Đổi chiều sau lớp che, không đảo máy vô cớ. Tránh để vật thể đi trùng vận tốc camera.
## Kỹ thuật và kiểm tra
Xem examples/mixed95.json trong skill chính, 270f chỉ minh họa. Thiết kế lại theo voice, không co cả phim vào 270f. Gắn zoom95 và roll95 vào từng key world95, bỏ trường thì trở về 1 và 0. Mỗi đoạn là một cú, không chia mỗi key thành một cú. Thử riêng từng chuyển ở tốc độ 1× và 0,25×. Đo tâm và diện tích hộp của cùng một chi tiết, so với lớp trước/sau. Nếu hai lần nối đều chủ yếu đổi X cùng dấu và tỷ lệ ít đổi, sửa lần thứ hai bằng đổi trục, tiến/lùi hoặc cắt được dẫn bởi vật. Tại frame nhấn phải còn đọc được chữ quan trọng. Kiểm đầu, giữa, cuối, frame trước/sau cắt, không để nền trống, văng ra khỏi khung hoặc lặp frame. Không làm mọi thứ cùng zoom và xoay. Giữ chuyển động chậm khi đọc. Không thêm hiệu ứng để đạt chỉ tiêu.
