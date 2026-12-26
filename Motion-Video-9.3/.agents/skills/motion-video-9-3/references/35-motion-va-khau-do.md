# 8.1 · Dẫn mắt bằng chuyển động, chữ, ánh sáng và vùng nét

> Đọc [36 · Giọng đanh, bóng động và hiệu ứng](36-giong-bong-chuyen-dong.md) trước. Ưu tiên 37 và 38 khi có khác biệt.

Đọc cùng 26–34. Dùng tài liệu này cùng mục 36 cho mọi cảnh mới, cả khi chỉ nhận một đoạn kịch bản. Dùng bản motion7.mjs, relight8.mjs, studio8.mjs, project7.html, paper7.css và type-depth.css nằm cùng skill. Không ghép file cùng tên của bản cũ. Ví dụ có thể chạy nằm ở examples/paper7.json và trang xem thử. Không đăng lên mạng.

## Trước khi viết keyframe

1. Nghe lại câu, gạch dưới thứ cần nhìn vào đúng âm tiết nhấn. Nếu nói “đổi nền, vẫn giữ gương mặt”, đích nhìn là mắt và đường viền tóc. Nếu nói “một chi tiết”, chọn đúng vòng lấy nét hoặc nét khắc. Không dùng một tiêu đề chiếm cả khung để bù cho thiếu hình.
2. Tạo bảng từng nhịp trong dự án. Ghi frame bắt đầu, frame đọc rõ, âm tiết nhấn, frame rời, chủ thể và ảnh nguồn, vị trí chi tiết cần giữ nét trong ảnh, hướng sáng, lớp xa và gần, hướng vào và ra, vùng cấm, điểm nối và nhịp âm thanh. Kiểm bằng khung thu nhỏ trước. Dùng ảnh thật làm bằng chứng riêng theo 26–27.
3. Phác ba trạng thái của cùng một cảnh. Vẽ điểm đầu bên ngoài biên hoặc ở tỷ lệ rất nhỏ, vị trí đọc đủ và đường thoát ra. Đặt ảnh làm lớp dẫn, chữ đi sau 3–6 frame. Đến điểm nhấn, hình đã rõ và tiêu đề gần đủ kích thước. SFX bám điểm chạm hoặc đổi ý. Không rải âm theo mỗi ký tự.
4. Chọn quan hệ giữa hai cảnh. Vật tròn có thể dẫn sang vật tròn khác. Nhân vật nhìn sang phải thì dành khoảng trống bên đó cho dòng giải thích đi vào. Nếu hai chủ thể cạnh tranh, thu vật cũ sớm hơn, đặt hai đường đi khác phía hoặc dùng tiền cảnh che đúng lúc. Không làm hai mặt người hòa tan vào nhau.

## Chuyển động có điểm đầu và điểm cuối

Đồng hồ là frame thực 30 fps. Tại một frame bất kỳ, kết quả phải như nhau khi tua xuôi, tua ngược và render song song. Dùng thời gian phần lẻ của bộ dựng để tính hình. Không tạo bộ đếm riêng, CSS transition, setTimeout hay số ngẫu nhiên trên từng khung.

Mỗi lớp type, image, host, rect, ring, disk và rule được bọc trong plane. travel81 tác động ngoài phép chiếu của vật. Tỷ lệ thay đổi quanh tâm vật đã chiếu. Đường máy, quỹ đạo riêng và chuyển động chậm của nền vẫn chạy. Nền giấy phủ kín khung. Phụ đề là lớp đọc riêng. Các phần trang trí cố định được đi vào một lần và còn sống qua nhiều cảnh. Không bắt chúng xuất hiện lại ở mỗi câu.

Ví dụ cho một tiêu đề chính, dữ liệu bổ sung vào lớp type có id, at, out, text, size và keys.

    "role81": "hero",
    "travel81": {
      "enter": "grow", "exit": "shrink",
      "inFrames": 20, "outFrames": 19,
      "blurIn": true, "blurOut": false, "handles": 0
    }

- Ngoài các điểm nhấn ở mục 36, vào bằng left, right, top, bottom hoặc grow. Ra bằng một cạnh trong bốn cạnh hoặc shrink. Tên cạnh luôn chỉ vị trí ở ngoài khung. Ví dụ enter left là từ trái đi vào, exit left là đi ra phía trái. Không có chế độ fade. Với chữ dài, ưu tiên grow hoặc cạnh gần nhất. Vật nhỏ từ rìa có thể trượt. Chữ phụ có thể lên từ dưới rồi thu về điểm nhìn. Tránh quét ngang cả khung với một tiêu đề dài.
- Dùng 18–24 frame cho chữ phóng, 24–32 cho chữ trượt và khoảng 32–40 cho ảnh lớn. Điều chỉnh theo kích thước thực sau phối cảnh. Khóa x/y ở đoạn đọc vẫn trôi nhẹ khoảng 15–35 px mỗi giây. Mỗi đoạn chỉ một hướng chủ đạo. Tại chỗ nối, nhịp nền tăng nhẹ theo flow71. Không tua nhanh giọng hay rút thời lượng toàn phim. Không tạo khoảng đứng hình cho dù đọc giá hay ngắt hơi.
- at và out là biên kế hoạch, out loại trừ. handles từ 0 đến 14 frame cho phép chuyển động chạy sớm và kết thúc trễ chừng đó ở hai phía. Mặc định bằng 0, riêng ảnh hoặc host cũ có reveal hoặc retire mặc định 12 để nối hình. Kiểm tra chồng hình và tránh hé lộ kết quả trước lời. Đặt 0 cho bằng chứng, bất ngờ, mốc giá hoặc nhân vật có thời điểm xuất hiện bắt buộc. Đặt handles nhỏ hơn nếu nhìn thấy một bản sao bé trôi sai chỗ. Dữ liệu cũ reveal/retire không còn điều khiển độ trong.
- Nhịp quá ngắn sẽ tự co hai pha chuyển động để chừa khoảng đọc. Đây là bảo vệ kỹ thuật. Nếu chữ không kịp rõ trong 12–18 frame, giảm chữ phụ hoặc gộp hai ý thành một bố cục, đồng thời giữ toàn bộ lời trong phụ đề. Không tạo lớp ngắn hơn 4 frame. Hình ở đầu phim có phần chạy đà trước frame 0. Vật ở cuối phim tiếp tục đi qua điểm cắt để còn đọc được CTA. Muốn vật cuối thực sự thoát, đặt finish=true trong travel81 và giữ một lớp khác chuyển động đến cuối.
- blurIn và blurOut nhận true hoặc false độc lập. Thử chữ nét vào, ảnh phóng có nhòe, chữ ra có nhòe, ảnh rời nét. false tắt nhòe chuyển động nhân tạo của lớp ở pha đó. Phần lấy nét bên trong ảnh và tích phân màn trập của bản giao vẫn độc lập. Đặt blur=0 tại khóa đọc. Không đi từ opacity 0 lên 1 ở giữa khung. Với chữ nền, đặt opacity81 cố định khoảng 0.15–0.30. Mã dùng độ đục lớn nhất của key cũ nếu không khai báo. Không dùng key opacity để hẹn giờ.
- Với mesh động, áp đường đi vào host một lần, rồi cho camera hoặc mesh thực quay làm lộ cạnh. Nếu bám điểm chuẩn bằng data-track71, cập nhật theo tọa độ chiếu cuối cùng gồm chuyển động của plane. Không phóng cả host lẫn camera cùng lúc. Xem frame đầu, trước và sau mọi mốc giao, giữa đoạn đọc và frame cuối.

## Phân cấp chữ và vùng an toàn

Khung 1080 × 1920. Module tự hạ toàn bộ lớp hình và tiêu đề 52 px, tương đương 2,81% chiều cao. Giữ tọa độ thiết kế ban đầu trong keys, không cộng 54 lần nữa. Thanh nhãn nhỏ có thể đặt y=118 trước phép dịch. Không đặt thông tin bán hàng quan trọng sát thanh nhãn. Chừa khoảng trống dưới vùng tìm kiếm TikTok theo bản xem trên thiết bị thực. Tránh dấu cao hoặc chữ nghiêng vượt đường an toàn khi máy tiến gần.

| role81 | Kiểu mặc định | Công dụng |
|---|---|---|
| hero | Poppins ExtraBold 800 hoặc Bold 700 | Cụm chính giữa, giá và con số chủ đạo |
| lead | Lora Italic 570 | Dòng mở, câu hỏi, giọng gần gũi |
| aside | Newsreader Italic 500 | Chú thích ngắn, chuyển ý |
| body | Manrope 450 | Chữ thường, giải thích cần đọc kỹ |
| label | Space Grotesk 700 | Nhãn gọn, tên bước, đối chiếu |
| number | Oswald 640 | Chỉ mục ở rìa |
| punch | Be Vietnam Pro 800 | Từ phụ cần lực, có nhiều dấu |

Gán hero chủ động kể cả khi cỡ nhỏ. Nếu không khai báo vai trò hay headline8, chữ từ 110 px được ưu tiên Poppins trừ folio, ghost hoặc silent. Chỉ dùng weight khi muốn thay trọng lượng của vai trò. Để giữ kiểu phụ tự chọn, khai báo headline8=false và face theo mục 28, bỏ role81. Chuẩn hóa NFC và kiểm từng nguyên âm ghép. Gặp ký tự Poppins thiếu, dùng dự phòng Be Vietnam Pro đã kèm theo. Không kéo dẹt chữ để vừa chiều ngang.

Một cảnh chọn một tiêu đề chính, một kiểu phụ tương phản. Các nhãn nhỏ nhất giữ tính nhất quán. Ví dụ “Bạn nhìn” nghiêng dẫn vào “thấy gì?” Poppins. Ở cảnh não, chữ “nhớ” nằm sau đỉnh não, “điều gì?” đặt trước vùng có độ tối vừa, không chạm phụ đề. Cảnh kết chuyển sang Newsreader Italic và Poppins. Thay đổi có lý do theo lời. Không đổi kiểu chữ trong cùng một từ. So dấu, khoảng trống giữa hai dòng, độ nghiêng và bóng ở kích thước điện thoại.

Phụ đề ở x=540, đáy hộp y=1432, hạ 54 px so với 8.0. Chỉ một dòng tối đa năm từ, gõ theo toàn bộ lời, ThanMD trắng nghiêng, bóng theo nét, không nền. Đặt ngoài .mv7, không nhận travel81, shader, shadow tiêu đề hay hiệu ứng máy quay. Dải kiểm tra 1324–1464. Dùng hướng dẫn 21 và 29 nếu font chỉ có trong CapCut.

## Bóng, chất liệu và khẩu độ

Chọn phía có đèn từ ảnh gốc trước khi tạo bóng. Đèn trái trên cho bóng xuống phải, đèn phải trên cho bóng xuống trái. Đặt lighting8.key cho cả cảnh, key8 cục bộ cùng phía. Đặt một cạnh tối cạnh nền sáng để thấy độ dày. Không tối mọi thứ cùng lúc. Ở cảnh kim loại, bảo vệ đúng mép khắc và dải phản xạ. Ở mặt người, bảo vệ tròng mắt, đường mi và vùng da còn chi tiết.

- Bóng Poppins được tính theo hình chữ với ba tầng. Khi nguồn trái, lần lượt lệch (1,3), (4,13) và (9,30) px với bán kính CSS 4, 22 và 57 px. Lớp gần đậm, lớp xa rộng. Chữ phụ dùng 3, 15 và 35 px, chữ sáng trên vật tối dùng 4, 25 và 59 px. Không đổ bóng cho vệt sao, chữ chìm trang trí, nhãn sát viền. Bóng ảnh bám alpha, bóng xa lệch 13 × 25 px, bóng chân 0 × 5 px. Đặt shadow=false cho ảnh đã có bóng cùng hướng. Bằng chứng proof8 loại khỏi pass này.
- relight8.mjs dùng một lượt xử lý WebGL2 khi tải ảnh. 8.1 tăng độ tách giữa phần hứng sáng và phần khuất, dải phản sáng, viền phía nguồn và tương phản trung gian. Nén mềm vùng gần trắng đen. power81 mặc định 1.25 cho vật, 0.86 cho chân dung, giới hạn 0–1.6. Đặt trên từng ảnh để tránh áp cùng cường độ cho da và kim loại. lighting8.power81 toàn cục sẽ thay mức mặc định. Giữ gain=1 để bắt đầu. Kiểm không mất chữ khắc hoặc bệt tóc. Ảnh thật để chứng minh kết quả phải có proof8=true, material8="proof". Không làm đẹp kết quả.
- studio8.mjs cho khối thật dùng đèn chính 3.15, viền 1.78, bù trời 0.26 và môi trường 0.23. Một bản đồ bóng mềm 1024, bán kính 2.6. Bật castShadow trên vật và receiveShadow trên mặt nhận. Khi di chuyển vật hoặc nguồn, cập nhật bóng theo frame. Không dùng ray tracing. Với vật liệu kim loại nên điều chỉnh roughness trước khi tăng công suất thêm.

Ví dụ cho ảnh ống kính có vành trước lệch trái. Đây là các trường bổ sung của một lớp image.

    "material8": "glass",
    "power81": 1.35,
    "shadow": true,
    "lens81": {"focus":[0.40,0.48], "radius":[0.24,0.18], "blur":5},
    "travel81": {"enter":"grow", "exit":"shrink", "inFrames":37,
                 "outFrames":37, "handles":10, "blurIn":true, "blurOut":false}

1. Đo trên ảnh nguồn kể cả phần trong suốt. Chia tọa độ điểm cần rõ cho chiều rộng và chiều cao ảnh. Gốc trên trái, hai trục từ 0 đến 1. focus bám vật khi dịch hoặc phóng. radius là hai bán trục chuẩn hóa 0.04–1. Khoảng cách elip dưới 0.77 giữ nét, đến 1.95 đạt mức mềm tối đa. blur trong 0–12, thường 3–5. Tăng radius để giữ nhiều vùng nét hơn. Không đổi blur cả khung khi chỉ cần mép ảnh mềm.
2. Mắt người nằm lệch thì dịch focus về mắt gần, mở ngang vừa đủ cho cả hai mắt khi nhìn thẳng. Bàn tay cầm máy cần nét ở ngón chạm nút. Hình bộ não giữ nếp cuộn chính, làm mềm mặt sau. Tờ giấy phải đọc chữ hoặc logo cần nguyên vẹn thì đặt blur=0. So ở cỡ thật, kiểm biên alpha không viền đen.
3. Đây là mô phỏng độ sâu trường ảnh theo vùng nét hình elip trong ảnh, không suy ra chiều sâu giải phẫu hay bản đồ khoảng cách từ ảnh phẳng. Với vật thể phức tạp, tách tiền cảnh, chủ thể và hậu cảnh thành các lớp độc lập. Dùng focus theo z để chuyển nét giữa các lớp. Khi cần lộ mặt sau, dùng mesh thật và phối cảnh camera. Tránh nhân đôi blur cục bộ và blur cả lớp. Không phủ bộ lọc lên tiêu đề hoặc phụ đề.
4. Mở bản xem thử, dừng ở cảnh não, đổi giữa nét chọn lọc, nét toàn vật, shader 8.0 và ảnh gốc. Chỉ so ánh sáng và vùng nét trên vật ở cùng frame. Bóng và bố cục vẫn là 8.1. Nếu WebGL2 không khả dụng, xem lighting8.json. CSS dự phòng không có mô phỏng khẩu độ. Không ghi kết quả là shader khi báo css-fallback.

## Kiểm trước khi giao

- Chạy đúng chuỗi ở 12 và 34. Đọc review/travel81.json để kiểm từng lớp, cạnh, thời lượng, số frame vào, đọc, ra và độ đục. last=null là lớp đi tiếp đến cuối video. Nếu mất pha, tăng thời gian lớp hoặc gộp ý. Nếu báo fade, gỡ opacity động ở cả lớp và wrapper. Chạy lại text_sync.py rồi phối lại SFX sau khi sửa thời gian.
- Đọc review/lighting8.json để đối chiếu từng vật, vùng nét và font. Kiểm review/motion71.json, review/cadence71.json, review/on-screen71.json. Có review_fast thì giảm quãng hoặc tăng thời gian. Chỉ tiêu không có khung dừng, không bước nhảy đơn, không lặp ảnh giải mã. Kiểm thêm bằng mắt ở tốc độ thật và nửa tốc độ. Không dùng khung có chữ đổi để che cảnh nền đứng.
- Kiểm chữ đúng tâm, phụ đề đủ mọi âm tiết và không bị elip. Không đẩy phụ đề lên xuống từng cảnh. Xem trên nền giấy sáng, áo tối, cảnh có vật ở trước chữ và ở điểm chuyển nét. Xem file sau mã hóa. Giữ preset 1221 và 30 fps liên tục. Không ghi đè dự án gốc, không đổi giọng hoặc thêm nhạc khi chỉ nâng hình.
