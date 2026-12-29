---
name: sound96
description: Phối âm theo lời, chuyển máy, zoom, lớp chữ và hành động cho Motion Video 10.0. Dùng cả khi làm thử.
---

> 9.7 ưu tiên image-economy97, art-direction97, lighting97, sound-director97 và tài liệu 44 từ SKILL.md chính. Giữ các tên lệnh kế thừa trong gói.



# Chỉ đạo âm thanh 9.6

Mục tiêu là nhìn thấy hành động thì nghe thấy phản hồi đúng lúc. Không cho cảm giác đang nghe bàn phím chạy liên tục. Nghe thử ở âm lượng nhỏ và ở mono. Giọng Nam11 đứng trước, hiệu ứng rõ, không nhạc. Hướng dẫn này ưu tiên hơn các ví dụ cũ về pop/ting và mức âm.

1. Lập danh sách điểm nhấn khi vẽ storyboard. Gắn sfx trong hits9 cho từ đầu và động từ mang nghĩa. Lấy frame từ chữ thật sau voice.py. Nhấn cảnh báo bằng warning hoặc shock, thao tác bằng touch, bằng chứng bằng proof, số tiền bằng offer. Nếu cùng lúc có tiếng chuông, text và vật, chỉ chỉ định một hiệu ứng chính. Đặt mỗi điểm nhấn chính cách nhau ít nhất 6 frame, không dùng cùng họ sát nhau. Giữ hook trong 0,5 giây đầu. Không cài tiếng giật kéo dài vào mọi câu.
2. direct9.py sync khóa lời trước. text_sync.py quan sát chữ trên khung. score96.py đối chiếu đoạn world95, chiều sâu, thay đổi tiêu cự, đổi phòng, cuts, lớp hình và động tác có hits9. Camera trôi rất nhẹ không cần âm nền kéo dài. Cú lia rõ dùng vuốt, đẩy gần hoặc kéo xa có tiếng lướt riêng, hard cut có âm chạm. Chọn mốc tốc độ rõ nhất. Nếu điểm ước tính không khớp chuyển động đã xem, thêm accents96 theo frame thật để ưu tiên động tác, và dùng key camera sát nhịp chủ đạo. Không dịch voice để đuổi hiệu ứng.
3. Mỗi lần chữ tiêu đề di chuyển hoặc lộ rõ có nhịp nhẹ, phụ đề gõ dùng tiếng khô cực ngắn ở đầu từ. Không bắn tiếng riêng trên mỗi ký tự hay dấu tiếng Việt. Từ quá gần nhau được chia sẻ một tiếng. Chữ trang trí rất nhỏ cho silent:true khi không cần chú ý. Động tác do module hoặc shader tự vẽ phải khai báo rõ trong sound.json. Ví dụ "accents96":[{"kind":"move","frame":36,"why":"mép hộp lướt ngang"},{"kind":"zoom","frame":58,"why":"tiến sát tem"},{"kind":"title","frame":83,"why":"giá hiện rõ"}]. Các loại gồm cut, move, zoom, room, title, object, tick. Frame tính từ 0. Chỉ giữ những mục có thật.
4. Mặc định gain_db=5.3 dB, tăng 3 dB so với 2.3 ở công đoạn đặt điểm chính trước giới hạn. Hook có trần riêng. Các âm phụ có mức riêng trong score96.py, không cộng hai lần. Những mốc sát nhau chia sẻ âm hoặc đuôi thay vì cộng nhiều tiếng lớn. Kiểm origin96 và covers96 của mỗi hit trong review/sfx-plan.json. Tối ưu phối hợp thay vì tối đa số tiếng. Nếu chói, thay bằng âm khác họ, bỏ tiếng chồng, rút còn 60–120 ms hoặc giảm 1–2 dB. Tránh một mã âm nổi lặp ngay, ưu tiên thay sắc thái, không đổi âm ngẫu nhiên giữa các lần render.
5. Chạy mix.py sau khi đồng bộ. Nghe riêng audio/effects.wav, sau đó nghe mix.wav và AAC của MP4. Kiểm opening, thay cảnh, điểm zoom và nhãn giá. Khi phụ âm giọng nói bị che thì giảm riêng tiếng trùng và nghe lại. Nếu một âm quá yếu, xem nguồn, thời gian đầu âm thực, cân lại rồi trộn từ stem. Không boost toàn video đã giới hạn. Mục tiêu −10,3 LUFS-I, đỉnh AAC không quá −1 dBTP. Đo cả độ nghe rõ sau nén qua mgv_qc.py. Nếu báo REVIEW hãy nghe các frame nghi vấn và ghi kết quả.
6. Dù thử ngắn vẫn dùng bộ trộn. Không đưa Nam11.wav hoặc audio/voice.wav thẳng vào FFmpeg làm bản giao. Nếu dùng mẫu có sẵn cho bài test được yêu cầu riêng, dùng mix_engine96.combine(plan,cfg) trong thư mục thử riêng có audio/voice.wav đã khớp thời lượng, review/text-cues.json thật, cues.json, timeline.json, paper7.json, sound.json. Không tạo báo cáo giả để bỏ qua kiểm duyệt. Nêu rõ khi chỉ thử một phần. Video thông thường bắt buộc qua finish96.py.

## Sửa đúng tiếng bị chìm hoặc gây chói

Tìm frame thực của hit trong review/sfx-plan.json. Nếu origin96 là word, sửa sfx gốc của hits9 và chạy lại các bước có liên quan. Với âm tự động, thêm trường này trong sound.json rồi chạy lại finish96.py --check.

    "overrides96": {"83": {"id": "Q101", "delta_db": -2}}

Đây là ví dụ khi có tiếng phụ đúng frame 83. Đổi mã theo kho đã nghe. Có thể chỉ dùng delta_db (từ −6 đến +3) hoặc trim_ms tính từ đầu file gốc khi có khoảng lặng đầu mẫu. Kiểm tra lại sau khi đổi thời gian đọc vì frame có thể dịch. Các hit chia sẻ cùng một tiếng thì sửa tại frame của tiếng chính. Khi tăng âm, luôn so với giọng ở cùng khoảnh khắc. Không bù tiếng gõ chìm bằng tăng cả đoạn. Nếu lời nhanh, gộp tiếng sát nhau và giảm đuôi. Tắt nghe các lớp hình trang trí vô nghĩa, giữ nhịp nghe được cho mỗi cụm chữ xuất hiện. Nếu review/mix-v5.json có quiet96 khác [] thì xử lý trước khi xuất.
