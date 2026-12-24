# 5.0 · Chọn âm theo việc đang diễn ra

## Lệnh mặc định

Giữ OmniVoice nam và lời rõ. Không nhạc nền. Tắt toàn bộ audio của stock, HTML, video minh họa và bản demo. Chỉ mix audio/voice.wav với hiệu ứng đánh dấu sự kiện. Không tự phát pop theo từ hay quick-ting theo cụm. Máy quét vẫn đọc mọi lần chữ hiện để không lệch thời điểm. Phần lớn chữ giải thích có thể im. Xem nguyên tắc vận hành ở 14-text-sound.md.

Trước khi chọn âm, đọc library/sound-design-foley/SKILL.md về vai trò và vật liệu, library/sound-plan/SKILL.md về ưu tiên giọng và lập bảng cue, library/direction-5/heygen-com/sound.md về transient, library/direction-5/barty-bart/SKILL.md về kiểm tra bản xuất. Các tài liệu gốc có nhắc nhạc, công cụ host và cấu hình khác. Chỉ vận dụng phương pháp biên tập. Dùng mã Python cục bộ của bộ này, không chạy dịch vụ hoặc trình tạo giọng khác.

## Làm ba lượt trước khi trộn

1. Đọc lời, đánh dấu **một** bất ngờ, việc đang làm, dấu hiệu thành công, lợi ích chính và hành động cuối. Khi có 3–4 từ cùng một ý, chọn đúng từ làm thay đổi nghĩa. Đọc to cả câu để nhận ra phụ âm dễ bị xóa. Không lấy từ “không” hay “hỏng” riêng lẻ làm biển báo lỗi nếu cả câu là “không còn lo hỏng ảnh”. Thay bằng xác nhận khi thấy bằng chứng.
2. Chạy phim câm. Ghi vào storyboard.md các cột frame hình, sự kiện, vật liệu, lực, khoảng cách, loại âm, lý do phải nghe, vùng phải để trống. Khoanh thời điểm ngón tay chạm chứ không chọn đầu hoạt ảnh tay, khoanh lúc bề mặt bị xé chứ không chọn lúc tay đưa tới. Với clip hướng dẫn dùng mốc hiển thị thật. Không lấp chỗ thiếu hình bằng âm thanh. Hiệu ứng có nghĩa khi bỏ nó đi người xem khó nhận ra điều gì vừa xảy ra.
3. Bật riêng lời. Chọn âm ngắn hơn khoảng trống có sẵn. Trùng tên sản phẩm, chữ số hoặc phụ âm đầu thì thử giảm 2–4 dB hoặc tách hành động 1–3 frame. Chọn lại âm có phổ khác trước khi hạ cả lời. Mốc đồng bộ phải quay về hình thật. Không tăng gain toàn bộ chỉ vì một tiếng nhỏ.

## Mở đầu có lực nhưng hợp lý

Khung đầu đã có vấn đề hoặc kết quả. So ba ứng viên trên cùng hình, giữ cùng mức giọng. Dùng khoảng 1–4 frame đầu để giọng bắt nhịp hoặc mắt vừa nhìn thấy điểm sai. Hook phải rơi trong 15 frame đầu. Cho một điểm sắc, đuôi ngắn và khoảng thở. Đừng xếp chuông + tiếng hét + bass drop + pop. Cảm giác bất ngờ đến từ độ tương phản, thời gian nảy âm và việc nhìn thấy nguyên nhân. Mở đầu được nhấn hơn tiếng phụ, vẫn giữ giới hạn đỉnh.

| Ý cảnh đầu | role và nguồn thử | Điều cần khớp | Tránh |
|---|---|---|---|
| AI trả sai, hình bị tách | tech, Q187 hoặc Q231 | xung số 100–180 ms đúng frame lỗi bật ra | dùng cho mọi video công nghệ chỉ vì đề tài |
| Cảnh báo sai thao tác | warning, Q017 hoặc Q187 | tiếng kim loại hoặc glitch rất ngắn ở dấu lỗi | câu phủ định “không lỗi” |
| Vật cứng, kết quả bất ngờ | shock, Q167 hoặc Q017 | cạnh kim loại va hoặc nắp bật, dập đuôi sớm | kéo dài âm cao trên tên hàng |
| Đẹp lên, lộ kết quả đúng | bright hoặc reveal, Q095, Q059, Q233 | nảy sáng đúng lúc chi tiết lộ | còi báo động cho kết quả tích cực |
| Thao tác thật trong phần mềm | touch, Q031 hoặc Q069 | nhấn nút rõ trong cửa sổ hình | một beep cho từng dòng phụ đề |

Tự nghe đoạn đầu ít nhất trên cấu hình mono nhỏ và tai nghe nếu công cụ cho phép. Khi chỉ có số liệu, ghi rõ phần chưa nghe. Chọn ứng viên theo bốn câu hỏi. Có đúng vật hoặc trạng thái không? Người xem còn nghe rõ từ đầu không? Có cạnh sắc ở âm lượng nhỏ không? Phần đuôi có để lộ từ kế tiếp không? Chỉ giữ khi đạt cả bốn. Với âm gây mệt, giảm thời lượng rồi đổi chất âm. Không cố tạo giật mình bằng cách ép quá mức hoặc thêm còi kéo dài.

## Phối màu âm

- Vật liệu là gốc. Tạm chia cứng/nhám/mềm/điện tử, gần/xa, nhẹ/nặng. Chuột bấm cho giao diện, bàn phím cho hành động gõ, trượt không khí cho lớp trượt, âm khô trầm nhẹ cho con số đáp xuống, xác nhận sáng cho kết quả. Vật xa hơn có mức nhỏ hơn và ít cạnh cao hơn. Không biến slide chữ nhỏ thành tiếng nổ điện ảnh.
- Lập một họ âm xuyên từng đoạn. Mở bằng tín hiệu lỗi, vào thao tác dùng tiếng thật, kết quả dùng âm gọn cao hơn, giá có tiếng đặt xuống và CTA dùng một click. Cùng họ có nhiều take. Không đi lần lượt qua thư mục chỉ để khoe nhiều âm. Đặc biệt, whoosh chỉ hợp khi thứ gì đó thật sự quét qua khung. Camera lock và focus đổi nhẹ thường nên im. Dành 0,3–0,6 giây yên trước một reveal nếu lời cho phép.
- Đồng bộ cạnh đầu của tiếng chạm, không lấy đầu file MP3. Với rising whoosh, nghe trước, xác định đoạn chuyển động, đặt đầu luồng khí trước điểm đáp, đỉnh gần cut. trim_ms là phần bỏ ở nguồn, frame là thời điểm phần âm đã cắt xuất hiện trên timeline. Ví dụ đỉnh nằm sau điểm cắt nguồn 100 ms, muốn đỉnh ở f120 thì bắt đầu f117. Đừng thêm impact thứ hai nếu file đã có tiếng đáp. Tự xem dạng sóng để biết thực tế. Không suy ra từ tên.
- Mỗi lần lộ giá trị không nhất thiết có âm. Với chuỗi ba bước, có thể đặt tiếng gõ đầu, trượt khi thay lớp, xác nhận sau bước ba. Chừa các chữ “lượt 1/2/3” im. Để CTA nhận một click rõ, giữ phần cuối cho giọng và card. Tránh phát tiếp khi chỉ có dòng nhỏ xuất hiện.
- Phân biệt khoảng lặng có chủ ý với lỗi kỹ thuật. Khi tắt SFX, lời vẫn phải dẫn nội dung. Khi tắt lời, tai nhận ra tương quan hình–hành động mà không nghe một chuỗi gõ đều. Khi nghe đủ, âm lớn nhất không che mất thông tin có giá trị.

## Kho tích hợp

assets/sfx5/index.json lưu 244 bản gốc khác nhau theo SHA-256, gồm QUẠ BASIC 114, SUSPEND ALERT 67, Anime SFX 52 và SFX NHẬT BẢN 11. ID Q001–Q244 ổn định. Định dạng gốc gồm 210 MP3, 21 WAV, 10 MP4, 2 WebM và 1 AAC. FFmpeg lấy luồng tiếng, không cần phụ thuộc ổ D hay giải nén kho lần nữa. Mỗi dòng có file, original, sha256, role, auto, seconds, onset_ms, peak_db và centroid_hz. onset_ms ước lượng bằng lần đầu biên độ mono vượt 9% đỉnh. centroid_hz là trọng tâm năng lượng phổ khoảng 200 ms từ đó. Sai số có thể đến từ đuôi nhạc, nhiễu, pha stereo hoặc nhiều sự kiện. Số cao không đảm bảo âm phù hợp hay dễ nghe.

59 nguồn được sơ tuyển cho chế độ tự động theo loại và tín hiệu. Bộ chọn dùng các nhóm hẹp hơn trong POOLS theo vai trò. Không có đánh giá nghe thủ công toàn bộ. Các tiếng nói, la hét, tham chiếu meme, file dài, tiếng có nhạc hoặc ngữ cảnh mơ hồ giữ ngoài chọn tự động. Với nguồn ngoài danh sách tự động, kiểm tra đoạn thật và quyền dùng, ghi auditioned=true nếu thực sự đã nghe, ghi đúng trim_ms và length_ms. Không gắn cờ giả. Nhạc không được dùng làm hiệu ứng. Tệp do người dùng cung cấp không mặc nhiên có giấy phép thương mại. Ghi nguồn theo tên gốc, ID và đoạn cắt. Khi chưa rõ quyền dùng cho quảng cáo công khai, đánh dấu để xác minh, đừng ghi CC0. Không đăng tự động.

## Cách dùng

Trong thư mục dự án, dùng Python UTF-8 của môi trường cài đặt. Ba lệnh đầu lần lượt kiểm kho, tìm theo tên hoặc vai trò, tạo WAV nghe thử 2 giây.

    & $py -X utf8 "$S/scripts/spot.py" --check
    & $py -X utf8 "$S/scripts/spot.py" "whoosh"
    & $py -X utf8 "$S/scripts/spot.py" --preview Q187
    & $py -X utf8 "$S/scripts/mix.py"

Mẫu sound.json ngắn, cần thay mốc và nguyên nhân theo hình thật.

    {
      "music": false,
      "auto_text": false,
      "hook": {"frame": 3, "role": "tech", "id": "Q187", "length_ms": 155, "why": "Hai biên ảnh lệch nhau ở khung lỗi"},
      "events": [
        {"frame": 46, "role": "type", "why": "Bấm phím sửa"},
        {"frame": 96, "role": "move", "why": "Mép phông mới trượt sang phải"},
        {"frame": 144, "role": "proof", "db": -11, "why": "Hai điểm mắt trùng nhau"}
      ]
    }

Các role hợp lệ gồm shock, tech, reveal, warning, touch, type, move, proof, offer, call, beat, bright, material. Nếu không chỉ ID, chương trình ưu tiên nguồn khác họ trước rồi đến nguồn lâu chưa dùng. Hook tự chọn ưu tiên phần có phổ sáng. Chỉ định ID để quyết định chính xác. Để auto_text=true cho nháp, kiểm tra đề xuất, với bản chốt ưu tiên danh sách biên tập tường minh và auto_text=false, luôn có hook đúng nội dung. Xóa hoặc thay các cue hiểu sai phủ định, ẩn dụ, CTA và con số. Cài đặt cũ với đường dẫn file cần chuyển sang ID và role, không cộng lại hiệu ứng cũ.

- Các mốc tay chủ động ưu tiên trên từ khóa, rồi chữ hoa. Hai mốc tay cách nhau tối thiểu 6 frame. Cue từ khóa nhường khoảng 17 frame, chữ phụ 36 frame. Giữ khoảng trống dài hơn khi cần. Không lặp cùng ID trong 180 frame, không hai lần liền nhau, không cùng họ trong 32 frame liền kề. Hai âm cùng chức năng nên nối bằng khoảng lặng hoặc hành động khác, không đổi nhãn cho qua kiểm tra.
- Mốc ban đầu trước master là −5,8 dBFS cho hook, −10,5 cho hành động, −14 cho chữ phụ. Có giới hạn RMS của từng lát và giảm độ gắt của âm sáng phụ. db điều chỉnh từng cue, gain_db chỉnh chung, mặc định +1 dB trong bản MGV, peak giới hạn từ −22 đến −4 dBFS. Lát dài 55–750 ms, tự thu ngắn trước cue sau, fade đuôi. Không dùng con số peak để kết luận một tiếng đã to bằng giọng.
- mix.py ghi các stem riêng trong audio, review/text-cues.json ghi mọi chữ, review/sfx-plan.json ghi điểm phát và lý do các chữ còn lại im, review/mix-v5.json ghi mã kiểm tra, số cue và số nguồn. So từng cue với hình. Kiểm không trùng tiếng dính sẵn trong video. Nghe các mốc 0–2 giây, chuyển nhanh nhất, kết quả, giá và CTA. Chạy mgv_qc.py trên MP4 thật, mục tiêu khoảng −12,5 LUFS-I, đỉnh AAC tối đa −1 dBTP, không lệch quá nửa frame. Nếu uncertain_hits có giá trị, soi dạng sóng 50 ms đầu, thử nguồn rõ hơn rồi xuất lại. Đừng tự bỏ qua chỉ vì tổng LUFS đạt.
