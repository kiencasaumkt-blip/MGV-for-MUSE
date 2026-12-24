# Thiết lập một lần và tự phục hồi

Bản 8.1 dùng Node >=22.12 và seek2mp4 0.2.9. Nếu cache cũ thiếu trình xuất, chạy scripts/seek_render.py --setup. Xem 12-run.md. Ưu tiên skill trong dự án này. CAI-DAT.ps1 giữ nguyên bản global có sẵn. Không mở nhầm skill cũ từ thư mục khác. Kiểm tra khả năng truy cập Nano Banana 3 theo 27 trước khi tạo ảnh. Tách lớp của ảnh minh họa thực hiện bằng đúng model đó. make_matte.py chỉ hỗ trợ xử lý matte khi cần, không thay thế bước tạo ảnh.

Gói dành trước hết cho Windows 10/11. Antigravity nhận skill dự án trong .agents/skills/motion-video-8-1, hoặc toàn máy người dùng trong ~/.gemini/config/skills/motion-video-8-1. Xem https://antigravity.google/docs/skills/. Thư mục S là thư mục chứa SKILL.md đang đọc. Lấy đường dẫn tuyệt đối thực tế. Ngay khi nhận kịch bản, tự thực hiện các bước sau bằng công cụ của bạn. Không giao người dùng việc dán thêm prompt. Nếu đã có môi trường dùng được, vào thẳng bước tạo project. Nếu chưa có, đặt $S bằng đường dẫn tuyệt đối chứa SKILL.md đang dùng rồi chạy lệnh dưới đây trong PowerShell.

    & powershell.exe -NoProfile -File "$S/scripts/setup.ps1" -Tools -Models

Lệnh trên chuẩn bị công cụ cho workspace. CAI-DAT.ps1 ở thư mục gốc là tùy chọn cài skill vào tài khoản. Nếu PowerShell bị hạn chế, dùng Python chạy scripts/setup.py --models khi đủ điều kiện. Không tự thay đổi chính sách của máy.

- -Tools dò Python 3.10–3.12, Node >=22.12, npm, FFmpeg và FFprobe. Nếu thiếu trên Windows, thử winget với Python 3.12, Node LTS và Gyan.FFmpeg. Nếu winget thiếu, dùng bản chính thức từ python.org, nodejs.org, ffmpeg.org, ưu tiên bản cục bộ trong workspace. Kiểm tra lại PATH trong shell mới. Mỗi bước độc lập, không cài lại vô ích.
- setup.py cài HyperFrames CLI vào ~/.cache/makemotionvideo/v1, tận dụng môi trường sẵn có khi đủ gói, nếu thiếu thì tạo venv riêng. OmniVoice 0.2.1, torch và torchaudio CPU, faster-whisper, soundfile, Playwright, NumPy, SciPy, Pillow. Chromium khi thiếu Chrome. -Models tải trọng số k2-fsa/OmniVoice và Whisper small vào cache để dùng lại. Lần đầu cần Internet và nhiều GB dung lượng. Không kèm trọng số trong ZIP. Khi đã có python.txt và công cụ chạy được, dùng thẳng cache. Trên máy offline tận dụng cache, không bắt buộc liên hệ mạng nếu chạy được.
- Cài đặt ứng dụng và tải model có thể bị hệ điều hành yêu cầu quyền. Không coi quyền chưa cấp là đã có. Nếu CLI không cài được nhưng Node, npm và Python hoạt động, dùng render.py cùng mẫu local; tiếp tục các phần độc lập. Không âm thầm đổi giọng. Trên macOS/Linux chuẩn bị trước Python 3.11/3.12, Node 22+ và FFmpeg, chạy python3 scripts/setup.py --models từ S, chỉnh đường dẫn shell tương ứng.
- Tạo project mới dưới workspace, tên ngắn, không ghi đè. Ví dụ trong PowerShell, giữ các biến xuyên suốt hoặc gán lại bằng đường dẫn tuyệt đối.

    $cache = Join-Path $HOME '.cache/makemotionvideo/v1'
    if (!(Test-Path "$cache/python.txt") -and (Test-Path "$HOME/.cache/neon-video/v1/python.txt") -and (Test-Path "$HOME/.cache/neon-video/v1/node_modules/.bin/hyperframes.cmd")) { $cache = Join-Path $HOME '.cache/neon-video/v1' }
    $py = (Get-Content "$cache/python.txt" -Raw -Encoding UTF8).Trim()
    $hf = Join-Path $cache 'node_modules/.bin/hyperframes.cmd'
    & $py "$S/scripts/new.py" "phim-01"
    Set-Location "phim-01"

new.py tạo project trắng có font, CSS, module chuyển động và thực hiện npm ci cho GSAP 3.15.1, Three 0.188.0. Nếu npm lỗi, sửa npm rồi chạy npm ci trong chính thư mục đó. Tên package nguồn chỉ là metadata, đổi tên root package và lock theo dự án nếu cần. Muốn nghiên cứu demo dùng tên khác và --demo. Không cài node_modules hay tạo output trong S.

Nguồn kỹ thuật cơ sở
- https://github.com/k2-fsa/OmniVoice
- https://github.com/heygen-com/hyperframes/tree/main/packages/cli
- https://threejs.org/docs/pages/BokehPass.html
- https://threejs.org/docs/pages/RoomEnvironment.html
- https://github.com/SYSTRAN/faster-whisper
- https://github.com/google/fonts/tree/main/ofl
- các skill có sẵn tại library, không cần chạy trình tìm skill mỗi lần. Mỗi lần nâng cấp chỉ thay thành phần cần thiết, giữ bản hoạt động.
