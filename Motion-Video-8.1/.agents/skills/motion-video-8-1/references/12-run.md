# Vận hành và kiểm tra Motion Video 8.1

> Đọc [36 · Giọng đanh, bóng động và hiệu ứng](36-giong-bong-chuyen-dong.md) trước. Ưu tiên 36 khi có khác biệt.

> Bản 8.1 ưu tiên [35 · Chuyển động, phối chữ, bóng và vùng nét](35-motion-va-khau-do.md). Kiểm cả review/travel81.json trước khi xuất.

## Chạy lần đầu

S là thư mục chứa SKILL.md đang dùng. Đọc 01-install.md, ưu tiên bộ trong dự án này khi có nhiều phiên bản. Dùng Node >=22.12, Python 3.10–3.12, npm, FFmpeg và FFprobe. Đường dẫn có khoảng trắng phải đặt trong ngoặc kép. Có thể chạy từng lệnh bằng Python tương ứng trên hệ khác. Dưới đây là PowerShell trong thư mục Motion-Video-8.1.

    $S=(Resolve-Path ".agents/skills/motion-video-8-1").Path
    & powershell.exe -NoProfile -File "$S/scripts/setup.ps1" -Tools -Models
    $py=(Get-Content "$HOME/.cache/makemotionvideo/v1/python.txt" -Raw).Trim()
    & $py "$S/scripts/new.py" "phim-001"
    Set-Location "phim-001"

Thay tên phim mỗi lần. Nếu đã có Python và model hoạt động, có thể dùng thẳng môi trường đó và chạy riêng lệnh sau một lần.

    & $py "$S/scripts/seek_render.py" --setup

seek_render.py cài seek2mp4@0.2.9 bằng npm tại ~/.cache/makemotionvideo/seek-0.2.9. Có thể chỉ định cache khác qua MAKEMOTION_SEEK_HOME. Gọi CLI bằng Node trực tiếp. Lần đầu cần mạng, Electron khoảng 160 MB, model OmniVoice và Whisper tải riêng. Kiểm setup-report.json, không tự sửa driver, thiết lập GPU, hệ thống hoặc mua hạn mức. Nếu setup thất bại, xem log, kiểm Node, mạng, dung lượng, GPU trong phiên desktop, các thư viện Chromium trên Linux. CPU khi được backend hỗ trợ chạy chậm hơn. Trình xuất tự setup lại khi gặp mã 3. Nếu chưa sẵn sàng, sửa lỗi thật và giữ dự án, không thay phim bằng slide hoặc báo thành công giả.

## Mỗi phim

Đọc 32–34 trước khi chọn hình và ánh sáng. Dùng new.py bản 8 để chép cả relight8.mjs và studio8.mjs. Đọc 21 và 29 trước khi làm chữ. Đọc 30 và 31 trước khi dựng. Chuyển động hình phải liên tục toàn phim. Để xuất đúng ThanMD khi không có bản phông độc lập, sau bước mix dùng lệnh bên dưới thay cho bản có phụ đề in sẵn. File nền đi với một trong hai SRT do text_sync.py tạo trong review. Hoàn thiện trong CapCut như mục 3 tài liệu 21.

    & $py "$S/scripts/render.py" all --capcut


1. Đọc 21, 20, 18 và 19. Tạo cả hai file với profile power. Sau voice.py đọc review/delivery6.json, xử lý mốc nhấn và chốt cues.json trước khi chia shot. Viết hooks.json từ hooks.example.json, chạy hooks.py. Chọn lời rồi tạo voice.json. Các lệnh sau chạy trong thư mục phim mới.

    & $py "$S/scripts/hooks.py"
    & $py "$S/scripts/voice.py"

### Hoàn tất hình trước khi dựng

Làm theo [26](26-dao-dien-hinh-anh.md) và [27](27-nano-banana-bat-buoc.md) theo từng bước. Không chạy dồn các lệnh khi chưa làm phần việc ở giữa.

    & $py "$S/scripts/plan71.py" init

Điền plan71.json theo lời và hình dung hành động. Chạy kiểm tra. Khi thiếu ảnh, thực hiện tìm kiếm bằng scout71.py, tra nguồn gốc và thay truy vấn nếu cần.

    & $py "$S/scripts/plan71.py" map
    & $py "$S/scripts/scout71.py"

Chọn ảnh, ghi nguồn và quyền vào references của từng hình. Nếu đã có đủ hình từ người dùng thì bỏ qua tìm kiếm. Chạy fetch cả khi tất cả là tệp cục bộ.

    & $py "$S/scripts/plan71.py" fetch

Đọc bảng ảnh và kế hoạch. Dùng đúng một đường tạo ảnh theo 27 cho từng job. Không sửa tay images7.json. Chỉ khi tạo đủ và có bản ghi từng ảnh mới chạy kiểm tra.

    & $py "$S/scripts/plan71.py" inspect

Neon tự mở và kiểm từng kết quả, ghi nhận xét thật vào review/inspect71.json, làm lại những hình lỗi rồi mới chạy lệnh này.

    & $py "$S/scripts/plan71.py" ready

### Dựng sau khi đã có đủ hình

2. Phải bổ sung thuộc tính photo và minh chứng so sánh theo 13-compositing.md. Dựa vào cues.json để làm shots.json và timeline.json. Xem cả shots.example.json và 04-production.md. shots.json là mảng, khoảng [in,out) liên tiếp từ 0 tới N. Mỗi mục ghi meaning, camera, focus, action, exit, kind. Ghi rõ camera thay đổi gì ở đầu và cuối. kind là mesh, photo, footage, proof hoặc type. Trừ type, mỗi mục cần asset (đường dẫn file tương đối trong dự án), source (URL gốc hoặc thông tin tư liệu người dùng), rights (quyền thật). Mesh code tùy chỉnh dùng asset là ảnh hoặc texture nguồn và geometry trỏ tới module tạo mesh thật. Không khai báo ảnh phẳng là mesh. Ảnh chính cần cạnh dài tối thiểu 800 px, nên lớn hơn phần hiển thị. Đừng thêm file hình không dùng để lách kiểm tra.
3. Giữ index.html do new.py tạo, viết paper7.json theo 22–24. new.py chép sẵn camera5.mjs, cinema.mjs, photo4.mjs, words4.mjs, type-depth.css, font, Three.js và GSAP. Không có cảnh tự điền. Dùng importmap của examples/studio-test.html. Tải trước tài sản, kiểm lỗi WebGL, texture và font. Phải đóng thẻ body. Cung cấp window.__seekToFrame(frame,textFrame) cho phép gọi ngẫu nhiên, nhận frame thập phân, textFrame nguyên. Trả Promise khi cần đợi video/texture. Đặt window.__v2Ready=true sau khi scene đã load và render frame đầu. Không chờ requestAnimationFrame lồng bên trong seek. Không dùng setInterval hoặc tích lũy biến theo số lần gọi. Camera, shader, nhân vật, âm chữ và hạt dùng cùng timeline. Không ghi đè window.seek hoặc window.ready của cầu nối tự động, không tự đặt hàm nhận giây nhưng lại đọc giây thành frame.
4. Tạo camera.json theo 15-camera-direction.md. Dùng camera5.mjs trong hàm seek. Thay sound.json theo 16-sound-design.md và 14-text-sound.md. Chỉ dùng cue nằm trong timeline. Trước bản giao, chạy từng lệnh, xử lý lỗi trước khi chuyển lệnh tiếp.

    & $py "$S/scripts/plan71.py" verify
    & $py "$S/scripts/detail8.py"
    & $py "$S/scripts/artcheck.py"
    & $py "$S/scripts/text_sync.py"
    & $py "$S/scripts/mix.py"
    & $py "$S/scripts/render.py" style

Xem các ảnh trong review. Chỉ chạy render.py all --draft khi cần kiểm cả chuyển động, không dựng hai lượt theo mặc định. Đánh giá riêng nội dung, nguồn, phân lớp, nét, bóng, cắt cảnh và vùng đọc. Đọc review/seek.json để lấy đúng đường dẫn master. Bản --draft không có tiếng, phục vụ kiểm tra hình. Bản giao dùng lệnh sau.

    & $py "$S/scripts/render.py" all
    $film="exports/"+(Get-Item .).Name+".mp4"
    & $py "$S/scripts/mgv_qc.py" $film --job (Get-Item .).Name --min-seconds 0.5 --max-seconds 600

Đặt min/max theo thời lượng giao thực tế nếu có. Với brief 40 giây thường chọn 30–48 giây. Bộ kiểm tra V7 cần voice, effects và báo cáo đồng bộ của mix.py. Nó kiểm tra tín hiệu trong MP4 mà không yêu cầu bed.wav. Kiểm tra uncertain_hits và các frame cảnh báo ở review/motion.json. Chạy lại mix sau thay đổi mã dựng. Bài mẫu V2 cũ chỉ cho phép --draft.

## Trình xuất đã thay đổi gì

- render.py all xác minh đường máy, bản phối, shots.json và tỷ lệ minh họa 70%. Mốc 30% mesh chỉ là gợi ý để rà chiều sâu. Không có hạn ngạch số cú máy, ảnh hay bố cục. Kiểm kỹ cắt cảnh và nền trên MP4 sau khi render.
- Bản chính chạy trên thời gian liên tục theo [31](31-muot-30fps.md). Mặc định 3 mẫu, shutter 0,48, phụ đề giữ cùng trạng thái trong một frame. Mở review/motion71.json trước khi giao và review/cadence71.json sau khi xuất. Sửa cảnh có dừng một frame hoặc nhảy tọa độ, kiểm lại bằng render.py range, chạy lại text_sync.py, mix.py và xuất bản mới. Khi đổi cảnh giữ 30 fps, không áp nội suy lên chữ.
- seek2mp4 tạo master hình với encoder tự chọn, preset quality, QP 10 hoặc CRF 13. FFmpeg thực hiện lần mã hóa giao cuối về chuẩn 1221 và ghép mix.wav một lần. Có hai lần nén hình, master đặt chất lượng cao để giảm hao hụt. Không tuyên bố toàn quy trình chỉ mất thời gian render master. Tránh xuất đi xuất lại từ file giao. FFprobe xác minh số frame, PTS, codec, thông số màu và độ dài. Lấy đúng số đo từ exports/ffprobe.json.
- Mở review/contact.jpg (mỗi shot ba cột theo thứ tự đầu, giữa, cuối) và review/motion.json. Nếu gần như không đổi, xem cảnh thực và sửa chuyển động khi không có chủ ý. Bộ kiểm tra không phát hiện được mọi cảnh 2D giả 3D, chữ sai, bản quyền hay góc xấu. Tự so ba cảnh đầu với assets/reference-1-sheet.jpg ở cùng cỡ hiển thị. Kiểm chuyển động bằng cả phim, từng cut và tiếng. Kiểm giá, CTA, đồng bộ khẩu âm chính và độ rõ từng âm, vị trí và khoảng nghỉ. Không giao nếu ảnh lỗi, thiếu nguồn minh họa, chữ bị che, có khung đen bất thường hoặc chưa xác định đúng bản. Khi sửa giữ file cũ có hậu tố phiên bản, tạo bản mới.
- Dùng render.py style và range cho ảnh soi nhanh bằng Playwright, không dùng chúng để encode bản giao. Không dùng chỉ số FPS của preview làm FPS của thành phẩm. Với code từ nguồn ngoài, không đưa nguyên trang HTML trên mạng vào renderer. Chỉ render dự án nội bộ đã kiểm tra.

## Bài tự thử rig 3D

Trong thư mục tạo bằng new.py, tải GLB tự chứa đã kiểm tra dưới tên assets/hero.glb. Ví dụ thử kỹ thuật dùng [AntiqueCamera](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/AntiqueCamera) của UX3D / Maximillan Kamps. Dữ liệu mô hình CC0, logo có lưu ý riêng. Không tự đưa ví dụ vào đơn hàng. Chép examples/studio-test.html thành index.html, dùng shots.example.json làm shots.json cho đúng mô hình và cấu hình timeline sau.

    {"frames":60,"cuts":[],"style":[0,12,35,59],"blur":[[1,58]],"subframes":3,"workers":1}

Chạy render.py all --draft rồi xem review/draft-seek.mp4. Phải thấy máy ảnh đổi phối cảnh từ góc chéo đến chính diện. Kiểm chuyển nét và bóng chân. Bài này chỉ để thử rig. Không mặc định mọi phim dùng mô hình máy ảnh.

## Nguồn kỹ thuật trong gói

- [seek2mp4](https://github.com/TongDucThanhNam/seek2mp4) 0.2.9, commit a6ed0cef503264d4dbd4df22b472349003becebb. Nhúng hướng dẫn cùng LICENSE và NOTICE Apache 2.0, cài runtime riêng qua npm.
- [CloudAI-X Three.js Skills](https://github.com/CloudAI-X/threejs-skills), commit 208aaaf983468db1eb9d110ad3cb53afbd0039eb, MIT. Bổ sung lighting, materials, loaders, textures, asset pipeline và postprocessing. Quy trình áp dụng theo modules Three r188 của dự án.
- Kho 244 tệp, video mẫu 1 và bốn file MP3 do chủ bộ skill cung cấp để tham chiếu và thử nghiệm. Không nhúng video TikTok bên ngoài, không dùng âm thanh hay giọng của kênh tham khảo. Dữ liệu mẫu V2 được nén gọn. Dự án cuối giữ chuẩn xuất riêng.

## Bài thử máy bản 5

Chép examples/camera5-demo.html thành index.html, examples/camera5-timeline.json thành timeline.json và examples/camera.json thành camera.json. Chuẩn bị mô hình đã xác minh tại assets/hero.glb và ảnh cận phù hợp có quyền dùng tại assets/eye.png. Bài này dùng 158 frame, arc → lock → dolly, không cần mạng khi đã có asset và môi trường. Chạy text_sync.py để kiểm pose và render.py all --draft để xem hình. Muốn thử bản xuất đủ tiếng phải tạo lời, sound.json và hồ sơ shots.json theo đúng nguồn thực với ba khoảng [0,50), [50,106), [106,158). Không ghép hồ sơ 60 frame của bài thử cũ vào đây.
