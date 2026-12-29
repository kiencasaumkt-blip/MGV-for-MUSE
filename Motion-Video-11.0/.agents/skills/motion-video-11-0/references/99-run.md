Dùng examples/test11/voiceFish.json cho cấu trúc voice.json. Các ví dụ trước Fish thiếu source11 và fish11 sẽ không hợp lệ.

Dùng duy nhất VoiceStudio Fish Drama 3 theo director10/11-GPU-101.md.

Đọc trước [quy tắc ưu tiên 11.0](../director10/12-11.md).

Đọc [quy trình Fish Drama 3](../director10/11-GPU-101.md) trước khi tạo lời. Ưu tiên quy tắc này về tốc độ, phát âm và thu lại.

# Từ kịch bản tới MP4 · 11.0

Đọc director10/00-BAT-DAU.md và bài tương ứng trước mỗi bước. Tên script 99 được giữ ổn định. Hướng dẫn mới ưu tiên hơn tài liệu cũ.

Mọi đường dẫn script tính từ S là thư mục chứa SKILL.md. Chạy lệnh ở dự án riêng, không trong S. Một thư mục cho một video, tiếp tục ở chính đó kể cả khi lỗi. Python 3.12, Chrome hoặc Chromium, FFmpeg/FFprobe trong PATH. Chạy python "$S/scripts/setup.py" nếu thiếu phụ thuộc. Chọn Python mà setup báo. Khởi tạo review, audio và assets/supplied rồi đặt ảnh khách vào assets/supplied. Chỉ dự án cần Three.js mới cần new.py và Node. Các lệnh dưới đây dùng tiền tố python "$S/scripts/<tên>.py" và tham số sau tên.

## Tuyến mặc định cho poster chuyển động như bản thử

1. Ghi review/director.md. Nêu một câu trung tâm, đối tượng, điều không được bóp méo, nhịp cảm xúc, ảnh bắt buộc và trục nhìn. Ghi từ khóa, trước/sau, hành động, điểm neo, bố cục 3 lớp, hướng đèn, bóng, độ nét cực đại, camera, nhịp nối và SFX cho mỗi ý. Không ép video dài 10 giây. Chọn 2 đoạn khó khác nhau để thử khi thay cơ chế. Với dự án bình thường duyệt ảnh preview tất cả cảnh.
2. Dùng examples/voice99.json làm cấu trúc voice.json. Viết lại tự nhiên, không bịa công dụng và không cố áp bán hàng cho phim kiến thức. Chạy voice.py --setup rồi voice.py. Đọc cues.json, review/voice9.json, retake94.json trong review và nghe audio/voice.wav. Ghi review/listen10.json từ template theo bài 04. Đồng bộ theo subtitle_words sau khi nghe. Nghi ngờ mốc nào hãy nhập word_ms khớp lời rồi chạy lại, không tự nhận đã đồng bộ bằng dự đoán.
3. Theo MGV5.md lập plan71, xuất phiếu cho Muse rồi dừng. Đợi kết quả trong Drive riêng.
4. Gọi drive94.py receive, inspect và ready theo MGV5.md. Sau đó chạy mgv5.py để kiểm chứng và chuyển ảnh sang assets99.json.
5. Tạo story99.json từ examples/story99.json. Mỗi beat có cue=[id câu,chỉ số từ tính từ 0,chữ chính xác kể cả dấu câu]. Chữ phụ đề sinh từ lời nói, tối đa 5 từ, căn giữa, trắng nghiêng có bóng, không nền. Cấu hình THANMD trỏ tệp TTF được phép dùng, nếu thiếu phải báo dùng Manrope. Chữ chính Poppins và Be Vietnam Pro cho glyph thiếu. Mã hóa hành động bằng trường được hỗ trợ theo bài 07, kiểm chu kỳ nối và khoảng trống. Chạy direct99.py bind để kết nối voice, frame, chữ, hit và tạo film99.json. Khi thay thời gian phải bind lại. Không ghi đè tệp MP4 cũ, chuyển nó vào review dưới tên có phiên bản.
6. Chạy press99.py film99.json --preview. Mở từng ảnh review/film99-*.jpg, xem cả ở cỡ nhỏ. Kiểm review/repeat99.json, sửa story hoặc ảnh, bind và preview lại. Sau khi duyệt thực tế, ghi review/look10.json theo bài 08. Chạy press99.py film99.json rồi direct99.py film99.mp4. Xem và nghe MP4, rà báo cáo review/film99-audit.json. Đầu ra film99.mp4. Kiểm CPU/RAM trước khi chạy, đóng tiến trình tạo voice của job sau khi xong, một phiên Chrome và một encoder mỗi lần. Có NVENC thì ưu tiên NVENC. Ảnh nguồn lớn giảm kích thước theo zoom, tránh nạp hàng chục ảnh 4K vào một trang. Khi phim rất dài, chia theo chương với điểm cắt kín, dùng một sổ quota, một voice master, dịch mốc theo số frame nguyên, ghép không lặp frame. Không giảm độ phân giải xuất. 

## Tham số scene

subject là id ảnh, size là rộng trước chiếu, anchor=[x,y], side=-1 hoặc 1. light paper/night. layout orbit, frame, beam, dial, eclipse. move push, pull, arc. join portal, match hoặc sweep đi cùng zoom. Mối nối bắt đầu 9 frame trước và hãm sau 9 frame. lead mặc định 3 frame. Đặt cue theo mở ý và dùng arrival cho lúc tín hiệu chạm đích. signal=[x0,y0,x1,y1]. gate là tâm chuyển cảnh. overlay cho tiêu đề phía trước, ty đặt tâm chữ. floor chỉ khi có mặt tựa. cast có dấu theo hướng bóng, soft và height điều chỉnh độ mềm và khoảng đổ theo pixel. tilt theo radian. globe thêm tối viền cho vật tròn, window cắt tròn, spin xoay nhẹ. hand chỉ dùng khi có kim, nhập số frame, pivot theo hộp và arm theo chiều rộng. secondary={id,x,y,w,z,tilt} cho lớp phụ, chọn z từ -0.8 đến 0.18. Khai báo sfx bằng số ID được đánh dấu auto trong index.json, level âm dB, swipeDb riêng cho di chuyển. foley là mảng [frame,id,dB,pan] theo mốc thật, không dùng số frame mẫu. Không tái dùng asset vô cớ. Lúc nhiều chữ chung nhịp chỉ một âm chính. Không dùng nhạc.
   
## Tuyến không gian nâng cao

Khi cần mô hình thật, chuyển góc lớn, nhiều lớp tương tác hoặc điều khiển theo từng từ vượt quá press99, dùng new.py THƯ_MỤC_MỚI, voice.py rồi plan71.py init. Điền plan71.json model web99 theo cue, ánh xạ assets với images có id và subject, products9.json đúng đoạn. Cũng tạo sources99.json theo bước 3. Chạy plan71.py prepare, inspect, xem review/renders71.html và ghi nhận xét thật cùng edge_check và approved vào review/inspect71.json. Chạy plan71.py ready. Dùng paper7.json, world95, rooms96, portals98, hits9 theo 42 và 45. static UI giữ proof. Chạy direct9.py sync, finish96.py --check, finish96.py. Không chạy direct95.py, không yêu cầu biên nhận Nano cho ảnh web. Không dùng ví dụ cũ làm preset cố định. Nếu cần mã cảnh đặc thù thì ghi rõ phần ai viết, không tuyên bố renderer tự đạo diễn.
