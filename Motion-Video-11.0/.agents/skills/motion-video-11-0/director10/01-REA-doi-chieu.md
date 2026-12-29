Đọc trước [quy tắc ưu tiên 11.0](../director10/12-11.md).

# Dấu vết 9.9 và bài học phải áp dụng

Đối chiếu bằng REA compare-artifacts, nhật ký lệnh, JSON, script, ảnh mốc và bản giải mã. Hai phim khác nội dung, độ dài, người thiết kế, không phải phép thử mù. Số tệp thay đổi không đo độ đẹp. Không suy luận trạng thái tư duy bên trong model. Các mốc dưới đây là bằng chứng lịch sử để chẩn đoán, không phải preset.

| Dữ liệu | Demo Orbit | Lần tự dựng film99 | Áp dụng |
|---|---|---|---|
| Phân công | Neon trả phác thảo và chạy render99.py Orbit. Mã, tài sản, chỉnh điểm neo và kiểm thử có can thiệp riêng của Codex | Neon làm nhiều bước từ thoại tới press99.py, hash JS preview trùng bản phân phối | Đọc đúng renderer, kiểm thuộc tính nào thật sự được vẽ. Có mô tả chưa có chuyển động. |
| Thời gian | Phác thảo f0/50/108/182/227, Orbit.json chốt f0/79/132/199/241 | 16 dòng, 12 cảnh, 1.948 frame. f0–239 một đồng hồ. f1084–1384 một kính lúp | Đừng cắt theo độ dài demo. Dùng ý phụ, chuyển tiêu điểm hoặc hành động để tạo thay đổi trong cảnh dài. |
| Dàn cảnh | Có tâm kim [0.4,0.733] đo riêng trên ảnh, hand 66, độ lệch, ánh sáng và foley riêng | Hai signal, hai spin, không dùng hand. Spin quay cả ảnh không làm kim chỉ đúng | Xác định chuyển động của bộ phận nào, liên hệ với động từ. Không gắn kim cho bánh răng không có mặt số. |
| Nối cảnh | Đã sửa sau những đoạn thử khác nhau và hai lượt 10 giây | 11 lần nối thành match, sweep, portal lặp vòng. repeat99.json trống do chỉ xét một thuộc tính áp đảo | Kiểm tra chu kỳ cả dãy và đọc ý trước, sau. Bài so giá có thể giữ trục có chủ ý. |
| Thoại | Cụm ngắn, giờ vào và nhịp được chỉnh thủ công | Tạo lại c01, c05, c13, c14. Từ 1.934 lên 1.948 frame. 6 câu có check alignment ở trọng âm, c06/07/09/13/14/16 | Đừng đổi giọng nếu chỉ sai nhận dạng. Nghe câu rồi điều chỉnh âm hoặc đo word_ms. |
| Hậu kiểm | Nhiều đoạn thử trước khi chốt | Có 47 ảnh thử, không có bằng chứng đã nghe và duyệt từng câu. MP4 khoảng −10,4 LUFS và −1,8 dBTP | Tổng âm lượng đạt không chứng minh giọng rõ. So solo giọng và bản phối. |

## Đọc dấu vết theo thứ tự
Lần tự dựng, các bước 43, 134, 137, 138, 150 cho thấy hai lượt thoại. Bước 156 và 163 liên quan ảnh duyệt. Bước 181 xuất phim. Sau lỗi trích hình ở 188 đã có bước 191. Đừng lấy một lỗi công cụ làm nguyên nhân mỹ thuật. Đối chiếu review/voice9.json với voice.json, rồi cues.json với film99.json, cuối cùng xem JS và spot99.json. Các log Orbit, lastdirection, neonOrbitrender mô tả ba vai trò khác nhau. Chỉ chuyển quy tắc có thể kiểm lại sang dự án mới.

Đo tại f240,650,1084,1385 trên chính phim tự dựng, sai khác RGB tuyệt đối trung bình ảnh JPEG trước mã hóa so với MP4 giải mã cùng frame lần lượt 2,61 / 3,16 / 3,35 / 2,87 trên 255. Không có bằng chứng bốn khung bị thay bố cục do encoder. Chỉ số trung bình có thể bỏ sót lỗi mép chữ. Xem crop 100% và ±3 frame. Nếu đã thấy lỗi ở JPEG phải sửa scene. Nếu JPEG rõ còn MP4 nhòe hãy kiểm chuyển màu, scale, bitrate và lệnh ghép. Không dùng kết luận bốn khung cho mọi cảnh.
