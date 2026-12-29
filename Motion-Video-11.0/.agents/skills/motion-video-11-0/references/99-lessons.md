# Bài học kiểm chứng 9.9

Mẫu 9 cảnh do REA phân đoạn. Dùng ảnh mẫu người dùng để so bố cục, nhịp và độ sáng, không chép chủ thể và âm nhạc. Neon Medium thực thi render qua agy và NVENC. Bảng scene có phần Neon đề xuất, có phần Codex viết và sửa. Chưa chứng minh chất lượng tương đương khi chỉ gửi một câu lệnh trên kịch bản mới.

- A, 5 giây. Đồng hồ → phím → khóa. Mốc đưa phím trước âm “xuất”, đầu ra trông như ba tấm ảnh. Dùng cue từ voice thay cho chia đều thời gian, chọn mốc hành động thực. Không dùng bóng sàn dưới phím lơ lửng.
- B, 5 giây. Phi hành gia → Trái Đất → chân trời. Mép đế lem và chuông chen chữ “Kìa”. Kiểm alpha ở zoom lớn, loại nguồn kém hoặc sửa mask. Giảm tiếng xác nhận, tránh đỉnh cùng âm tiết.
- C, 5 giây. Đĩa sáng → Trái Đất với vệt sáng. Khi lùi thấy vệt lặp sát biên vì vùng vẽ thiếu. Mở rộng nền qua khung máy, không lặp texture nguyên cảnh. Nghe và thay câu phát âm chưa đạt.
- D, 5 giây. Hố va chạm → trăng → vùng sáng. So trước/sau cú lùi, tránh lộ rìa, kết hợp mở qua tâm và độ sâu. Khoảng trống, độ tách chữ ảnh và tốc độ cảm nhận quan trọng hơn nhồi nhiều hiệu ứng.
- Bản 10 giây. Rà sát trục quay và thấy lệch do hộp PNG có alpha thừa. Đo pivot theo ảnh sau xử lý. Không dùng lại số đo. Rà tiếp ngay lúc cắt mạnh ở khung 132, soi từng khung có chủ thể mới thật sự giữ hướng nhìn không.

Muốn đo khả năng dùng lệnh ngắn, chạy A/B độc lập với hai đoạn kịch bản mới, giữ cùng phiên bản, ảnh, giọng, model và preset. A chỉ nhận kịch bản. B có bảng đạo diễn. Ghi các lần sửa, so trước nén, sau nén và mức khớp lời. Nếu chỉ B đạt, chuyển phần can thiệp thành quy tắc và code rồi thử cảnh khác. Không suy diễn chủ thể cũ của Animation Affiliate sang Motion Video.
Xem [bảng dựng thực tế](../examples/orbit99/README.md) nếu cần so mẫu.
