# Quy trình kỹ thuật, chạy từ thư mục phim mới

> Motion Video 9.3 ưu tiên 35 cho hình ảnh, chữ và chuyển động. Các ví dụ cũ chỉ để tra kỹ thuật. Giữ giấy sáng, mực đen, điểm đỏ, ảnh đơn sắc. Chữ chính di chuyển trong chiều sâu. Chỉ phụ đề đứng yên ở đáy y=1432.

Bản 6.0 ưu tiên 12-run.md. Phim mới cần shots.json và kiểm tra artcheck.py. Playwright dùng để soi frame, bản giao render bằng seek2mp4.

## Chuẩn bị và render
1. Tạo voice.json và chạy voice.py trước. Đọc cues.json. Tạo timeline.json gồm frames là tổng khung hình, cuts là frame đầu các điểm cắt cứng, blur là các cặp số nguyên đầu/cuối tính cả hai cho đoạn lia nhanh, style là các frame muốn soi. Ví dụ hợp lệ cho 6 giây (hãy thay theo WAV và storyboard).

    {"frames":180,"cuts":[50,112],"blur":[[37,49],[90,111]],"style":[0,22,49,50,88,111,112,145,179]}

Tổng N khung tương ứng N/30 giây. Các khoảng cảnh dùng [a,b), frame cuối N−1. Không cắt mất lời. Không sao chép timeline mẫu sang phim khác. Nếu cần hình kéo dài hơn lời, tăng N và để mix.py đệm phần cuối. Nếu yêu cầu thời lượng ngắn hơn voice, sửa và thu lại. Lưu cues nhấn thực tế trong bảng dựng.

2. Tạo index.html, styles.css và app.js theo storyboard. Xem assets/v2/index.html, app.js, styles.css và timing.js. Thay toàn bộ cảnh và thông số theo nội dung. Mẫu không phải bộ tự điền dữ liệu. Khi chưa có cảnh cần viết code, tạo hình và timeline thật. new.py chỉ tạo khung dự án và cài thư viện.
- Giữ root data-composition-id, data-width="1080", data-height="1920", data-duration phù hợp, clip theo giây, font và đường dẫn local. Nếu dùng Three.js cần importmap như demo trước module đầu. Cập nhật renderer theo thời gian tuyệt đối. Không timer, phát GIF theo đồng hồ, random không seed hoặc lấy hình qua mạng khi render. Tạo tween một lần, không tích lũy góc hay thêm tween sau mỗi lần seek.
- Một GSAP timeline paused, đăng ký window.__timelines[id]. Khi preview chuyển t thành frame min(N-1,t*30). Khi render gọi window.__seekToFrame(frameFloat,textFrame). Trong hàm này cập nhật toàn bộ trạng thái và ẩn cảnh không dùng. Đảm bảo cả khi gọi lùi. Dùng frameFloat cho camera, vật thể, hạt, chuyển nét và dùng textFrame cho typeAt. Chỉ đặt window.__v2Ready=true sau khi gọi loadV2Fonts(), giải mã xong toàn bộ ảnh, texture 3D và hình đầu đã vẽ. Đặt body margin 0, overflow hidden, không thanh cuộn hay khung preview. Mã tối thiểu cho cầu nối khi app.js là ES module và GSAP đã nạp, thay renderScene bằng mã thật.

    import {loadV2Fonts,typeAt} from "./motion-v2.mjs"
    const root=document.querySelector("[data-composition-id]")
    const D=Number(root.dataset.duration), N=Math.round(D*30)
    const state={t:0}
    const seek=(f,tf=f)=>renderScene(f,tf)
    const tl=gsap.timeline({paused:true})
    tl.to(state,{duration:D,t:D,ease:"none",onUpdate:()=>seek(Math.min(N-1,state.t*30))})
    window.__timelines={[root.dataset.compositionId]:tl}
    window.__seekToFrame=seek
    await loadV2Fonts()
    await Promise.all([...document.images].map(i=>i.decode()))
    await seek(0,0)
    window.__v2Ready=true

- Nếu dùng video thật, giải mã và seek đúng PTS trước khi chụp hoặc trích thành chuỗi ảnh. Không chỉ chạy play(). Nếu thuộc tính HyperFrames có kiểm tra riêng, chạy & $hf check --json từ project. Đọc kết quả và xử lý lỗi thực, không che lỗi bằng cờ bỏ qua. Mẫu V2 dùng GSAP + Three.js và đường render local riêng để lấy mẫu chuyển động.

3. Sau khi viết xong HTML, đặt sound.json theo examples/sound-punch.json. Chỉ dùng giọng và SFX. Xem 14-text-sound.md. Cần đọc review/text-cues.json sau khi mix. Đổi cảnh, thứ tự từ, font hay thời điểm xuất hiện thì mix lại. Chữ canvas hoặc 3D cần cue bổ sung. Chỉ dùng các file từ thư viện âm thanh hoặc tài sản đã được phép. Không lấy tiếng từ video mẫu. Mức đo mục tiêu −10,3 LUFS-I và true peak tối đa −1 dBTP sau AAC.

4. Các lệnh chính (PowerShell, $S và $py theo 01-install.md)

    & $py "$S/scripts/mix.py"
    & $py "$S/scripts/render.py" style
    & $py "$S/scripts/render.py" range 0 29 --draft
    & $py "$S/scripts/render.py" all

style xuất PNG vào review, range vào frames (thay 29 bằng N−1 nếu phim ngắn hơn). --draft chỉ xem thô và bỏ qua nhòe. all chạy seek2mp4 từ index.html qua window.seek(t), kiểm tra master rồi ghép mix.wav theo chuẩn 1221 rồi ghi exports/ffprobe.json và MP4. Khi xuất bản khác, đặt tên phiên bản cho MP4 cũ trước. Mẫu V2 chỉ tham khảo hình bằng --draft. Không dùng mix.wav của demo cho bản giao. Nếu máy có Chrome ở nơi khác, đặt NEON_CHROME thành đường dẫn executable. Nếu WebGL không chạy, kiểm tra Chromium/driver và render riêng cảnh 3D với Blender khi cần. Khi có lỗi ở một frame, cô lập bằng range rồi sửa. Với phim dài, kiểm tra dung lượng và chia theo chương, encode master từng chương rồi nối đúng frame nếu hạn chế ổ đĩa.

5. Soi toàn bộ style frame trước khi render. Với mỗi điểm nối, so f−1, f, f+1, và phát đoạn ±0,4 giây. Dùng trình xem ảnh, không chỉ xem số liệu. Chữ có đủ dấu? Có phần nào bị trùng chủ thể giữa nền và lớp tách? Ở cảnh cần chiều sâu, che chữ đi có thấy nền, giữa và sát máy thực sự dịch khác nhau? Góc đổi có lộ mặt bên không? Mắt có biết nhìn vào đâu? Xóa chữ vẫn hiểu trục câu chuyện? Tắt hình còn nghe rõ ý? Nếu chưa đạt thì sửa scene tương ứng rồi xuất lại.
6. Xem MP4 cuối ở tốc độ thật. Tạo contact sheet (chọn số ô phù hợp thời lượng), đo âm sau encode.

    ffmpeg -v error -i "exports/TEN-PHIM.mp4" -vf "fps=2,scale=180:320,tile=6x4" -fps_mode vfr "review/sheet-%02d.jpg"
    ffmpeg -hide_banner -i "exports/TEN-PHIM.mp4" -af "ebur128=peak=true" -f null -

Áp dụng [chuẩn xuất 1221](07-export-1221.md) cho mọi bản giao, kể cả khi đổi công cụ dựng. Kiểm tra ffprobe.json, thời lượng hình/tiếng, frame cuối, bitrate thực và tiếng cuối. Nếu âm vượt ngưỡng, hạ TP và mix lại. Nếu bitrate thấp ở cảnh tĩnh nhưng hình sạch, báo số thực. 30 fps cố định và đọc rõ quan trọng hơn làm đầy dung lượng. Không giao draft, chữ debug, tài nguyên mẫu sai đề hoặc video thiếu voice như bản hoàn chỉnh.
