# 7.1 · Phụ đề theo lời và tiêu đề theo ý

> Motion Video 8.1 ưu tiên 35 cho hình ảnh, chữ và chuyển động. Các ví dụ cũ chỉ để tra kỹ thuật. Giữ giấy sáng, mực đen, điểm đỏ, ảnh đơn sắc. Chữ chính di chuyển trong chiều sâu. Chỉ phụ đề đứng yên ở đáy y=1394.

Dùng cho mọi video có giọng đọc. Ưu tiên quy tắc ở đây nếu ví dụ cũ ghi khác. Mục tiêu là khi tắt tiếng, người xem vẫn đọc đủ câu để hiểu vấn đề, điều kiện và lời mời. Tiêu đề trên dẫn mắt vào ý quan trọng. Hai lớp có đồng hồ chung nhưng công việc khác nhau.

## 1. Từ bản thu tới chữ

1. Viết lời như nói. Khi đã thu xong phải kiểm tra lời thực tế với kịch bản, đặc biệt các chữ phủ định, tên riêng, giá và đơn vị. Nếu nói sai, thu lại ngay. Không chữa bằng cách viết phụ đề đúng lên âm sai. Với audio do người dùng đưa, chép lời thực sự nghe được và căn mốc trên đúng tệp cuối.
2. voice.json dùng tts cho toàn bộ câu, stress cho trọng âm và caption cho nhãn tùy chọn trên hình. Không xóa tiếng gọi, câu đệm, từ lặp có thật và câu chuyển ý khỏi phụ đề. Bỏ các lệnh trong ngoặc vuông. Không đưa direction, emoji trang trí hay ký hiệu âm thanh vào dòng chữ.
3. scripts/voice.py tạo cues.json từ take cuối. speech là câu đầy đủ. words lưu kết quả máy nghe để đối chiếu. subtitle_words là chuỗi cần vẽ. Mỗi phần tử có source, text, start, end, at và method. at là frame đầu tiên được phép gõ từ này. So với âm tiết nghe thấy, đừng căn vào mốc chuyển shot. Khi nghe thấy một mệnh đề nối qua cảnh, phụ đề nối qua theo, không chạy lại từ đầu.
4. Tên sản phẩm đọc theo âm Việt có thể viết đúng chính tả. Bộ này gộp “ây ai” thành AI, “ây pi ai” thành API và “tô ken” thành token. Chỉ dùng spellings cho phép đổi tương đương một thuật ngữ, tuyệt đối không dùng để rút ý. Ví dụ một dòng có "spellings":{"miu zờ":"Muse"}. Không nối qua dấu câu. Với “sáu mươi phút”, giữ “sáu mươi phút”. Tiêu đề trên có thể là “60 PHÚT”.
5. Ví dụ từ Gói 3. Câu “Khoan đã! Nói chuyện với ây ai mà cứ phải chờ nó đọc hết à?” được chia thành “Khoan đã!” → “Nói chuyện với AI” → “mà cứ phải chờ” → “nó đọc hết à?”. Chỉ dùng “Chờ AI đọc hết à?” làm ghi chú phía trên. Câu “Hiện tại tính năng này mới mở qua API cho nhà phát triển thôi” phải còn nguyên điều kiện. Không dùng riêng “Mới mở qua API”.
6. Xem review/delivery6.json. Khi ASR viết khác, bộ căn thời gian dùng từ trùng làm mốc, rồi đối chiếu với bản thu theo lời chuẩn. substitution nghĩa là mốc dựa vào tiếng nhận dạng khác chữ, forced là căn theo văn bản, review là chỗ cần kiểm kỹ. Nghe 0,3 giây trước và sau. Với nhận dạng “ngắp” thay cho “ngắt”, nghe bản thu để quyết định. Không tự khẳng định đó là lỗi nhận dạng. Khi giọng đúng nhưng mốc sai, thêm word_ms, một số mili giây cho từng tiếng trong tts tính từ đầu WAV của câu đã tỉa, trước khi gộp tên. Ví dụ “Khoan đã!” có thể là [0,220] nếu đo được như vậy. Mốc phải tăng và nằm trong file. stress_ms chỉ sửa vùng nhấn, không thay word_ms. Đổi audio thì bỏ các mốc tay cũ. Không chạy --no-align cho phim giao.
7. Sau khi chọn giọng và nhịp, chốt cues. Chạy lại khi thay lời, tốc độ, khoảng nghỉ, thời điểm vào giọng hay file mẫu. Tuyệt đối không chia đều thời lượng cả câu cho từng tiếng. Không đủ dữ liệu thì căn lại thay vì dùng caption tóm tắt.

## 2. Máy đánh chữ theo từng ký tự

Một dòng cho cả video, thay cụm cũ bằng cụm tiếp theo. Ưu tiên cụm 3–5 từ, tối đa 5 từ. Câu hô có thể 1–2 từ. Đo chiều rộng chữ thật sau khi nạp font. Đừng ngắt tên, số và đơn vị, động từ ghép hoặc từ phủ định khỏi nội dung nếu còn chỗ. Đừng để một chữ đơn lẻ rơi sang cụm cuối vì cố đếm đủ năm. Khi cần đổi cách chia, chỉnh cặp từ ưu tiên trong bản sao module dự án. Giữ nguyên thứ tự và mốc từ.

- Mỗi từ bắt đầu vào frame gần đầu âm nhất. Cho chữ đầu hiện ngay, gõ tiếp trong 1–5 frame theo độ dài tiếng và tốc độ đọc. Từ trước phải hoàn tất trước lúc gõ từ sau. Một từ quá ngắn có thể ra trọn trong một frame. Không gõ trước cả cụm. Chỉ xóa sau khi đã đọc xong. Không có con trỏ chớp, không có tiếng bàn phím, pop hoặc ting theo ký tự.
- Dùng Intl.Segmenter tách cụm ký tự tiếng Việt. Tránh cắt chữ ghép dấu thành phần rời. Khung đầu Gói 3 có thể là K → Kh → Kho → Khoa → Khoan. Ở từ có dấu, “đ” → “đã” → “đã!”. Không làm mờ, nảy hoặc phóng từng chữ dưới.
- Đo chiều rộng theo font đã nạp. Phần đang thấy luôn căn giữa x=540, lề trái và phải bằng nhau ở mọi bước gõ. Khung có hai lề 129 px. Đáy y=1394 nhờ bottom 478 px và translate -48 px. Giữ nguyên vị trí tiêu đề và CTA khi sửa phụ đề. Nếu hình cắt dải đọc, dịch hình hoặc đổi góc.
- Đọc [29](29-phu-de-trang.md) trước khi dựng. Chữ trắng #FFFFFF, nghiêng phải 10°, bóng đen mềm bám nét. Tắt nền, quầng, hộp, đường viền, bóng khung và cả hai pseudo-element. Không cho thêm tấm lót trên nền sáng.
- Than Medium 58 px, độ đậm 500, cỡ chung cho toàn phim. Giữ nguyên tên riêng, từ phủ định, số và đơn vị. Nếu quá dài, tách sớm hơn, chỉ giảm cỡ chung khi chính một từ dài hơn vùng đọc. Không bỏ lời.

## 3. Thiết lập font và kiểm tra

Tên người dùng gọi là ThanMD. Họ font là Than, kiểu Medium, tên đầy đủ Than Medium, PostScript Than-Medium. Không nhầm với Than Bold, Thin hay phông của tiêu đề. Module thử font hệ thống theo đúng tên. Với bản được phép dùng độc lập, có thể để tệp trong fonts của dự án và chèn trong head trước khi import module, ví dụ <meta name="mmv-than" content="./fonts/Than-Medium.ttf">. Kiểm tra có đủ dấu ă â đ ê ô ơ ư, ắ ễ ộ ờ ự và chữ hoa trên file thật. Không ghi đè bằng CSS toàn trang. Không chép phông trong cache CapCut vào gói. Bản đó ghi giới hạn ở CapCut, Pippit và JianYing.

Nếu chưa có bản độc lập, module dùng Manrope cho bản xem trước. Đọc review/subtitles6.json để báo đúng tên font. Không gọi bản Manrope là bản ThanMD. Đường xuất dùng font trong CapCut:

1. Chạy scripts/text_sync.py và scripts/mix.py, sau đó scripts/render.py all --capcut. Lệnh tạo video có giọng, hiệu ứng, tiêu đề phía trên và không in phụ đề dưới. Dùng bản này để tránh hai lớp chữ. Giữ nguyên khung 30 fps từ đầu đến hết và đặt điểm đầu video tại 0.
2. Nếu có quyền điều khiển CapCut, tự nhập video nền và **một** tệp SRT. Ưu tiên review/CapCut-typed.srt nếu trình nhập bảo toàn các đoạn ngắn. Đây là trạng thái chữ đã gõ theo từng mốc, không thêm hiệu ứng lần hai. Nếu CapCut gộp đoạn, xê dịch tâm hoặc bỏ chữ, thay bằng review/CapCut-ThanMD.srt, chọn hiệu ứng vào Máy đánh chữ (Typewriter) trong CapCut, căn tốc độ và tách mốc theo review/subtitles6.json. Tệp theo cụm một mình không chứa hoạt ảnh. SRT không lưu font, vị trí hay bóng.
3. Chọn toàn bộ phụ đề, áp ThanMD / Than Medium cho tất cả, giữ một dòng, căn giữa x=540, canh đáy y=1394. Áp chữ trắng nghiêng, bóng theo 29, tắt nền và viền. Đối chiếu trước, giữa và cuối phim. Kiểm tra chữ đầu, chữ đã hoàn tất, mốc đổi cụm, tiếng Việt và đoạn giá. Không tự tạo phụ đề AI lần nữa. Chỉ xuất bản chính sau khi kiểm mốc đúng và không có font khác. Nếu không truy cập được CapCut, giao nền và SRT kèm trạng thái rõ ràng. Không đăng.
4. Khi đã có bản Than Medium độc lập phù hợp, scripts/render.py all là đường xuất có chữ trực tiếp. Kiểm font trong cả trình duyệt duyệt và trình render. Dùng cùng máy, font, tỉ lệ. Không tuyên bố đã kiểm tra khi chưa xem bản cuối.

## 4. Quy trình ráp

    import {subtitles6} from './subtitles6.mjs'
    import {words4} from './words4.mjs'
    const {lines}=await (await fetch('./cues.json')).json()
    await document.fonts.ready
    const lower=subtitles6(document.querySelector('#comp'),lines)
    const upper=words4(document.querySelector('#title'),[
      {id:'q',text:'Chuyện gì xảy ra?',at:4,out:66,fx:'fade',block:true},
      {id:'p',text:'PHẢI CHỜ?',at:18,out:66,fx:'punch',block:true}
    ])
    // Bên trong hàm vẽ nhận tf nguyên từ __seekToFrame
    // lower(tf)
    // upper(tf)

Nạp type-depth.css trong head. Cả hai hàm khởi tạo một lần, gọi lại trong mỗi frame kể cả frame 0. Bố cục không nằm trong rig 3D. Dùng tf nguyên để nét chữ không bị hòa nhiều thời điểm khi renderer lấy mẫu chuyển động. Không chạy CSS animation theo thời gian thật. Với project 6.0 cũ, sao chép module và CSS mới vào **bản sao** của phim, chạy lại voice.py từ file thu cache nếu còn khớp. Dùng mẫu hiện hành để kiểm lại. Không chép đè app.js của người dùng.

## 5. Tiêu đề phía trên

Tham khảo cách CapCut dùng fade, slide, zoom và bounce tại [tài liệu hiệu ứng chữ](https://www.capcut.com/resource/loading-text-animations). Module words4.mjs tính theo frame, lấy cảm hứng từ cách chuyển động đó. Đọc thêm library/kinetic-typography/SKILL.md. Chọn theo điều mắt cần hiểu. Không bốc ngẫu nhiên chỉ để khác cảnh trước.

| fx | Frame vào | Khi phù hợp | Cách phối |
|---|---:|---|---|
| fade | 7 | dòng giải thích nhỏ | vào yên, nhường động tác cho từ chính |
| lift | 9 | tiêu đề mới | nâng 32 px sau mặt nạ, khóa ở đường cơ sở |
| slide | 8 | đổi bước hoặc hướng nhìn | vào từ cạnh gần điểm xuất phát, fromRight nếu cần |
| focus | 9 | câu hỏi, phát hiện | từ mờ nhẹ về rõ, thu cỡ rất ít |
| punch | 7 | lỗi, chữ phủ định, hook | bật lớn, vượt 3,2% rồi dừng hẳn |
| settle | 10 | giá hoặc kết quả | rơi về mốc, nảy 4 px đúng một lần |
| wipe | 9 | bằng chứng, thông tin mở ra | mở ngang cùng hướng thao tác |
| zoom | 8 | hành động cuối | từ 89,5% vào 100%, không lặp |
| tilt | 9 | một phản ứng dí dỏm | xoay tối đa 3 độ rồi về thẳng, tránh cho giá |

- Dựng khung tĩnh trước. Một dòng dẫn nhỏ và một ý lớn. Nếu dòng trên đã là cả lời, rút gọn dòng trên. Phụ đề dưới vẫn đủ. Chừa khoảng cho dấu tiếng Việt và bóng. Tối đa một màu nhấn cho mục tiêu chính, giữ cùng kiểu chữ cho cùng vai trò. Soi chỗ giao giữa giá và vật thể, ví dụ chữ giá sát mic ở cuối Gói 3. Rút gọn dòng dẫn, lùi vật khỏi vùng giá hoặc thu riêng dòng giá một lần trên toàn cảnh, không thu phóng theo từng frame.
- Chỉ một chuyển động mạnh tại một thời điểm. Khi máy đang di chuyển nhanh dùng fade hoặc giữ tĩnh. Khi máy dừng, bật từ có sức nặng vào đúng âm nhấn. Nếu motion chính là tay chạm nút, cho tiêu đề ra sau thao tác 2–4 frame. Không gõ máy đánh chữ cả ở đầu lẫn cuối. Không thêm ba hiệu ứng cho mỗi từ.
- Lập sơ đồ 3 nhịp. Câu hỏi dùng fade cho dẫn, punch cho vấn đề. Chứng minh dùng slide để đổi bước rồi wipe khi kết quả thật sự có trong hình. Giá để settle, giữ ít nhất đủ đọc số và điều kiện, kết bằng zoom nhẹ cho động từ. Nếu chủ thể đã rất động, chỉ dùng một trong các động tác vừa nêu. Dùng lại một kiểu cho cùng vai trò qua nhiều cảnh. Tắt âm xem mắt có dừng đúng nơi cần không.
- Thử ngẫu nhiên các frame vào, giữa, cuối rồi seek lùi. Đảm bảo chữ không nhảy, không che mắt hay giá và không thừa đuôi blur. Chỉ khóa nhãn góc cố định. Chữ chính đặt theo vật và phối cảnh theo 30. Frame out không còn hiển thị. Mốc at, out phải khớp phim thật, không sao chép số ví dụ.

## 6. Duyệt trước khi xuất

text_sync.py kiểm chữ thực ở từng frame, mốc từng từ, thứ tự, một dòng, giới hạn 5 từ, chiều rộng và đáy hộp. Đọc review/text-cues.json và review/subtitles6.json. Tua lùi một đoạn rồi trở lại đúng frame. Chỉ báo đồng bộ máy nếu đã qua phép đo. Kiểm thêm bằng tai tại đầu, số, tên và câu cuối. Sửa thời điểm trong dữ liệu lời thay vì kéo cả track để chữa riêng một chữ. Phụ đề không được kích hoạt hàng trăm tiếng gõ. Sau khi sửa, chạy lại bước quét, phối và xuất.
