# Học cách biến ý thành cảnh

> Motion Video 8.1 ưu tiên 35 cho hình ảnh, chữ và chuyển động. Các ví dụ cũ chỉ để tra kỹ thuật. Giữ giấy sáng, mực đen, điểm đỏ, ảnh đơn sắc. Chữ chính di chuyển trong chiều sâu. Chỉ phụ đề đứng yên ở đáy y=1394.

## Đọc bản V2 đã được duyệt
Xem assets/Mat-nguoi-dung-V2.mp4 và các PNG trong assets. Với FFmpeg có thể dùng select theo frame hoặc contact sheet. Xem mã assets/v2 khi cần triển khai. Mốc dưới đây minh họa cách kể một phim cụ thể, không phải số cảnh cố định.

| V2 | Điều cần học | Cách ứng dụng khác |
|---|---|---|
| F000–038 người đầu đá | Một nghịch lý và mảng màu định hướng mắt | Chọn một vật bất thường minh họa đúng câu mở |
| F039–094 bộ não | Các lớp đi lệch nhịp, chữ cực lớn ở sát máy | Xếp một chủ thể lệch trục với hình học đơn giản |
| F095–133 macro mắt | Đổi sáng/tối, đưa nét vào một chi tiết | Một con số, đầu bút hoặc giọt nước mở sang thế giới khác |
| F134–179 sân ga | Toàn rồi cận, cùng hướng nhìn | Cho thấy bối cảnh trước khi hé lộ phản ứng |
| F180–202 tua ngược | Động từ ngắn, máy cũng đổi hành vi | Khi lời nói “dừng”, cho chuyển động hãm và giảm âm nền |
| F203–266 dải phim | 3D có mục đích, chuyển nét tới ô đang được chọn | Bám đúng một chi tiết và đưa máy xuyên sang cảnh kế |
| F267–341 trở lại bàn | Lùi máy để nhận ra quan hệ giữa các hình | Trở lại tình huống đầu, cho thấy điều gì đã thay đổi |
| F342–359 câu chốt | Đổi nền, giữ vị trí chữ, để dư âm | Trả lời câu mở bằng 2–5 tiếng |

## Bài mẫu mới — thói quen mở điện thoại
Đầu vào thô “Nhiều khi tôi cầm điện thoại lên để trả lời tin nhắn, nhưng rồi quên mất mình định làm gì. Tôi có mẹo là nói ra trước khi mở khóa.”
Hook A “Bạn vừa mở điện thoại… rồi quên mất định làm gì?” Hook B “Tôi mở máy để nhắn tin. Rồi quên luôn tin nhắn.” Hook C “Khoan mở khóa. Bạn định làm gì?” Chọn A nếu nói trực tiếp với người xem. Nếu đây là lời kể cá nhân cần giữ ngôi tôi, chọn B và sửa toàn bộ lời cho thống nhất. Xem examples/voice.json cho phương án A.
- Mở với điện thoại đặt nghiêng ở 1/3 dưới phải. Một ô tin nhắn kéo dài như tờ giấy rồi biến khỏi điểm nét đúng “quên mất”. Màu đỏ duy nhất là chấm báo. Chữ hỏi nghiêng nằm trên khoảng trắng. Không dựng người đầu đá, mắt hay cuộn phim của demo.
- “Một việc nhỏ” chuyển chấm thành nút khóa giữ nguyên tâm. Cận mặt kính, ngón tay dừng lại cách nút vài mm. Hạ nền 6 dB ở nhịp nghỉ. Thay vì tăng thêm hiệu ứng, cho điểm nhìn đứng lại một nhịp.
- “Nói ra” hiện chữ “Trả lời tin nhắn” trên mảnh giấy nằm ngoài máy. Kéo nét kính → giấy, chữ trên giấy đúng phối cảnh. Từ “mở khóa” khớp tiếng click. Nếu chữ trên giấy đã thay caption, bỏ lớp chữ trùng.
- “Xong, cất máy.” lùi để thấy điện thoại úp xuống, chấm đỏ tắt, bàn tay rời khung. Trả lời tình huống mở. Dùng hai tư thế tay phù hợp hoặc footage thật, cắt theo cạnh bàn để đổi tư thế tự nhiên. Không làm bàn tay cao su.
Tất cả thời điểm xuất phát từ voice mới. Checklist cho bài này là điện thoại, ý định bị quên và hành động chốt được nhìn thấy rõ.

## Bài khác — giải thích cơ chế
Đầu vào “Trên thành ngoài ly nước đá xuất hiện giọt nước vì hơi nước trong không khí ngưng tụ khi gặp bề mặt đủ lạnh.” Mở “Nước trên thành ly từ đâu ra?” Cận giọt thật ở ngoài ly, chuyển nét qua phản xạ để thấy đá bên trong. Đến câu “hơi nước trong không khí”, lùi máy, minh họa dòng không khí bằng nét mảnh. Khi nói “đủ lạnh”, hình cắt lớp bề mặt chỉ ra giọt hình thành bên ngoài. Chốt “Từ không khí.” Tôn trọng điều kiện “đủ lạnh”. Không vẽ phân tử xuyên từ nước trong cốc ra ngoài, không thêm con số chưa được cung cấp. Đây là bài giải thích nên hình cần sáng rõ, nhịp đủ để đọc quan hệ, giọng tò mò rồi bình tĩnh.

## Kịch bản dài hơn
Tách 3–5 chương theo chuyển ý nếu cần. Mỗi chương lập mốc WAV, thay một thuộc tính lớn về cỡ hình, chất liệu hoặc hướng máy. Giữ một motif và hai vai trò chữ nhất quán. Duy trì logic nội dung, không thay hook vô cớ giữa các chương. Mỗi ví dụ phải làm rõ thêm một ý, kết thúc khi lời hứa đầu phim đã được trả lời.
