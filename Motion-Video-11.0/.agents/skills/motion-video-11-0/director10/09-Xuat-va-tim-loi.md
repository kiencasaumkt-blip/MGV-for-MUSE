Đọc trước [quy tắc ưu tiên 11.0](../director10/12-11.md).

# Lệnh chạy và tìm đúng tầng lỗi

Lấy S là đường dẫn tuyệt đối của thư mục chứa SKILL.md ngay trong workspace. Dùng thư mục dự án riêng, chạy từng dòng và kiểm mã thoát. Không dùng terminal ở thư mục gốc skill làm nơi lưu sản phẩm. Ví dụ PowerShell sau dùng đường dẫn hiện hành mà agent đã xác định.

    python "$S/scripts/voice.py" --setup
    python "$S/scripts/voice.py"
    # Nghe và hoàn thành review/listen10.json theo bài 04
    python "$S/scripts/web99.py" prepare
    # Đã chuẩn bị sources99.json và story99.json theo bài 05–07
    python "$S/scripts/direct99.py" bind
    python "$S/scripts/press99.py" film99.json --preview
    # Xem ảnh và hoàn thành review/look10.json theo bài 08
    python "$S/scripts/press99.py" film99.json
    python "$S/scripts/direct99.py" film99.mp4
    python "$S/scripts/stage10.py" compare film99.mp4

Sau khi tạo ảnh đầu vào phải có sources99.json trước prepare. Nếu làm lại, lưu phiên bản MP4 và các tệp review liên quan trong thư mục lượt cũ riêng trước khi chạy. Không ghi đè đầu ra đang dùng. Đọc thêm references/99-run.md để biết lệnh tải, reserve và tuyến không gian.

## Tối ưu mà không bỏ kiểm tra
- Dùng lại đúng hash WAV, ảnh và cache nhận dạng, chỉ tạo lại câu hỏng. Một batch suy luận, kết thúc worker trước preview. Đóng Chrome và encoder riêng của job sau chạy. Không tắt tiến trình của người dùng. Khi thiếu bộ nhớ, chia chương ở chỗ kín rồi kiểm mốc nối, dùng cùng master thoại và sổ quota.
- GPU tăng tốc mã hóa khi NVENC hoạt động. CPU vẫn dùng cho VoiceStudio Drama 3 theo worker này, nhận dạng, chuẩn bị ảnh và truyền frame. Nếu không có NVENC, dùng libx264. Tránh nạp ảnh 4K khi vật chỉ hiện 400 px nhưng đừng giảm ảnh trước khi tính cận tối đa. Không mở nhiều phiên render để đua tốc độ.
- compare giải mã theo số frame của từng JPEG, có thể lâu trên phim dài. Xem review/frame-diff10.json, chọn sai số cao và khu vực nét nhỏ quanh dấu tiếng Việt. Tách thư mục review từng lượt để không lẫn hình cũ. Nếu tệp cũ trùng tiền tố phải lưu riêng trước khi so.

## Phân loại lỗi
1. Sai ngay cả khi tắt âm → kiểm nguồn, điểm neo, tương phản, camera, chồng lớp. Nếu ảnh gốc đủ nét nhưng JPEG mờ, so tỷ lệ sau phóng và blur. Nếu chỉ MP4 có lỗi, xem profile, màu, nén và khung trùng.
2. Lời sai khi solo → bài 03. Đúng lời nhưng từ nhấn trễ ở WAV → bài 04. Hình trễ đều → kiểm FPS, lead và cue. Chỉ một điểm đến sai → kiểm arrival, gate và onset. Đồng bộ tăng sai dần → đo lại thời lượng WAV thực, không làm tròn từng đoạn riêng.
3. Giật ở cửa nối → xem f−3…f+3. Nếu hai ảnh cách xa nhau tại tâm nhìn, đặt lại điểm chung. So hình ở tốc độ thường và nửa tốc độ. Không chèn trắng che lỗi. Điểm audit là cảnh báo cần xem, không tự chứng nhận đạt vì mảng rỗng.
4. Duyệt cuối bằng MP4 giải mã. Nghe toàn bài bằng loa và mono khi có thể. Kiểm không rớt câu cuối, không sai giá, chữ không leo vào vùng tìm kiếm, phụ đề không xuống hai dòng. Kiểm codec, kích thước, 30/1, số frame, AAC, mốc cuối, độ to và đỉnh. Mục tiêu mixer gần −10,3 LUFS, true peak không vượt −1 dBTP sau AAC. Nếu giọng bị bóp hoặc chói, sửa trước master.
5. Báo đường dẫn, thời lượng, model và người thực hiện thật, ảnh web/khách/AI, font thay thế, phép thử đã làm và phần chưa xác minh. Không gọi lệnh của Codex là phiên Neon tự dựng.