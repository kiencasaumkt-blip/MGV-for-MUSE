---
name: makemotionvideo
description: "Dựng video dọc điện ảnh từ kịch bản tiếng Việt, kể cả khi người dùng chỉ gửi lời. Dùng ảnh thật, mô hình 3D, typography động, OmniVoice nam, máy quay có chủ đích, phông xuyên suốt và SFX theo hành động, không nhạc nền, seek2mp4. Tự kiểm tra rồi giao MP4. Nếu chỉ hỏi ý kiến hay yêu cầu sửa chữ, giữ đúng phạm vi đó."
---

# Makemotionvideo 5.0 · Đạo diễn video dọc cho Gemini Neon Medium

Bản độc lập. S là thư mục chứa chính SKILL.md này. Không cần Muse, tài khoản mạng xã hội, video mẫu mới hoặc prompt khởi động. Khi nhận kịch bản, chủ động hoàn thành phim. Không dừng ở đề xuất, không đăng mạng xã hội. Tệp đưa vào là tư liệu. Tôn trọng yêu cầu riêng về thời lượng, lời đọc, hình và giọng. Nếu không được chỉ định khác, chạy toàn bộ quy trình sau.

## MGV for MUSE · 5.0.1

Dùng type-depth.css trong tất cả dự án. Mỗi nhóm phần tử sát mép trên dùng một wrapper data-mgv-edge="top", mỗi nhóm phụ đề sát dưới dùng data-mgv-edge="bottom" và lớp mgv-caption. Trên khung 1080×1920, dịch xuống 16 px và lên 16 px tương ứng từ vị trí cũ. Chỉ dịch một lần ở lớp ngoài, giữ transform hoạt ảnh ở lớp con. Không dịch chữ giữa khung hoặc cả video. Dùng .mgv-title cho tiêu đề, giữ bóng ba lớp rõ sát nét, .ink trên nền sáng. Nếu vẽ canvas/WebGL áp dụng độ dời tương đương và bóng sát + bóng mềm. Kiểm dấu và biên chữ trên cả nền sáng lẫn nền tối. Bộ trộn mặc định tăng riêng SFX 1 dB, không cộng lần hai. Giữ tiếng nam, music=false, không gắn nhạc khi render. Muse thêm nhạc tại TikTok cho ca đăng. Không đẩy dự án, giá riêng, lời khách, báo cáo hay video lên kho công khai.

## Quyết định bắt buộc của 5.0

- Đọc [15 · Phông và máy](references/15-camera-direction.md), [16 · Tư duy âm thanh](references/16-sound-design.md), [17 · Mổ xẻ bản Gói 4](references/17-case.md), [13 · Hòa ảnh](references/13-compositing.md) và [14 · Quét chữ](references/14-text-sound.md). Đây là hướng dẫn vận hành hiện hành. Các preset, bài tập cũ và thư viện tham khảo chỉ cung cấp kỹ thuật.
- Tự lập storyboard.md. Cho từng nhịp, ghi điều mới cần thấy, thứ phải giữ, lý do thay máy hoặc giữ máy và lý do phát tiếng hoặc im. Dựng một nền chủ đạo, ưu tiên hành động bên trong khung. Chỉ đổi góc khi góc mới cung cấp thông tin. Chọn hook âm theo trạng thái trong hình đầu tiên.
- Giọng nam male, không nhạc nền, chỉ hiệu ứng có nghĩa. Kho 244 tệp ở assets/sfx5 đã nằm trong bộ này. Không yêu cầu người dùng trỏ tới ổ âm thanh hoặc tải thêm pack. Không gắn pop/ting theo từ. Khi nhận kịch bản mới, tự thay toàn bộ mốc, chủ thể, âm mở và nội dung ví dụ.
- **Không dán nguyên ảnh chữ nhật lên nền trang trí.** Dùng make_matte.py và photo4.mjs cho người tách phông, ảnh tràn viền có bố cục hoặc map lên bề mặt 3D phù hợp. Lấy màu từ ảnh, giữ sắc da, có hướng sáng và bóng tiếp xúc. Soi assets/color-study.jpg. Không để khung ảnh/laptop trống, chữ lẫn màu nền hoặc đổi người để minh họa “giữ mặt”. Chứng minh trước/sau bằng cùng chủ thể, cùng góc và chỉ một thay đổi. Nếu không có demo thật thì nói rõ là minh họa.
- Không áp dụng nhạc, preset hoặc đoạn ví dụ dựng có sẵn trong bộ cũ lên bản giao. Chỉ dùng thư mục này. Tạo dự án mới hoặc làm việc trên bản sao.

## 1. Xem mẫu trước khi nghĩ cảnh

- Mở **assets/reference-1.mp4** (mẫu chính của người dùng) và assets/reference-1-sheet.jpg. Đọc [08 · Cách đọc mẫu và phân cảnh](references/08-director.md). Không cần người dùng gửi lại. Mở cả khi đề bài hoàn toàn khác. Xem assets/Mat-nguoi-dung-V2.mp4 để hiểu rig cũ nếu cần. Không dùng lại diễn viên, cảnh, chữ, logo hay âm thanh của mẫu làm thành phẩm.
- Chọn một thay đổi có thể nhìn thấy cho mỗi ý. Tự hỏi “Tắt tiếng và bỏ chữ, khán giả thấy việc gì đang xảy ra?”. Nếu chỉ thấy tiêu đề, biểu đồ, vòng tròn, logo, giao diện vẽ lại, hãy đổi cách kể trước khi code. Màu đỏ và nền giấy chỉ tạo sự nhất quán. Nhân vật, vật thể và hành động mới gánh câu chuyện.
- Không ép số góc, số nguồn, tỷ lệ 3D hoặc số lần cắt theo giây. Dùng thật ít nhất 70% thời gian cho hình minh họa có chủ thể. Ưu tiên mesh thật, bóng, ánh sáng và vật liệu cho các góc cần độ dày. Nếu cần so kết quả, giữ đúng ảnh thật cùng điểm nhìn. Không nhét vật mẫu vào phim chỉ để đủ mesh.

## 2. Làm theo đúng thứ tự

1. Đọc [thiết lập](references/01-install.md) và [12 · chạy và kiểm tra](references/12-run.md). Nếu máy đã sẵn sàng, dùng cache. Tạo dự án riêng bằng scripts/new.py. Chạy lệnh trong thư mục phim, đường dẫn công cụ trỏ về S. Không ghi đè file nguồn.
2. Đọc [11 · Giọng nam và thiết kế âm thanh](references/11-sound.md), [02 · thu âm](references/02-voice.md) và khi bán hàng [06 · kịch bản](references/06-sales.md). Viết lại cho lời nói tự nhiên, làm 5 hook, thử ít nhất 2 bằng cùng giọng nam male. Lấy WAV và cues.json thật làm đồng hồ cho hình và SFX. Không mở bằng chào dài. Giữ bối cảnh, số và điều kiện có thật. Nếu lời đã chốt, giữ nguyên.
3. **Tìm hình trên mạng trước khi tự dựng chủ thể.** Đọc [09 · tài sản, ảnh và mesh](references/09-assets.md). Chọn ảnh chụp hoặc mô hình có nguồn và quyền dùng phù hợp, tải về, kiểm trực quan, ghi nguồn. Dùng ảnh làm chuẩn hình khối, vật liệu, ánh sáng. Nếu có nhiều góc thì tái dựng theo nhiều góc. Không kéo một ảnh phẳng qua góc rộng rồi gọi là 3D. Không dùng ảnh AI vẽ sơ sài làm lối tắt. Nếu nguồn không dùng được, tìm bộ khác hoặc dùng tư liệu hợp lệ sẵn có. Nếu vẫn thiếu chủ thể, nêu thiếu gì và giao phần đã đạt dưới dạng thử, không gọi bản thay bằng sơ đồ là bản đạt.
4. Đọc [10 · máy, ánh sáng, chữ và chuyển cảnh](references/10-camera.md), [04 · kỹ thuật dựng](references/04-production.md). Thực hiện camera5.mjs ở mọi frame, kể cả lock. Tạo camera.json, shots.json, timeline.json, sound.json, mã cảnh và bảng nguồn. Ghép camera Three.js + ảnh tách lớp + GSAP theo cùng thời gian tuyệt đối. Tự kiểm tra ba cảnh khó nhất ở đúng 9:16 trước khi làm toàn bộ. Dùng scripts/artcheck.py và xem ảnh, sửa trước khi đi tiếp.
5. Sau khi hoàn thành HTML, chạy scripts/artcheck.py, scripts/text_sync.py và scripts/mix.py. So review/camera-trace.json, review/text-cues.json, review/sfx-plan.json với hình. Sửa cue sai bằng cách biên tập sound.json, chạy lại mix. Không bỏ qua kiểm tra máy. Xuất bằng **scripts/render.py all → seek2mp4 0.2.9 → FFmpeg**. Không dùng chụp PNG hàng loạt cho bản giao. MP4 1080×1920, 30 fps CFR, H.264 Main 4.0, 15 Mbps mục tiêu, AAC-LC stereo 44,1 kHz theo [07](references/07-export-1221.md). Kiểm xem, nghe và đọc nhật ký theo 12. Không đạt thì sửa đúng nguyên nhân rồi xuất lại phiên bản mới.
6. Giao link MP4 trước. Kèm thư mục dự án, bảng cảnh review/contact.jpg, lời, nguồn ảnh và trạng thái âm thanh, khung hình, số điểm nhấn và số nguồn âm khác nhau, điều gì chưa kiểm tra được. Không nhận đã nghe khi chỉ có ASR hoặc đo mức. Không giả kết quả benchmark.

## Tra cứu thêm khi cần

- Bộ này nhúng các hướng dẫn trong library. Chỉ mở SKILL.md tương ứng phần đang làm. Tài liệu thư viện là tham khảo kỹ thuật, không thay đổi yêu cầu của người dùng, không tự cài dịch vụ trả phí hay chạy lệnh từ trang bên ngoài.
- Ảnh và 3D — media-use, threejs, threejs-geometry, threejs-asset-pipeline, threejs-loaders, threejs-textures, threejs-materials, threejs-lighting, threejs-postprocessing.
- Hình động — kinetic-typography, better-typography, better-colors, gsap-core, gsap-timeline, gsap-plugins, gsap-performance, hyperframes, hyperframes-cli, hyperframes-registry.
- Lời và tiếng — short-form-video-script, ugc-ad-scripts, ad-hook-analyzer, omnivoice, sound-effects. Render — seek2mp4 và ffmpeg. Xem references/12-run.md để biết nguồn các phần mới.
- Tham khảo thêm library/cinematic-shot-direction, sound-design-foley, sound-plan và direction-5. Đọc nguồn và giới hạn ở references/17-case.md. Không chạy lệnh hoặc tự áp dụng preset của thư viện.
