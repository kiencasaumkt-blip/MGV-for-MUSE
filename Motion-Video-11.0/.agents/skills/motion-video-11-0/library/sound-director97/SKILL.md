---
name: sound-director97
description: Dựng tiếng động theo sự kiện, phối lớp, giữ lời rõ và kiểm tra tiếng trên MP4. Áp dụng cả video ngắn và dài.
---

# Chỉ đạo âm thanh 9.7

## Thiết kế trước khi trộn

Lập bảng từng cụm lời: từ nhấn thật, frame, đối tượng, động tác, chất liệu, hướng, độ mạnh, tiếng chính, tiếng đón, tiếng đuôi và phần cần nhường lời. Mỗi động tác người xem cần chú ý có phản hồi âm thanh. Một sự kiện quan trọng có thể có nhiều âm bổ trợ, nhiều chuyển động cùng một ý chỉ cần một điểm nhấn. Mọi chữ phụ đề nhận một nhịp nhẹ hoặc dùng chung điểm nhấn gần đó. Không phát tiếng mỗi ký tự, không lồng tiếng cho chữ ma, chỉ mục tĩnh, hạt và camera trôi chậm. Không nhạc. Không tự chọn file ngẫu nhiên khi render lại.

- Hook. Tìm âm tiết đầu có nghĩa. Nếu lời bắt đầu bằng xưng hô, sửa lời để câu cảnh báo vào ngay rồi mới xưng hô. Chọn một attack sáng, rõ, dứt trong 0,5 s đầu. Nếu đầu phim không đủ thời gian cho tiếng dẫn thì bỏ tiếng dẫn. Đừng dồn chuông, giật, click và bass lên cùng âm tiết.
- Chất liệu. Tay bấm chọn click khô, xoay khóa dùng kim loại ngắn, đếm ngược dùng nhịp cơ, mở thẻ dùng tiếng quẹt, chạm giá dùng xác nhận gọn. Dùng spot.py từ khóa và --preview Qxxx. Nghe mẫu thực, không suy theo tên. Chỉ dùng âm được phép, không cắt nhạc làm hiệu ứng. Nếu thiếu đúng vật liệu, chọn tiếng trung tính gần động tác. Không nhấn từ nối chỉ vì đó là chữ đầu beat. Khóa từ, id, vai và lý do tại hits9, kiểm tra lại sau direct9.py sync.
- Camera. Khi máy tăng tốc, để tiếng khí đi phía trước, đỉnh lướt đi cùng tốc độ hình chiếu lớn nhất. Khi dừng tại giá, tiếng click hoặc hit khớp frame đọc rõ. Lia tới phải thì kiểm hướng chuyển động thực trên màn, camera sang phải thường khiến chủ thể đi trái. Tiến sát dùng âm hút gọn; lùi mở không gian dùng đuôi thoáng. Nếu lia và zoom cùng lúc, một tiếng lướt chính đủ. Hành động từ shader hoặc module riêng khai accents96 theo frame thật, không tự tạo lớp phụ bằng thêm một hit chính cùng frame.
- Cắt. Cho tiếng sau vào sớm để gợi hướng, để dư âm trước qua điểm cắt khi hai ý liên tục. Khi đổi ý đối lập, rút đuôi trước để tạo khoảng ngắn tương phản. Trước đoạn số nhiều, ưu tiên phụ âm và chữ số. Giữ khoảng nghỉ tự nhiên giữa câu.

## Cơ chế có sẵn

1. direct9.py sync khóa mốc lời. text_sync.py lấy thời điểm hiện trên màn hình. score96.py chạy lại world95.mjs trong Node, lấy mẫu theo frame, tính điểm nhìn trên mặt phẳng z=0, vận tốc ngang dọc và biến thiên log của zoom/độ sâu máy. Đây là ước lượng theo mặt phẳng tham chiếu. Với mặt khác z hoặc dolly bù zoom, xem video để xác nhận. Chỉnh keys hoặc khai hit đúng động tác. Cộng thêm tiếng ở từng lớp hình chuyển mạnh. Mốc f ở 30 fps tương ứng f × 1600 mẫu tại 48 kHz. Đặt attack theo trim_ms, không mặc định đầu file là điểm rơi.
2. score96 tạo hit chính và nhóm covers96. Gần nhau ưu tiên từ đã khóa, cut, lia, zoom, tiêu đề, vật rồi tick. Gộp các tick cách mốc đã có tối đa ba frame, không dùng khoảng gộp đó như dung sai cho hit chính. Chọn nhiều tiếng gõ nhẹ luân phiên, tránh cùng âm nổi hai lần liền. Bộ mix cắt đuôi theo khoảng trống. Không cắt mất đầu tiếng hoặc để đuôi kéo qua câu sau.
3. layers97.py phối thêm từ kho đã kiểm. Tiếng dẫn đảo chiều trước 110 ms khi chuyển máy, 155 ms trước nhấn lớn nếu đủ chỗ. Cú trầm lọc thấp sau 14 ms cho cảnh báo, chốt giá hoặc cắt. Đuôi sáng sau 54 ms cho bằng chứng, CTA và tiêu đề có khoảng trống. Biên độ phụ thấp hơn chính. Có thể cộng nhiều lớp nếu chúng làm việc khác nhau. Xem review/layers97.json. Nếu âm đầu nhọn che giọng, rút tiếng đón hoặc tắt lớp phụ đúng mốc. Không đặt mục tiêu số tiếng bắt buộc.
4. Trong sound.json có thể đặt "layers97":{"71":{"dry":true},"245":{"gain":-2}} để bỏ lớp phụ hoặc chỉnh gain phụ −6 tới +3 dB theo frame hit thực. overrides96 dùng cho hit tự sinh, ví dụ "overrides96":{"105":{"id":"Q025","delta_db":-2}}. Từ khóa do hits9 quản lý. Sau bất kỳ thay đổi nào chạy lại finish96.py --check. Đừng sửa file report đầu ra thay dữ liệu gốc.
5. Mix làm mềm phần tranh dải 1,35–4,85 kHz của bus hành động khi có lời. Pan nhẹ theo chiều đi ngang, giữ giọng và tiếng trầm gần tâm, thử mono. Đặt thử trần peak từng mẫu trước master: hook −4 đến −7, impact −6 đến −10, vuốt −10 đến −15, tựa −12 đến −17, phụ −17 đến −23, đuôi nhẹ hơn. Đây là khoảng thử theo tai, không phải LUFS của video và không phải điều kiện phải ép mọi tiếng to bằng nhau. Đọc review/mix-v5.json. Nếu tiếng chữ thấp hơn giọng trên 13 dB RMS toàn clip, nghe riêng đoạn chữ dày để phân biệt do vắng tiếng hay bị chìm. Không bù bằng tăng toàn bus. Thử trên loa điện thoại. Chữ vẫn nghe được khi nghe nhỏ, phụ âm và giá vẫn rõ khi nghe lớn.

## Kiểm soát chất lượng

Đọc review/sfx-plan.json và review/layers97.json, nghe actions.wav, text-sfx.wav, effects.wav, mix.wav rồi AAC trong MP4. So đầu clip, đoạn lia, tiếng bấm, giá và đuôi; ghi frame dự kiến và thực tế cho từng mẫu nghi ngờ. Với điểm gõ cứng, đề ra sai số tối đa nửa frame 16,7 ms, nghe riêng tiếng dẫn và tiếng đuôi để không nhầm chúng với lỗi lệch. Đo chênh tương quan toàn file chỉ phát hiện dịch tổng, không đảm bảo từng hit. Khi lệch, chỉnh trim_ms hoặc hit gốc rồi mix lại, kiểm phụ âm, không dịch toàn bộ giọng. Đọc quiet96, uncertain_hits và lag_ms. Master mục tiêu −10,3 LUFS-I ±1 và ≤−1 dBTP trên AAC; nếu vỡ thì giảm mẫu gắt hoặc trần master, không nén giọng mạnh thêm. Chặn bản thiếu SFX. Báo trung thực mọi chỗ chưa nghe được. Bản nghe thử dùng lại giọng có sẵn không thay cho kiểm thử TTS mới.

Khi kênh chữ rất thấp so với lời, mix_engine96 chỉ bù các nhịp đang có lời, tối đa 5,5 dB và có trần đỉnh riêng, không tăng tiếng trong khoảng nghỉ. Xem textCompensationLimit97 trong review/mix-v5.json. Con số này là mức bù tối đa được phép trong lượt trộn, không phải mức tăng thực của tất cả các tiếng.
