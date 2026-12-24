# 7.1 · Nano Banana 3 là công đoạn sản xuất hình bắt buộc

Làm sau 26. Chỉ dùng model gemini-nano-banana-3 cho các lớp minh họa của quy trình này. Không thử model khác khi hết lượt. Không lấy ảnh xem thử, ảnh tìm được chưa xử lý, slide chữ, hình SVG hoặc bảng giá làm hình thay thế. Biểu đồ, mảng đỏ, luồng sóng, nhãn và số có thể bổ trợ sau khi có hình. Bằng chứng gốc như hóa đơn, giao diện, ảnh so sánh giữ trên lớp riêng, không đưa qua máy tạo ảnh làm thay đổi nội dung. Gắn lớp minh họa có ý nghĩa trong cùng nhịp, tách rõ đâu là minh họa. Nếu người dùng muốn đổi quy trình, tuân thủ phạm vi mới và nêu rõ khác biệt.

## Sản xuất theo lô, chỉ ráp khi đủ

1. Đọc toàn bộ review/shotlist71.md. Xem review/references71.html và mở nguồn ở cỡ thật. Đánh giá hình khi bỏ màu. Sắp lại references để ảnh đầu là định danh, sau đó là góc, vật liệu và tư thế. Sửa plan71.json rồi chạy lại fetch nếu thay. Không chỉnh tay images7.json để đi đường tắt. Giữ riêng thư mục assets/nb3.
2. Chọn một hình trụ cho từng nhóm đồng nhất. Viết mô tả thị giác bằng cụm cụ thể, nên dùng tiếng Anh cho subject và composition khi hữu ích. Dùng ống kính chân dung tầm trung cho người, gần trực diện cho hình so sánh, macro cho chi tiết. Chừa rìa 8–15% cho thị sai, ghi bên trống cho tiêu đề. Giữ da, kim loại, kính, nhựa khác nhau sau khi bỏ màu. Hướng sáng chính cao bên trái, viền đối diện dịu. Tách lớp cần alpha thật. Không vẽ chữ, mảng đỏ, bokeh hoặc bóng đổ nền sẵn. Dựng thêm các thành phần ấy ở bước sau để kiểm soát độ sâu.
3. assets/nb3/<id>.png là một file thật cho mỗi việc. Cảnh có một người ở ba tư thế cần ba trạng thái giữ đúng tóc, áo, mặt, tay và điểm nhìn. Có thể lấy ảnh đã duyệt làm tham chiếu phụ cho job sau, không thêm vào chính job đã tạo ra nó. Chạy lại fetch để cập nhật lệnh. Giữ nguồn nhận dạng ban đầu. Một cận cảnh phải cho thấy thêm thông tin. Dừng tạo các biến thể không thay đổi điều người xem hiểu.
4. Chỉ dùng một trong hai đường dưới cho cùng job. Không ghép ảnh text-to-image vô điều kiện khi thiếu references. Nếu chưa có quyền model hoặc tài khoản không dùng được, giữ lại cả bảng và job đã chuẩn bị, báo đúng phần thiếu, không xuất phim chữ thay thế. Nếu phản hồi lỗi quota, không gọi lặp vô hạn. Không lưu token API vào thư mục.

### Khi Antigravity có công cụ ảnh

Đọc từng phần tử review/nano7-jobs.json. Chọn đúng Nano Banana 3, đính kèm đủ tệp refs theo thứ tự. Truyền prompt, ratio, background từ job. Kiểm tên model trong thông tin công cụ, lưu PNG tại out. Ghi mã trả về thật hoặc tham chiếu do công cụ tạo. Ví dụ cú pháp:

    & $py "$S/scripts/plan71.py" register --job b01 --model gemini-nano-banana-3 --request-id "$actualToolReference"

Không ghi tên model theo mong muốn nếu công cụ không cho biết model đã dùng. Không tự tạo mã, sao file có sẵn hoặc sửa log. Đây là bản ghi đối chiếu cục bộ từ công cụ, không phải chứng nhận của Google. Nếu thiếu dữ liệu, dùng đường API đã cấu hình hoặc báo thiếu. Không dùng một ID cho nhiều job độc lập.

### Khi dùng API đã kết nối

    & $py "$S/scripts/nano7.py" images7.json --run --only b01
    & $py "$S/scripts/nano7.py" images7.json --run

Thay b01 bằng id trụ thực tế. Xem ảnh trụ trước khi chạy toàn bộ. Lệnh dùng bộ tạo đi kèm, model Nano Banana 3, ảnh tham chiếu và định dạng PNG. Tự ghi mã tương tác khi dịch vụ trả về. Lần sau dùng lại kết quả có cùng job và hash hợp lệ. Nếu lần trước ngắt sau khi tạo ảnh, kiểm kết quả và log trước khi chạy lại. Không ghi đè tác phẩm đã duyệt. Nếu cần tạo lại riêng một ảnh dùng id mới, sửa cả id trong beats và images. Lệnh không cấp khóa hay hạn mức. Đọc 23 để cấu hình.

## Duyệt hình và chuyển sang dựng

    & $py "$S/scripts/plan71.py" inspect

Mở review/renders71.html và từng ảnh gốc. Đối chiếu mốc trong shotlist. Hình nào sai thì sửa ảnh đó trước, không che bằng blur. Neon tự điền review/inspect71.json, giữ nguyên id và sha256. observed ghi chi tiết thực sự thấy và lý do hình khớp hành động. edge_check ghi cạnh alpha, viền, vật liệu, lỗi tay hoặc hình học, khoảng thở. Chỉ đặt approved=true sau khi quan sát. Không tự duyệt đồng loạt bằng script. Đặt cạnh nhau ít nhất các cặp trước/sau, toàn/cận và nguồn/ảnh mới. Nền trong suốt phải có cả vùng trong và vùng đục, không phải caro in sẵn. Cầm đồ vật thì ngón tay và điểm chạm phải đúng. Biểu cảm không đổi người. Chữ hoặc con số sai phải loại. Lưu đánh giá riêng cho ảnh mới khi hash đổi.

    & $py "$S/scripts/plan71.py" ready

Sau dấu mốc này mới bắt đầu dựng. Mở review/ready71.json và dùng chính file trong danh sách. Với layer kind=image, đặt src bằng file đó. Với mô hình 3D thực, khai module, host có textures ghi đúng đường dẫn đã dùng, nạp texture vào vật liệu và kiểm khung dựng. Thay asset hoặc kịch bản phải chạy lại các bước liên quan. Không gắn ảnh vào DOM ẩn để qua kiểm tra.

    & $py "$S/scripts/plan71.py" verify
    & $py "$S/scripts/artcheck.py"
    & $py "$S/scripts/text_sync.py"

Bộ kiểm tra đối chiếu từng câu với thời gian, nguồn và lớp hình. review/on-screen71.json đếm frame thấy hình chính đúng đoạn. Mức sàn 60% từng beat để dành khoảng cho che cắt, mục tiêu nhìn thấy hành động trong cả nhịp. Kế hoạch toàn phim vẫn cần ít nhất 70% thời gian minh họa theo artcheck. Nếu thấp, đưa hình vào sớm hơn, giữ lâu hơn hoặc sửa camera, không ẩn chữ “chưa” hay thay bằng ảnh thừa. Kiểm tra DOM không phát hiện được mọi vật bị che và không nhận xét được ảnh có thẩm mỹ. Xem contact sheet và MP4 thật. Không báo hoàn thành chỉ dựa vào trường approved hoặc một tên file.

Khi xem review/on-screen71.json, kiểm thêm trường seen. Từng ảnh đã hẹn ở nhịp đó phải vào khung đủ để kiểm được ít nhất một lần. Phần nhìn thấy của hộp ảnh phải lớn hơn 0,3% khung và độ đục cộng dồn lớn hơn 24%. Hình chủ đạo cần vượt 3% khung trong ít nhất 60% số frame mỗi nhịp. Đây là ngưỡng phát hiện lỗi kỹ thuật. Hộp ảnh còn có vùng trong suốt, vật có thể bị che và canvas có thể chưa vẽ đúng texture. Tự xem khung nét ở đầu, giữa, cuối và điểm hành động. Chỉ duyệt khi đúng vật, nhìn rõ và diễn đạt đúng lời.
