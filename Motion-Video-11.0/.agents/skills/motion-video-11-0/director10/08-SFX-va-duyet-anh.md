Đọc trước [quy tắc ưu tiên 11.0](../director10/12-11.md).

# Phối theo sự kiện và duyệt hình

## Dựng bản âm thanh
1. Nghe thoại nguyên trước. Ghi cue thật sự cần nghe với cột từ, frame, nguồn tạo âm, chất liệu, vị trí trái/phải, độ nổi và vùng cấm che. Cảnh va → tiếng chạm dứt; bật ngược → đuôi nhỏ hơn; phát hiện → âm sáng ngắn. Chuyển máy → âm gió ở vận tốc cao nhất. Vật trôi rất chậm có thể không cần tiếng liên tục. Tách đầu, đỉnh và đuôi. Nếu không có lý do vật lý hay nhịp đọc, bỏ cue.
2. Đọc assets/sfx5/index.json, nghe mẫu, chỉ dùng ID có auto. Bật sweep11=true với whoosh và swipeDb cho đường máy, impact11=true với sfx và level cho hit chính. accents10[].sfx và db cho nhấn phụ. foley là mảng [frame,id,dB,pan] trong plan, không lấy mốc cố định từ dự án trước. Mọi lần sửa lời phải tính lại foley. Tạo nhiều lớp bằng một âm dẫn, một âm va và đuôi đáp nhỏ, không cộng ba đỉnh bằng nhau.
3. Bắt đầu với thoại ở −4 dB theo mixer, hit −13 tới −17, gió −16 tới −21, nhấn nhỏ −19 tới −26. Đây là mức tương đối theo đỉnh mẫu. Lắng nghe âm sắc và đuôi. Trong cửa sổ đông âm dưới 4 frame bộ trộn giảm một số nhấn phụ xuống tối đa −23. Vẫn phải kiểm foley bổ sung và ranh giới hai cảnh. Không lặp một mã pop cho mọi tiếng. Gộp chữ đi thành một nhịp, câu giá ưu tiên phụ âm và phần đơn vị.
4. Ở 48 kHz, 1 frame bằng 1.600 mẫu. Điểm bắt đầu âm = frame × 1.600 trừ độ trễ đến onset. Với swipe dùng đỉnh thực trong vùng đầu mẫu. review/spot99.json ghi frame, mã, dB và bù mẫu. Nếu lệch chỉ một âm, sửa điểm onset hoặc cue, không kéo cả bản thoại. Kiểm hai kênh và mono, nghe nhỏ để thấy chữ bị lấp. Tránh cắt đuôi ở cuối video. Không thêm nhạc.

## Từ ảnh xem trước đến duyệt thật
Chạy press99.py film99.json --preview. Xem review/film99-*.jpg. Với mọi beat nhìn f−5, f−2, f−1, f, f+1, f+2, f+6, f+18 nếu có. Với marks10 xem −3,0,+4,+11. Kiểm hướng di chuyển, có ai che chi tiết, cạnh khung chém qua nét mặt, chữ mất dấu, mảng đỏ lặp, nền bẩn và bóng xa vô lý. Hình lúc đang chuyển có thể tràn, kiểm phải đọc đủ sau ổn định. Đừng duyệt từ contact sheet thu nhỏ duy nhất.

Từ review/look10.template.json tạo review/look10.json. Giữ story và renderer là hash thật. Với mỗi f ghi visible mô tả thật nhìn thấy riêng, change ghi hành động đã quan sát giữa các mốc, rejectSeen=false chỉ khi không gặp lỗi đã chỉ định. Nếu thấy lỗi thì sửa mã hoặc story, bind và xem lại. Khi file thay đổi kiểm lại preview và ghi biên bản mới. Trình kiểm chặn thiếu dữ liệu và biên bản cũ, không xác minh được tính trung thực của nhận xét. Khi mất khả năng xem, dừng ở preview và nêu lý do. Không tự điền PASS.