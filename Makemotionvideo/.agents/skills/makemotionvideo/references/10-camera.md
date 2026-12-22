# Dàn cảnh 9:16 · camera, ánh sáng, nhịp và chữ

## Khung hình

Xác định điểm sắc nét nhất và khoảng trống cho lời trước khi thêm chữ. Chia khung 1080×1920 theo đường chéo, 1/3 hoặc trục cân xứng có chủ đích. Khởi điểm an toàn cho thông tin chính x=84–890, y=180–1510, kiểm lại giao diện đích. Ảnh và vật phụ có thể vượt mép. Một khung cần ba khối lớn đọc rõ ở kích thước điện thoại. Chủ thể chính thường chiếm 45–80% bề ngang, đôi lúc cận hơn 100% hoặc lùi nhỏ để kể quan hệ tỷ lệ. Không đặt mọi chủ thể giữa khung, mọi tiêu đề góc trên trái và mọi CTA giữa dưới.

Dựng từ hậu cảnh tới tiền cảnh. Tạo nền có phương hướng và falloff nhẹ, vật neo màu, khối chính với điểm tiếp xúc, vật tiền cảnh mờ đi qua một góc khung, rồi chữ. Phân bố độ tương phản cao ở vị trí cần nhìn. Ưu tiên bảng màu từ ảnh thật theo 13-compositing.md, thay đổi theo chương và giữ tông da. Không dập lại vòng tròn đỏ hay nền giấy trên mọi ảnh. Giữ màu thật của sản phẩm khi quan trọng. Không thêm chữ giả, QR giả, đường kỹ thuật vô nghĩa. Khi tắt chữ, cảnh vẫn phải là một ảnh bìa tốt.

## Chọn ống kính và chuyển động

Các cự ly dưới đây là ngôn ngữ hình ảnh gần đúng. PerspectiveCamera.fov là góc dọc. Với cảm biến cao H và tiêu cự f cùng đơn vị, góc dọc bằng 2 atan(H/2f) nhân 180/π. Không nhập 85 mm thành 85°. Chọn kích thước vật trong khung bằng khoảng cách trước khi thay tiêu cự. Giữ một tiêu cự trong cú máy trừ khi cần hiệu ứng phối cảnh có chủ đích.

| Ý đồ | Dàn máy | Dấu hiệu đúng |
|---|---|---|
| Thấy kết quả tức thì | Cận 70–100 mm, bắt đầu khi vật đang chạy, ưu tiên khóa máy, chỉ lùi 4–7% khi cần lộ thêm bối cảnh | Mép trước đổi nhanh, phần sau lộ ra tự nhiên. |
| Cho biết ai thao tác | 35–50 mm qua vai, trượt ngang khoảng 2–4% khoảng cách tới đích, lấy nét vào ngón tay | Vai mờ tạo khuôn, mặt sản phẩm không bị che khi bấm. |
| Tôn chất liệu | 50–85 mm, arc 5–10° quanh mesh, nguồn sáng sượt vỏ | Độ dày xuất hiện, reflection di chuyển, bóng không quay theo máy. |
| Phô quy mô | 24–35 mm, dolly lùi qua tiền cảnh và hạ máy nhẹ | Có điểm tụ và tỷ lệ người–vật rõ, không méo mặt ở rìa. |
| So sánh | Khóa máy cùng tỷ lệ và đường chân trời trước/sau | Khán giả tự nhìn ra thay đổi. Không thêm zoom để giả khác biệt. |
| Nối cảnh | Cho mép gần lấp vùng chủ thể 3–6 frame, cắt ở pha che | Hình mới nối cùng hướng và có điểm hãm. |

Dùng camera5.mjs để điều khiển assets/cinema.mjs được chép vào dự án bởi new.py. API studio(canvas,{paper,exposure,dof}), await rig.hero(url,span), await rig.photo(url,[x,y,z],height), rig.shoot(u,A,B,{arc,focusA,focusB,aperture}). Xem examples/studio-test.html. Tâm vật được chuẩn hóa, chỉnh lại sàn, pivot và điểm nhìn theo vật. Đạo diễn khả năng thấy mặt bên bằng vị trí máy. Nếu thay camera bằng scale cả trang mà hình không đổi, đường máy chưa tạo chiều sâu.

## Chiếu sáng và độ sâu trường ảnh

1. Dùng nguồn chủ đạo chếch ngang 30–55°, cao hơn chủ thể 25–45°. Từ khung xám kiểm silhouette, lỗ hổng, bóng đổ. Đặt nguồn bù yếu hơn 1,5–3 stop hoặc một tấm hắt rộng. Đèn viền chỉ tách mép khuất, không tô sáng đều quanh người. Không để giấy cháy thành trắng, tóc mất chi tiết hay kim loại đen do thiếu môi trường.
2. Dùng môi trường phản xạ đã lọc PMREM, chọn HDRI có quyền hoặc RoomEnvironment. Key, rim và nền cùng logic với ảnh thật. Tạo bóng tiếp xúc nhỏ bám dưới vật, bóng theo hướng nguồn rộng và mềm dần. Kiểm acne và bóng tách khỏi chân ở cận rồi mới chỉnh bias. Giữ chi tiết vân ở vùng sáng lẫn tối. Phủ grain rất nhẹ sau khi tone map nếu cần, seed cố định theo thời gian.
3. Chọn điểm focus cụ thể như đồng tử, chữ số hoặc mép nút. Đo chiều sâu camera-space. Đặt nét sau khi bố trí máy. Mặt phẳng nhân vật chính phải rõ. Mờ tiền cảnh khoảng 6–20 px, môi trường xa 2–9 px ở 1080p khi có lý do. Mở rộng trường nét khi demo UI hoặc giá. Một lần chuyển nét kéo 7–14 frame, bắt đầu trước từ nhấn 2–3 frame, kết ở vật vừa được nhắc.
4. Bokeh và motion blur khác nhau. Dùng BokehPass trên mesh kín, nhìn viền mảnh, lỗi halo, độ mờ lệch. Dùng subframes của seek2mp4 cho vật đang chuyển động. Không phủ Gaussian blur lên cả trang. Cảnh cắt dứt khoát cần giữ ảnh trước và sau riêng. Vùng cắt đặt ngoài blur nếu đọc chữ thấy bóng đôi.

## Nhịp và chuyển cảnh

- Khởi điểm 30 fps. Frame 0 có chủ thể. 0–5 có hành động và âm chạm. 6–15 đọc kết quả. 16–36 mở ngữ cảnh. 37–65 đổi cỡ hoặc góc để chứng minh. Chỉ dùng như gợi ý, cân lại theo câu thật. Một shot động 25–65 frame, proof đọc lâu hơn, cú chèn 8–16 frame. Không quay lại bố cục cũ nếu nội dung không đòi hỏi.
- Cắt theo chuyển động cùng chiều, hình dáng hoặc điểm nhìn. Trước khi chuyển ghi tọa độ mục tiêu và hướng vận tốc vật. Giữ điểm mới cách điểm cũ dưới khoảng 10% khung khi muốn liền. Khi cần cú sốc, thay quy mô hoặc tương phản nhưng vẫn giữ trục. Chuyển mặt qua tiếng đi trước 2–4 frame hoặc kéo đuôi tiếng qua cut 3–8 frame. Không lạm dụng whip hay flash.
- Vật đang chạy qua hai shot cần vận tốc tương ứng hai phía. Dùng linear cho đoạn xuyên điểm cắt, quintic cho bắt đầu và dừng, hãm từ từ ở cuối. Chỉ overshoot 1–3% cho vật nhẹ. Khối nặng cần trễ, ma sát và điểm dừng mềm. Không cho mọi lớp cùng nảy.
- Mặc định cắt thẳng theo hành động. Match cut hoặc che khuất chỉ khi giúp nối mắt. Giữ nền ổn định theo 15-camera-direction.md. Không dùng transition pack ngẫu nhiên. Quay lại tốc độ 0,25× tại cut, tìm đường biên, vật bay ngược, frame trắng, clip layer và chữ đè nhau.

## Typography có chiều sâu

1. Bắt đầu với cặp font có sẵn Manrope (dòng phụ, số, tên riêng), Barlow Condensed Bold (động từ chính), Newsreader Italic chỉ dùng điểm nhấn khi đủ glyph Việt. Thử “ĐỔI GÓC MÁY • ỨNG DỤNG • 1 TỶ” ở bản render, kiểm ă, ơ, ư và dấu chồng. Nếu thiếu, thay bằng font Việt đủ dấu cho cả cụm. Không giả nghiêng hoặc ép ngang chữ. Đợi document.fonts.ready và kiểm font đã load thật.
2. Ba kiểu bố cục thay theo câu. Chữ lớn nằm sau vai, cụm ngắn nằm trong khoảng trống trước hướng nhìn, số khối nổi trên nền tương phản đã lấy nét. Một cụm 2–6 từ, 1–2 dòng. Từ chính 88–146 px, dẫn 44–66 px, số có thể 150–210 px. Điều chỉnh theo chiều rộng đo thật, không cắt dấu. Không biến mọi từ thoại thành tiêu đề.
3. Dùng type-depth.css, tùy nền chọn .mgv-title hoặc .ink. Tạo shadow sát nét 1–3 px cộng lớp mềm hướng nguồn 8–22 px. .relief chỉ dành cho một cụm quan trọng. Độ sâu còn đến từ mask nhân vật che 5–15% chữ trang trí, chữ chính luôn trọn và rõ. Với chữ khối thật, dùng extrude cạnh vát nhỏ, vật liệu bắt sáng và bóng lên mặt đường. Không dùng outline đen dày để chữa nền thiếu tương phản.
4. Cho chữ hiện theo cụm nghĩa. Từ phụ trước 2–3 frame. Trong 5–9 frame, chữ chính đi 22–52 px từ hướng chuyển động, blur 8→0, opacity 0→1 và scale 0,96→1. Giữ nét ổn định, để đọc ít nhất 0,7 giây, giá khoảng 1,2–1,8 giây. Thoát 4–7 frame theo vật khác. Không split theo ký tự UTF-16 làm rơi dấu. Tách bằng từ hoặc Intl.Segmenter. Dùng textFrame nguyên cho chữ để lấy mẫu subframe không làm nhòe lúc đọc.
5. Dùng màu chữ sáng/tối theo luminance nền ngay chỗ đặt. Chọn tương phản tối thiểu khoảng 4,5:1 cho chữ nhỏ, 3:1 chữ lớn. Chuyển đỏ sang một chi tiết trong ảnh thay vì luôn tô đỏ font. Xem trên khung nhỏ và tắt âm để kiểm thứ tự đọc.


## MGV for MUSE · 5.0.1

Dùng type-depth.css trong tất cả dự án. Mỗi nhóm phần tử sát mép trên dùng một wrapper data-mgv-edge="top", mỗi nhóm phụ đề sát dưới dùng data-mgv-edge="bottom" và lớp mgv-caption. Trên khung 1080×1920, dịch xuống 16 px và lên 16 px tương ứng từ vị trí cũ. Chỉ dịch một lần ở lớp ngoài, giữ transform hoạt ảnh ở lớp con. Không dịch chữ giữa khung hoặc cả video. Dùng .mgv-title cho tiêu đề, giữ bóng ba lớp rõ sát nét, .ink trên nền sáng. Nếu vẽ canvas/WebGL áp dụng độ dời tương đương và bóng sát + bóng mềm. Kiểm dấu và biên chữ trên cả nền sáng lẫn nền tối. Bộ trộn mặc định tăng riêng SFX 1 dB, không cộng lần hai. Giữ tiếng nam, music=false, không gắn nhạc khi render. Muse thêm nhạc tại TikTok cho ca đăng. Không đẩy dự án, giá riêng, lời khách, báo cáo hay video lên kho công khai.
