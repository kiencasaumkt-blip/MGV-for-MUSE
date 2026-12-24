# Motion Video 8.1 · Giọng đanh, bóng chuyển động và điểm nhấn biến hình

Đọc trước khi viết hooks.json, voice.json và paper7.json. Ưu tiên mục này khi khác 18–21 và 35. Giữ nguyên bố cục, phụ đề, shader, kho SFX và chuẩn xuất của 8.1. Mỗi video bắt đầu từ kịch bản. Tự lên cách đọc, đường máy và hình minh họa theo 26–35.

## 1. Diễn như một người đang bực đến mức phải nói ngay

Mở bằng lỗi thấy được, một động từ chặn hoặc một câu hỏi vặn. Hình dung đang ngăn người bên cạnh bấm nhầm. Dứt phụ âm đầu, có hơi đến cuối, ngắt gọn sau ý. Hướng cơn bực vào chuyện vừa xảy ra. Đừng bịa sự cố, giá, lời chứng thực hay hạ nhục người nghe. Nếu là bài giải thích, thể hiện sự quyết liệt qua cách chốt nguyên tắc. Với câu nêu giá, liều lượng, điều kiện, tên gói hay hướng dẫn, ưu tiên rõ nghĩa.

Giữ profile power, language vi và cùng giọng nam power.wav. Dùng delivery81 bằng heated. Các trường emotion, stress và direction là chỉ dẫn riêng cho bộ dựng. Tốc độ được gửi cho OmniVoice. Bộ xử lý sau thu điều chỉnh âm đầu và biên độ trên vùng từ đã căn mốc. Các thông số dưới đây là giá trị trước chuẩn hóa.

| emotion | Cách diễn | Tốc độ | Nghỉ sau | Lực đầu | Nhấn tối đa |
|---|---|---:|---:|---:|---:|
| snap | Quát chặn, âm đầu bật ngay | 1.115 | 115 ms | +2.05 dB | +3.45 dB |
| challenge | Hỏi vặn, giữ lực ở chữ cuối | 1.07 | 145 ms | +1.45 dB | +3.1 dB |
| heated | Bực tức, nói dồn, dằn chỗ sai | 1.12 | 95 ms | +1.55 dB | +3.05 dB |
| slam | Hãm nhịp và chốt đanh | 0.995 | 205 ms | +1.75 dB | +3.2 dB |

Mỗi dòng có một ý diễn. Nếu thiếu emotion, direct_power81 đọc direction và vai trò câu để chọn chế độ. Dòng đầu thường là snap, câu phản vấn là challenge, câu cuối dùng slam. emotion ghi rõ luôn có ưu tiên. Tốc độ hoặc khoảng nghỉ nhập tay cũng có ưu tiên. Khi tái sử dụng dự án, xóa các giá trị cũ không còn chủ ý. Giữ nguyên thẻ cũ nếu đoạn đó thật sự cần đổi sắc thái. Trong một bài 30 giây nên có hai hoặc ba đỉnh năng lượng, mỗi đỉnh gồm một đến hai câu. Đan xen drive, explain và price. Không để mọi lời đều lớn, nhanh và cùng độ cao.

Thử ba hook cùng giọng, có seed riêng, trong examples/hooks.json. Một câu chặn trực diện, một câu cáu có tiếng hừ, một câu bật bất ngờ rồi hỏi. Đổi nội dung theo bài, không giữ câu ví dụ nếu sai thực tế. Dùng scripts/hooks.py theo mục 12, nghe từng take. Chọn bản rõ chữ, ít thời gian chờ và trọng âm ăn khớp với hình đầu. Chép nguyên dòng đã chọn sang voice.json rồi chạy voice.py và căn lại hình, phụ đề cùng SFX. Giữ khoảng trống cho âm đầu. Tiếng chuông hoặc va mạnh không được che từ cần nghe.

Ví dụ một dòng trong mảng lines

    {"id":"v02","seed":9021,"emotion":"heated","direction":"Gằn vào chữ mất, bực vì phải làm lại.","tts":"[dissatisfaction-hnn] Lại mất cả buổi rồi!","stress":"mất cả buổi","caption":"Lại mất cả buổi!"}

Các thẻ nội tuyến có ích gồm [dissatisfaction-hnn] cho tiếng hừ bực, [surprise-ah] hoặc [surprise-oh] cho phát hiện bất ngờ, [question-ah] cho âm hỏi. Chỉ một thẻ trong một dòng. Một câu ngắn có thể không cần thẻ. Nếu âm đệm trì hoãn chữ quan trọng, nghe giả hoặc bị đọc thành chữ, bỏ thẻ và thử lại seed. Không ghi [angry], [shout], [snap] hoặc lời đạo diễn vào tts. Không để thẻ lọt vào phụ đề, chữ trang trí hoặc SFX. Không tự đổi cao độ toàn câu tiếng Việt.

Bộ xử lý giảm nhẹ tối đa 0.85 dB trước cụm nhấn khi đủ khoảng trống và căn được đúng từ. Nếu trọng âm trùng đầu câu, giảm phần tăng đầu còn 45%. Khi chữ vốn đã mạnh, bộ xử lý giảm phần cộng thêm. Không tăng gain toàn bài để thay thế cảm xúc. Xem review/delivery6.json, đối chiếu attack_db, applied_db, method và các từ cần nghe lại. Không phán giọng hay chỉ từ số đo. Nếu vẫn thì thầm, viết lại câu ngắn hơn, thay seed, chọn take có âm đầu rõ. Đảm bảo nghe rõ giọng qua loa điện thoại trước khi giao.

## 2. Chữ chỉ có bóng

Xem khung 75/222 trong Xem-thu-Motion-8.1.html. Từ NHÌN chỉ để lại một bóng đen mềm trên mảng đỏ. Mắt và bộ não ở trước bóng. Những lớp có style ghost được đưa vào chế độ này. Có thể đặt shadowOnly81=true trên một lớp type, silent=true, order=5, face=narrow, opacity81 khoảng 0.17–0.26, kích thước 260–390 px, nghiêng nhẹ. Đặt hình chính ở lớp 8–12 và bề mặt nhận bóng ở lớp 2–4. Mặt chữ trong suốt. Không nhân đôi tiêu đề, không tạo bản chữ rõ ở trên. Không tính bóng vào phụ đề hay lịch SFX.

Chọn một chữ ngắn từ chủ đề đã nói, có dáng đẹp, không mang thông tin mới. Đôi khi chỉ cần một phần nét đi qua mép mảng đỏ. Không dùng giá tiền, phủ định, mã giảm giá hay thông tin phải đọc. Đặt kéo dài khoảng 30–50 frame, có hướng lướt và góc nghiêng riêng. Tránh trùng mắt, miệng, tiêu đề và trục phụ đề. Với phim 20–40 giây thường chỉ cần một hoặc hai lần. Nếu đã có bóng trong kế hoạch, bộ dựng không tự sinh thêm. Khi chưa có, phim từ 145 frame có thể lấy một từ ngắn của tiêu đề phù hợp. Nếu không có từ phù hợp, bỏ qua.

## 3. Bóng vật thể tự dài ra

Dùng ảnh tách nền có alpha thật. Chọn lớp có bề mặt nhận bóng, khoảng trống và đủ thời gian. Tại cảnh bàn máy tính, quan sát từ giây 4.8 đến 7.2. Giữ bóng tiếp xúc sát chân. Thêm hai lớp bóng mềm cùng hình dáng của ảnh, đổ về phía đối diện nguồn sáng, vươn từ từ rồi tiếp tục dịch nhẹ. Tất cả dùng cùng thời gian với vật nên khi tua không bị lệch pha.

    "longShadow81": {"length":110,"alpha":0.27,"frames":38}

length là biên độ theo pixel thiết kế, phạm vi 12–170. alpha từ 0.04 đến 0.36, frames từ 15 đến 90. Thử 70–110 px và 28–48 frame. Chọn dài hơn khi đèn xiên thấp, ngắn khi chân tiếp đất rõ. Nếu bóng trông như hai bản sao, rút độ dài, giảm alpha và kiểm rìa alpha ảnh. Với vật liệu trong suốt, ảnh so sánh, ảnh có bóng thật hoặc ảnh bị cắt mép, đặt longShadow81=false. Không kéo bóng đen hình chữ nhật. Với mesh thật, dùng mặt nhận bóng và đèn ở mục 32, không nhân đôi bóng trên host. Bộ dựng tự chọn một số ảnh cách nhau ít nhất 240 frame nếu chưa đặt thủ công.

## 4. Biến hình vừa đủ, giữ ảnh đi liên tục

Tham khảo hướng dẫn chính thức của [CapCut về keyframe, mask và chuyển cảnh](https://www.capcut.com/resource/how-to-use-capcut). Các hiệu ứng sau là cách triển khai riêng của 8.1 trong bộ dựng. Không cần cài CapCut cho các đường chuyển động này.

| Giá trị travel81.enter hoặc travel81.exit | Cách dùng |
|---|---|
| wipe | Mở hoặc khép mặt nạ theo cạnh mềm khi vật đi ngang. Hợp với dòng chữ dẫn và ranh giới trước/sau. |
| iris | Mở hoặc thu vùng nhìn theo elip, có chuyển động dọc nhẹ. Hợp với đồng tử, thấu kính hoặc điểm cần soi. |
| fold | Lật mở hoặc gập theo trục X. Dùng ở chữ phụ, nhãn giấy hoặc vật phẳng. Tránh mặt người và vật liệu có hình học phức tạp. |

Ví dụ đặt trong một lớp type

    "travel81": {"enter":"fold","exit":"shrink","inFrames":17,"outFrames":22,"blurIn":false,"blurOut":true}

Đếm riêng lần vào và lần ra có thực của các lớp chính. Dùng khoảng 5–15% cho ba hiệu ứng mới, còn lại dùng chuyển động chính theo 35. Với đoạn rất ngắn, tối đa một điểm nhấn và có thể không cần dùng. Tránh dùng cả hai đầu của cùng lớp. Không dùng cho bằng chứng và phụ đề. Không chuyển cả cảnh sang fade. Khi chưa chọn thủ công, bộ dựng tìm chữ phù hợp cách ít nhất 150 frame. Đặt accents81=false ở gốc kế hoạch nếu đã tự đạo diễn toàn bộ. Cờ này tắt chọn tự động, vẫn giữ những hiệu ứng đã chỉ định rõ.

Mọi ảnh đang thấy phải có chuyển động liên tục. Trong đoạn nói, giữ trôi nhẹ có mục đích. Ở điểm nối cho nhanh hơn một chút rồi hãm lại. Không để ảnh đứng khi chữ chạy. Không tính biến đổi bóng, nhiễu, biến đổi màu hay gõ phụ đề là chuyển động thay thế. Ảnh so sánh vẫn giữ nguyên nội dung gốc và dùng cùng hướng, cùng nhịp dịch để nhìn chính xác. Nếu camera=false hoặc flowGain bằng 0, ảnh vẫn giữ một mức trôi tối thiểu. Với hình thật trong host, kiểm điểm chiếu trên mesh.

## 5. Nghiệm thu

Chạy text_sync.py trước mix, rồi render theo 12. Mở review/travel81.json, kiểm shadowOnly, longShadow, enter, exit và visibleFrames. Kiểm từng ảnh còn đang thấy qua các frame liên tiếp. Khi gặp Frozen image, sửa đường máy hoặc khóa đang triệt tiêu nhau, không gỡ kiểm tra. Đối chiếu thời điểm mở mặt nạ với thời điểm thấy chữ thật. Kiểm đúng nội dung bằng mắt vì hộp hình học không nhận ra được mọi vùng bị che. Kiểm motion71.json, cadence71.json, lịch SFX và bản MP4 cuối. Giữ phụ đề ThanMD trắng, gõ đủ lời, đáy 1394, tối đa năm từ, không nền. Không thay đổi chuẩn xuất hay thêm nhạc.
