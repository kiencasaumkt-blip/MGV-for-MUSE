# Ảnh tham chiếu, Nano Banana 3 và tài sản cho 3D

Nguồn [Nano Banana 3 của Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) và thư viện đóng gói library/nano-banana-parallax. Thư viện dùng cho tách lớp và ảnh. Bỏ các chỉ dẫn trang web, cuộn, chuột và khung ngang. Video dùng 9:16, giọng thật, điều khiển bằng frame. Không tự thay model khác.

## Chọn trước khi tạo

1. Tách câu thành chủ thể, hành động, bằng chứng và chi tiết hình học để nối. Mỗi ý chính tìm một nhóm ảnh. Nên có chính diện, góc ba phần tư, chi tiết cận, ảnh đang sử dụng và vật gần ống kính. Tìm 3–6 ứng viên mỗi ý lớn, lọc còn ảnh cùng kiểu dáng, góc hợp lý, đủ quyền sử dụng. Cho phim 15 giây có thể bắt đầu từ 8–14 hình có vai trò thực, cho phim 30 giây khoảng 14–24 hình gồm cận và lớp phụ. Đây là mức khởi đầu, không phải số cắt bắt buộc. Không đếm ba bản đổi màu của cùng ảnh thành ba minh họa.
2. Ưu tiên tư liệu người dùng được phép dùng, ảnh gốc hãng phù hợp, ảnh CC hoặc kho có giấy phép. Tra nguồn ngay trang ảnh. Ghi URL, tác giả, quyền, ngày, góc, lý do chọn trong sources.jsonl. Dùng scripts/fetch_asset.py khi có URL ảnh thật. Không lấy thumbnail, ảnh có watermark hoặc tấm mờ, cắt rời tay chân. Ưu tiên cạnh dài 2000 px trở lên nếu tiến máy. Không gửi ảnh riêng tư tới dịch vụ khác khi chưa được phép.
3. Chấm từng ứng viên theo nhận ra đúng đối tượng, nhìn rõ hình khối khi bỏ màu, khoảng trống cho chữ, hướng sáng, cạnh tách và độ sắc. Sai phiên bản sản phẩm, quyền chưa rõ hoặc cần bịa mặt khuất quan trọng thì loại. Ảnh đầu mỗi lần tạo là nguồn định danh. Các ảnh sau chỉ giúp hiểu vật liệu và không gian. Không ghép nhầm mặt hoặc đời máy.
4. Chốt một ảnh trụ trước. Giữ cùng hướng sáng, tiêu cự cảm nhận, vân bề mặt, tỷ lệ và bên tay qua các lớp. Dùng bản đã duyệt làm reference kế tiếp cùng ảnh gốc. Mỗi việc chỉ cần một lớp. Hero tách nền, detail phóng cấu trúc, foreground che cắt, bridge nối hình, backplate giấy. Không in chữ hoặc màu đỏ sẵn vào ảnh. Để phần mềm dựng kiểm soát hai thứ này. Không dùng mô hình để sửa ảnh minh chứng, số liệu, giấy tờ, nhãn giá hay thay lời hứa của sản phẩm.

## Thao tác từ thư mục dự án

Đọc [26](26-dao-dien-hinh-anh.md) rồi [27](27-nano-banana-bat-buoc.md). Bắt đầu bằng plan71.json. Sau khi đã chọn tư liệu thật, chạy plan71.py fetch để tải tất cả, lập bảng ảnh và sinh images7.json. Không sửa riêng tệp được sinh. Khi cần thay ảnh hãy sửa kế hoạch và tạo lại danh sách.

Đường công cụ trong Antigravity cần chọn rõ Nano Banana 3, đính kèm các tham chiếu đã lưu và ghi mã trả về theo 27. Đường API dùng GEMINI_API_KEY hoặc GOOGLE_API_KEY từ môi trường. Không ghi khóa vào tệp, prompt, log hay repo. Chỉ dùng tài khoản được phép. Bộ gọi ở library/nano-banana-parallax/scripts chọn gemini-nano-banana-3. Xem [tài liệu chính thức](https://ai.google.dev/gemini-api/docs/image-generation). Thiếu quyền ở cả hai đường thì lưu công việc đã chuẩn bị và báo thiếu bước tạo ảnh. Không tiếp tục sang dựng khi ảnh chưa đủ.

## Soi ảnh trước khi chuyển động

Mở trên trắng, đen và đỏ. Kiểm lỗ trong tay cầm, chân tóc, viền trắng, vật bị nhân đôi, ngón tay, logo, khuy áo, chân đế, vùng trong suốt. Kiểm cùng đối tượng khi chuyển từ toàn sang cận. Nếu viền bẩn, tạo lại đúng lớp hoặc sửa matte. Không làm mềm cả chủ thể. Chỉ lấy chi tiết ở vùng thực sự được cung cấp. Không vẽ bù tính năng thiếu.

Ghép nền → đồ họa đỏ → chữ xa → ảnh chính → chữ nét → vật che trước. Xác định tâm quay và điểm chạm trước khi thêm bóng. Ảnh nhiều lớp tạo thị sai 2,5D. Với cú vòng thấy cạnh mới, dựng GLB hoặc Three.js từ các góc, đối chiếu silhouette, đo tỷ lệ và kiểm góc khuất. Dùng cùng một trục cho các lưới chuyển hình. Không xem alpha của PNG là dữ liệu độ sâu.
