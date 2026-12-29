Đọc trước [quy tắc ưu tiên 11.0](../director10/12-11.md).

# Thử khả năng tự dựng của Neon

## Phân biệt ba vai trò
Đạo diễn chọn ý, nhịp, hình, diễn xuất và quyết định sửa. Người viết cảnh biến lựa chọn thành toán chuyển động, thứ tự lớp, ánh sáng, âm và code. Máy xuất đọc đúng các tệp đó và mã hóa. Một lần Neon gọi lệnh xuất không chứng minh nó đã tự làm hai phần trước. Ghi vào review/director.md ai thực hiện và thay đổi nào có thể tái dùng. Không suy diễn người dùng nhập kịch bản sai vì một demo đẹp hơn.

## Phép thử trước khi kết luận
1. Phiên mới chỉ nhận “Dựng video theo kịch bản và tư liệu kèm theo bằng skill trong workspace”. Ghi đường dẫn thật, model, hash script, model giọng, mẫu giọng, font, thư viện SFX và dữ liệu nguồn. Chụp bản kế hoạch và lệnh xuất. Không truyền lại mã cảnh viết tay từ phiên thử cho lượt kiểm tự động.
2. Chọn hai đoạn khó khác nhau khoảng năm giây theo ý. Ví dụ A có tương tác chuyển động đồng bộ và B có giọng đọc số, bằng chứng sản phẩm. Thử khả năng tổng quát trên A và B. Muốn đo một thay đổi cụ thể thì giữ chính đoạn, tài sản, âm, model và encoder để so trước–sau. Không gộp hai loại thử thành một kết luận.
3. Xem đồng thời ở 100%, 25%, tốc độ thường, chậm và từng khung quanh chạm. Lần một tắt tiếng, lần hai solo giọng, lần ba nghe cả mix. Đối chiếu mẫu ở động tác tương đương như bám vật, zoom xuyên, chuyển nét, giữ bảng. So trọng tâm, tương phản, kích thước chủ thể, độ che, nhịp hãm và cách âm đến. Không cố sao chép chính tài sản, lời hoặc tọa độ.
4. Biên bản gồm mã cảnh, timestamp, sai khác, nguồn chứng cứ, một thay đổi, tệp mã thực sự chạy, kết quả trước và sau, rủi ro mới. Nếu AI phải sửa riêng một cảnh, tìm quy tắc tổng quát. Ví dụ thay vì đóng đinh trục kim, bắt đo pivot bằng tỷ lệ ảnh sau mask rồi cho renderer đọc. Thử lại trên đoạn khác. Không đạt nếu chỉ ví dụ làm sẵn chạy được.
5. Tự hỏi theo từng bước. Dữ kiện nào mất? Chi tiết nào sai vật? Tiếng nào khó nghe? Nếu tắt camera còn đọc ra hành động không? Trường JSON nào chẳng có nơi dùng? Đổi tệp có làm biên bản cũ hết hiệu lực không? Câu nào SFX lấn? Ảnh mốc nào thiếu? Nếu không có bằng chứng, ghi chưa kiểm, chọn cách thử ít tốn nhất để bác bỏ trước khi xuất lại.

## Ca kiểm nội bộ trong lần nâng cấp
Bản ghép hai câu với khóa và kính lúp dùng VoiceStudio Drama 3, press99.py và NVENC chạy cục bộ. ASR và nghe phát hiện một take đọc sai đầu câu dù trọng âm đúng. Thu lại, chọn câu “Đừng quên kiểm tra giới hạn trước khi mua!”. Bản mẫu giọng đi kèm là hai câu đã chọn, chưa có hiệu ứng. Ở lượt kiểm chuyển cảnh, đỉnh sai khác độ sáng trung bình giữa hai khung trong vùng kiểm giảm từ 62,03 tại f84 còn 33,97 tại f85 sau khi dùng cửa thu quanh vùng nối match. MP4 thử có 164 khung, 30 fps, −10,5 LUFS và −1,8 dBTP. Đây là ca kiểm mã cục bộ, chưa chứng minh phiên Neon mới tự dựng toàn phim đạt như demo. Không áp các chỉ số thử đó lên mọi phim.