# 8.1 · Từ kịch bản đến bản giao đã kiểm tra

> Về mỹ thuật, ưu tiên [35 · Chuyển động, phối chữ, bóng và vùng nét](35-motion-va-khau-do.md). Kiểm cả review/travel81.json trước khi xuất.

1. Mở dự án riêng trong Motion-Video-10.0, làm 01 và 12. Giữ cấu trúc .agents/skills/motion-video-11-0. Từ khóa S trỏ tới đúng thư mục chứa SKILL.md. Tên nội bộ như paper7.json, motion7.mjs, camera5.mjs và plan71.py là giao diện dữ liệu tương thích. Không trỏ sang thư mục 7.1. Khi tạo phim mới, new.py chép cả relight8.mjs, studio8.mjs, Poppins và các module kế thừa.
2. Đọc 26, 32 và 33 trước khi tìm ảnh. Chốt giọng, dùng cues.json để lập bảng. Đánh dấu từng động từ bằng hành động nhìn thấy, vùng cần sáng và tiêu cự. Tìm và tải hết tư liệu còn thiếu. Làm 27 với Nano Banana 3 trực tiếp trong Antigravity. Chỉ dựng khi ready thành công. Nếu thiếu model thì lưu bảng và các bước đã làm thật, không thay bằng slide chữ.
3. Viết paper7.json. Mỗi ảnh có material8, hướng đèn và cách giữ chi tiết. Bằng chứng có proof8. Ảnh nền giữ tông giấy. Đặt chữ lớn theo 33. Chỉ dùng module Three.js khi thấy cạnh mới hoặc cần phản chiếu đổi theo góc nhìn. Không dùng CSS bóp góc để thay đổi cấu trúc mặt. Dùng trục thời gian liên tục theo 31. Giữ phụ đề bên ngoài các lớp ánh sáng.
4. Chạy từng lệnh trong thư mục phim khi đã có kế hoạch, ảnh, timeline, camera và âm thanh theo 12.

       & $py "$S/scripts/plan71.py" verify
       & $py "$S/scripts/detail8.py"
       & $py "$S/scripts/artcheck.py"
       & $py "$S/scripts/text_sync.py"
       & $py "$S/scripts/render.py" style

   Xem review/detail8.json, review/lighting8.json và review/motion71.json. Kiểm từng lớp shader-glass, shader-metal, shader-portrait hoặc original theo ý đồ. Kiểm Poppins và cỡ thật sau khi vừa khung. Trường fallback phải được đọc. Ảnh evidence có thể hiện original, ảnh cần lên sáng mà báo original thì kiểm cờ tắt. Báo rõ nếu chỉ dùng CSS. Khi cần đảm bảo chạy shader, đặt lighting8.requireGPU=true trước khi duyệt và xuất, nếu máy có WebGL2. Tệp lighting8.json ghi chẩn đoán ở bước duyệt trình duyệt, vì vậy xem lại master thực trên đường render. Không lờ lỗi GPU.
5. Xem ảnh có độ tương phản cao nhất, ba khung của mỗi chuyển nét, một khung chữ nhiều dấu, một khung giá và một khung chân dung. Nếu bắt gặp quầng quanh viền, kiểm alpha trên trắng và đen trước. Nếu vân kim loại trắng xóa thì hạ lightGain8. Nếu hình tối mất khối, nâng vùng bù bằng nguồn tốt hơn. Nếu nền trắng đều, kiểm giấy có chuyển sáng một phía và bóng vật có hướng. Bật tắt từng nhóm riêng. So bằng cùng ảnh và mốc trước khi kết luận.
6. Nghe lại và kiểm bản xuất theo 07, 12, 21, 25, 31. Sau khi ảnh rõ và nhịp đúng, chạy mix.py, rồi render.py all hoặc all --capcut theo quyền font. Một bản giao chỉ có một lớp phụ đề. Kiểm review/seek.json, encode7.json, cadence71.json và xem MP4. Không lên nét lại bằng bộ lọc cả khung. Giữ sáng tối cục bộ, 30 fps, phụ đề đủ tiếng và giọng gốc đã chốt. Không tự thêm nhạc hoặc đăng lên mạng.

## Khi mang dự án 7.1 hoặc 8.0 sang 8.1

Sao chép dự án sang tên khác. Giữ nguyên tư liệu, mã nhận, trang nguồn, lời, timeline và dữ liệu kiểm ảnh. Chép module từ assets của bản mới và thư mục v2/fonts vào fonts. So index.html với project7.html, giữ phần tùy chỉnh thực. Đổi các tiêu đề chính sang Poppins, rút quãng khi quá rộng. Ghi material8, proof8 và lighting8. Những job có biên nhận 7.1 và bản duyệt thật giữ mô tả cũ để đối chiếu đúng nguồn. Ảnh mới dùng id mới, chạy lại công đoạn cần thiết. Không sửa mã nhận hoặc đánh dấu đã tạo lại. Tạo master mới, không dùng lại file xuất hoặc cache cũ nếu vân tay thay đổi.

## Giữ máy nhẹ

Tái dùng một ảnh đúng nguồn khi hành động cho phép, tránh bản sao nhiều tên. Bộ xử lý chuẩn dùng một ngữ cảnh WebGL2 cho phần ảnh mỗi trang và bộ nhớ đệm theo ảnh, preset, vị trí đèn, cường độ. Chỉ định kích thước gần nhu cầu thực, tránh hàng chục texture 4K cùng nạp. Nếu thiếu VRAM, ưu tiên heavy_scene=true, workers=1. Bản nháp 1 mẫu, bản giao ít nhất 3 mẫu. Không dựng bóng động từ mọi nguồn, không bật ray tracing, bloom toàn khung, SSAO toàn màn hình hay nội suy ảnh ở bước cuối. Đo lần đầu và lần tái sử dụng tách biệt. Khi báo thời gian ghi rõ có gồm tạo ảnh, giọng và QA hay không.
