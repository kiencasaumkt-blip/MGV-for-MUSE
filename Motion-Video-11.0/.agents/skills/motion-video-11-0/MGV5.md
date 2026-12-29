# MGV 5.0 cho Antigravity Remote

Ưu tiên WEB.md cho Antigravity Web, dùng Remote Agents do Google lưu trữ. Không yêu cầu máy cá nhân.


Áp dụng trước tài liệu Motion Video độc lập. Đọc director10/11-GPU-101.md và 12-11.md. Chỉ Muse sinh ảnh và xử lý đăng. Giữ ảnh nhận qua Drive, không đưa dữ liệu dự án vào repo. Dùng Python 3.12, gọi script từ thư mục dự án bằng đường dẫn tới scripts trong skill.

## Lệnh A
1. Chốt source11, viết lời nói có chủ đích và kiểm lại giá, điều kiện, phủ định. Nếu đã chốt nguyên văn, giữ nguyên. Làm voice.json theo examples/test11/voiceFish.json. Hướng dẫn ở bài 11. Chạy voice.py rồi nghe và làm review/listen10.json theo bài 04.
2. Chạy plan71.py init, lập products9.json, ánh xạ từng ảnh gốc. Hoàn thành plan71.json, map, fetch khi cần, prepare. Đọc references/40-muse.md cho giao nhận. Chạy drive94.py export JOB REV. Giao requests.json và thư mục tham chiếu qua Drive riêng rồi dừng tại WAITING_MUSE_IMAGES.

## Lệnh B
1. Cùng dự án, chạy drive94.py receive JOB REV --folder PATH. Xử lý lỗi trước khi tiếp tục. Chạy plan71.py inspect, duyệt thật và chạy plan71.py ready. Tên nano7 trong biên nhận là tên tệp tương thích, provider phải là muse-chat.
2. Dùng mgv5.py chuyển mọi ảnh đã duyệt thành sources99.json và assets99.json. Khai báo ảnh bổ sung nếu cần trong supplement99.json theo định dạng web99, gồm ảnh gốc assets/supplied có kind=supplied, at là frame muốn hiện. Gắn ảnh gốc vào subject và ảnh Muse vào subject hoặc secondary của đúng nhịp. Chọn id duy nhất. Không thay đổi ảnh sau khi duyệt.
3. Soạn story99.json theo director10/06–08, chuyển động liên tục nhưng không cắt dưới 36 frame. Phụ đề trắng nghiêng một dòng tối đa năm từ, bóng mềm không viền. Chạy direct99.py bind, press99.py film99.json --preview, đối chiếu khung rồi duyệt review/look10.json. Chạy press99.py film99.json và direct99.py film99.mp4. Kiểm review/spot99.json, master93.json và thông số thực. Không dùng audition cho sản xuất. Chỉ giao MP4 đúng revision sau khi nghe và xem.
## Antigravity Remote
Mở workspace bộ dựng trên đúng máy Remote. Máy điều khiển không truyền thư mục cài, GPU hoặc model sang máy khác. Dùng thư mục dự án riêng ngoài bộ cài trên SSD của máy thực thi. Chỉ tải qua Drive phần thay đổi, không đồng bộ GGUF hoặc thư mục audio, review và cache lên Drive. Không tự đổi máy giữa chừng. Chạy lệnh ở thư mục dự án, S là đường dẫn skill tuyệt đối.

- Khi cài, kiểm tra bằng python "$S/scripts/remote5.py" --hash. Chỉ đo hash 17 GB khi cài hoặc nghi lỗi. Nếu không có model, xem bài 11. Trên Windows dùng D:/MotionVideo11-runtime khi đã có, máy khác đặt MV11_FISH_HOME thành thư mục runtime, mặc định ~/.cache/MGV/Fish3. Máy Linux cần file thực thi audiocpp_server tương ứng. Trên máy sạch dùng cùng interpreter có phụ thuộc VoiceStudio backend và bộ dựng.
- Khi được yêu cầu kiểm tra giọng hoặc bắt đầu ca đầu tiên, chạy python "$S/scripts/remote5.py" --test-voice một lần nếu chưa có bằng chứng hoạt động trên chính máy này. Lệnh tạo WAV mới và căn lời, nghe rồi ghi nhận tên máy, engine, thời lượng. Không chạy lại mỗi ca. Nếu thiếu model hoặc không tạo được WAV thì báo BLOCKED_VOICE, giữ dữ liệu và không đổi engine.
- Dùng bản audio.cpp hỗ trợ CUDA khi máy có GPU phù hợp. Chọn CUDA nếu runtime báo tổng từ 8 GiB và còn trống từ 7 GiB. Khi khác dùng CPU, có thể ép MV11_DEVICE=cpu. Không thay đổi thiết lập hệ thống. Không mặc định mọi máy đều có CUDA. Trên máy 4 GB dùng CPU với Q2_K, không chạy song song Chrome render, ASR và Drama 3.
- Gửi một lệnh cho một lô lời. Máy chủ nạp một lần, lần sau chỉ làm lại dòng thay đổi lời, thẻ, seed hoặc take. Trong lúc chờ có thể soạn ý hình và tìm nguồn. Chỉ khóa mốc sau khi có cues. Khi lệnh voice.py xác nhận lại toàn bộ tệp khớp, dùng lại cả căn lời và biên bản nghe. Đổi lời, thẻ, mã hoặc sửa mốc thì xác minh lại. Không gọi lại lệnh khi mất kết nối, kiểm tra tiến trình, log và WAV trước. Chỉ đọc phần log mới, không hỏi trạng thái từng giây.
- Giữ nguyên thư mục khi duyệt và xuất. press99 dùng lại khung preview đã xác minh khi nội dung, ảnh, font, mã dựng và phiên bản trình duyệt khớp. Tự thử NVENC rồi chuyển x264 khi cần. Khi đổi lịch hoặc chuyển máy phải kiểm tra lại bản cài và tệp dự án.

## Tham khảo cho môi trường Windows riêng

Thực hiện trong thư mục skill motion-video-11-0 trên máy dựng đã kết nối. Máy đã có runtime thì giữ nguyên. Trên máy mới, cài Git, Python 3.12, FFmpeg, Chrome và phụ thuộc VoiceStudio backend trong cùng môi trường Python với bộ dựng. Sau khi xem điều kiện sử dụng Fish Audio, chạy lệnh cài riêng nếu cần. Lệnh tải backend đã khóa phiên bản, audio.cpp CPU Windows x64 nếu thiếu và Q2_K. Hỗ trợ dùng sẵn bản audio.cpp CUDA tương thích. Chọn thư mục ghi được trên SSD qua MV11_FISH_HOME. Không tải GGUF qua Drive.

    python scripts/setup_fish5.py --install
    python scripts/remote5.py

Khi cần xác minh đầu cuối, chạy python scripts/remote5.py --test-voice trên đúng máy dựng và nghe WAV mới. Không dùng kết quả trên máy khác thay cho phép thử này. Đọc MGV5.md trước khi chạy. Hãy giữ cùng thư mục dự án và revision khi nối lại phiên.
