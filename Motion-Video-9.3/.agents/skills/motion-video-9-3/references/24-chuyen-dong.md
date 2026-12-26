# Chữ chuyển trong không gian, lấy nét và morph

> Về mỹ thuật, ưu tiên [35 · Chuyển động, phối chữ, bóng và vùng nét](35-motion-va-khau-do.md). Kiểm cả review/travel81.json trước khi xuất.

## Cảnh mới

Chỉ dàn cảnh khi đã có review/ready71.json hợp lệ theo 26–27. Đọc [30](30-phoi-chu-va-anh.md) và [31](31-muot-30fps.md) để chọn bố cục, nhịp và đường cong. Dùng [28](28-chu-bong-net.md) làm chuẩn phông, bóng và độ mờ thay cho các giá trị cũ. Giữ chữ phụ đề riêng.

Từ thư mục gốc chạy theo 12-run.md. new.py chuẩn bị index.html, font, Three.js, GSAP, camera5.mjs, paper7.css, motion7.mjs, morph7.mjs, words4.mjs và subtitles6.mjs. Chỉnh paper7.json theo paper7.example.json và thay toàn bộ hình, nội dung, thời điểm. Bản ví dụ dùng ba ảnh ở assets/v2/assets/cutout của skill, các đường dẫn ví dụ không phải tài sản phim mới. Có thể xem mẫu chuyển động không tiếng ở bản xem thử minh họa cũ nếu có. Phim thật dùng cue giọng đã thu. Cảnh có toàn bộ thời gian tính theo frame ở 30 fps. at tính cả, out không tính. Không đặt chủ thể, chữ và phụ đề dưới cùng transform.

## Xây chữ như vật thể

1. Đánh dấu vị trí khuôn mặt, mắt, bàn tay, nhãn sản phẩm và các phần bắt buộc phải hiện. Vẽ hướng nhìn, hướng vật đi và tâm chú ý kế tiếp. Xác định 1–2 từ để giữ lại nếu người xem chỉ lướt qua. Đặt phần dẫn nhỏ cạnh từ chính. Thử ít nhất hai bố cục ở khung nét nhất. Chọn phương án có khoảng thở và không cắt dấu tiếng Việt.
2. Chọn kích cỡ theo hình và độ dài. Có thể bắt đầu từ 46–84 px cho câu dẫn, 90–190 px cho cụm chính, 210–430 px cho một từ đồ họa, rồi tính lại theo cỡ chiếu. Cùng cỡ danh nghĩa nhưng z khác thì kích thước hiển thị khác. Từ gần máy được phép tràn khung khi chỉ là nhịp nối. Câu người xem phải hiểu cần có giai đoạn trọn vẹn. Không để chữ nhỏ cố định ở góc trái, không ép mọi ý vào một dòng lớn cùng cỡ. Không thay đổi tỷ lệ bằng bóp ngang chữ.
3. Với chủ thể trái, thử chữ bên phải ở độ cao mắt. Với vật ở giữa, thử chữ sáng trên vùng tối của thân và chữ nền bị che ở chân. Với cận cảnh tràn khung, để chữ lộ từ cạnh vật hoặc nối chữ đi theo hướng vật đang rời. Nếu đã hai nhịp cùng tọa độ, kiểm tra sự lặp có chủ ý hay do quên bố cục. Một số cảnh để hình kể chuyện hoàn toàn.
4. Mỗi cụm quan trọng có ba pha. Trong 6–12 frame đầu, chữ từ xa hoặc từ sau vật đi tới mặt nét. Trong 12–30 frame đọc, phần dư của chuyển động nhỏ, nét đạt đúng lúc âm nhấn, không rung. Trong 5–10 frame ra, chữ tăng tốc qua ống kính hoặc bị vật kế che, có vệt mờ. Câu dài giữ lâu hơn. Soát ở 0,5× và 1×. Cùng một cảnh chỉ cho một thứ tăng tốc mạnh.
5. Vận dụng các động tác theo 21 và kinetic-typography. Dẫn nhỏ dùng fade hoặc lift. Từ hô dùng punch nhẹ hoặc lấy nét từ xa, tránh nảy hai lần. Kết quả mở bằng wipe theo tay. Giá dùng settle rồi dừng. Chữ phụ đã chạy qua khung thì ảnh chính giữ yên cho người đọc. Không cộng một lúc zoom, rung, xoay, glitch và glow.

## Hợp đồng paper7.json

focus là dãy mốc {f,z} của mặt phẳng nét. layers là danh sách đối tượng có id, kind, order, at, out, keys. Dùng tọa độ tâm x,y trên 1080×1920. Khóa đầu phải đầy đủ. Khóa sau kế thừa thuộc tính trước. ease là đường vào khóa đó, dùng out để hãm, in để vút, smooth để nối mềm qua khóa trung gian cùng hướng và linear khi chuyển đều. Thuộc tính scale, rx, ry, rz (độ), z, opacity, blur (px), radius (%) điều khiển từng lớp. Ảnh có src, w, h, shadow, crop tùy chọn. Kiểu rect có thể đổi radius từ 50 thành 0. Dùng ring để khoanh và disk làm mảng sáng đỏ. Hạn chế đường trang trí.

Ví dụ phản ứng với một vật đang rời bên trái. Dùng trong layers, thay mốc theo voice. Câu dẫn kết thúc trước khi chữ chính ra.

    {
      "id":"verb","kind":"type","text":"Kịp không?","size":112,
      "at":42,"out":93,"order":14,"style":"ink","dof":0.022,
      "keys":[
        {"f":42,"x":889,"y":910,"z":-380,"ry":-23,"opacity":0,"scale":0.87},
        {"f":54,"x":610,"y":747,"z":18,"ry":0,"opacity":1,"scale":1,"ease":"out"},
        {"f":81,"x":580,"y":735,"z":42},
        {"f":92,"x":-435,"y":562,"z":680,"rz":-6,"scale":1.22,"blur":7,"ease":"in"}
      ]
    }

order quyết định lớp che. Ví dụ đỏ 3, chữ xa 6, ảnh chủ thể 10, chữ rõ 14, vật trước 18, chữ lớn mờ 26. z điều khiển phối cảnh CSS ở tiêu cự 1650 px. Cỡ gần đúng bằng size × scale × 1650 / (1650 − z). z dương gần máy. Nếu chữ phải chuyển từ sau vật ra trước, cho cross có z, behind và front. Chuyển thứ tự khi chữ khuất hoặc đã tách khỏi biên vật, tránh nhảy lớp. Chữ thực sự cần mặt cạnh hãy dùng geometry và vật liệu trong Three.js. Chữ CSS trong phối cảnh là một mặt phẳng. Không tự gọi nó là mesh đùn khối.

Theo độ sâu, chữ gần có thể qua z=350–700 và mờ. Chữ đọc để z gần mặt nét, thường trong ±85. dof điều khiển độ nhòe theo khoảng cách tới focus. tolerance là vùng giữ nét. Thay focus trong 8–14 frame khi cần chuyển chú ý. Xóa phông trên phần ngoài tiêu diện. Vệt nhòe chuyển động dùng bốn mẫu vị trí trễ trong chưa đến nửa frame, tự tắt khi đứng yên. Lớp vệt không sinh tiếng. Với cảnh đã dùng lấy mẫu thời gian mạnh có thể đặt trail=false cho lớp đó. Nếu chữ đọc bị dính, thu ngắn hành trình, giảm tốc ở điểm dừng hoặc lùi nhịp lấy nét. Không phủ blur toàn video. Đặt silent=true cho chữ trang trí tràn mép.

Camera dùng pose5 và camera.json. Một dolly nhỏ dùng mức 0,035–0,075, slide dùng khoảng 0,015–0,045. Lớp gần phản ứng mạnh hơn lớp sau theo depth. Đặt camera=false cho lớp cần đứng độc lập. Không chạy vòng máy quanh PNG. Luôn dùng lock cho so sánh cần cùng góc. Cắt khi vật che có cùng hướng và tốc độ hoặc khi hình vừa dừng. Đừng hoạt náo máy chỉ vì đang có khoảng lặng.

## Ba cách chuyển hình

- Chung đường viền. Nối vành micro với vòng đỏ, ống kính với đồng tử. Đo tâm và bán kính thực tại frame chuyển. Giữ một vật làm neo. Chuyển mặt nạ trên 6–10 frame, đến lúc che kín thì thay ảnh, giảm tốc khi hé cảnh mới. Màu đỏ đổi từ tròn tới ô bo rồi tới khung để nối ý. Không ép hai khuôn mặt tan vào nhau.
- Chuyển bằng vật che. Từ khổng lồ hoặc vật cận lướt ngang nghiêng nhẹ, đi nhanh nhất đúng lúc cắt. Đổi nội dung khi bị che, giữ hướng vận tốc 2–4 frame sau cắt. Vùng nét chạy sang chủ thể mới. Dùng khi hai hình không tương đồng, đừng làm biến dạng anatomy hoặc chữ nhãn bằng morph giả.
- Biến dạng mesh thật. Xem morph7.example.json và morph7.mjs. Ghép module, morph, host vào paper7.json. from/to là frame toàn phim. Host cần w,h,order và thời gian tồn tại. Mesh nguồn và đích dùng cùng số đỉnh, chỉ mục và ánh xạ bề mặt. meshMorph7 tính trọng số từ thời gian tuyệt đối, cho phép tua lại. Thử vòng tròn thành khung bo ở f18–48 là ví dụ kiểm hình học. Phim thật thay bằng vật có ý nghĩa. Không gán morph giữa hai model tải ngẫu nhiên. Khác lưới thì dựng lại tương ứng hoặc nối bằng vật che. Không bẻ cong ảnh phẳng để giả quay mặt sau.

## Phụ đề giữ nguyên

Duy nhất một lớp subtitles6 bên ngoài scene. Giữ x=129–951, tâm x=540, đáy y=1432, một dòng tối đa năm từ, font và cỡ cố định như 21. Dùng chữ trắng tinh, nghiêng phải 10°, bóng bám nét theo 29. Tắt mọi nền phụ đề. Không nhận z, blur, camera hoặc scale của tiêu đề. Từng ký tự đến đúng lúc với nguyên dấu. Tua tới đầu, giữa và cuối rồi tua ngược. Duyệt thật toàn bộ y=1324–1464. Nếu vướng vật, chỉnh hình. Không di chuyển phụ đề để tránh.
