# Nam11 trong VoiceStudio Drama 3

Đọc bài 11. Tạo fish11 trước khi gọi voice.py.

Dùng assets/Nam11.wav làm giọng tham chiếu và assets/nam11.json làm lời chép. Không truyền acting99 cho engine. fish11 mới là thẻ được ghép vào lời.

## Viết cho miệng người thật
1. Mỗi dòng là một câu có đường hơi. Câu thông thường giữ cả chủ ngữ và động từ. Câu hỏi giữ vế bất ngờ và vế hỏi trong cùng take. Không tách “vẫn còn lượt / mà sao / lại không / xuất được”. Tránh dấu phẩy để canh hiệu ứng. Nếu phải nghỉ lấy hơi, chọn biên giới ý trước khi thu. Bỏ dấu ba chấm, gạch ngang liên tiếp và từ đệm quá dày. Tách “Khoan! Xem kỹ nhé.” thành hai dòng. Cần một hơi thì viết lại thành một câu liền.
2. Giữ số liệu. Viết số bằng chữ trong phần phát âm nếu máy đọc không ổn, tiền và đơn vị đọc liền. “Năm mươi hai” không tách giữa số. Với từ nước ngoài, nghe bản nguyên trước. Nếu cần viết “tô ken”, ánh xạ bằng spellings về token, không đổi nghĩa hay cách ghi thương hiệu. Đọc lại thành tiếng các từ kề nhau. Tránh cụm tối nghĩa như “ác đai” nếu ý thật là mất quyền đăng nhập.
3. Với mỗi câu, chọn một từ hoặc cụm stress liên tiếp có thật trong tts. Nếu trùng, chỉ định occurrence tính từ 1. Viết acting99 riêng gồm tâm thế, cách đổi nhịp, điểm kết. Ví dụ “Ngỡ ngàng ở đầu, dồn vào không xuất, nâng nhẹ để hỏi”. Không chỉ điền “năng lượng cao” nhiều lần. Chỉ rõ câu đang nói với ai. Lập đường cảm xúc cả bài trước khi chọn take.

| Mục đích | emotion | Cách diễn và dấu hiệu cần thu lại |
|---|---|---|
| Mở gọn | snap | Bật phụ âm đầu, lên nhanh rồi hãm. Quá bảy tiếng nên rút câu, tránh hét kéo đuôi. |
| Nghịch lý | challenge | Vế đầu khẳng định, vế sau hỏi dồn, nhấc nhẹ cuối. Thu lại nếu chủ ngữ bị tách hẳn khỏi câu. |
| Rủi ro | heated | Nén đầu, bật động từ, kết chắc. Không chói ở âm xát. |
| Chuỗi lý do | drive | Nối hơi, tăng lực giữa câu, dừng sau luận điểm. Không ngắt theo từng danh từ. |
| Giá, điều kiện | price | Rõ từng âm số, một nhịp liền số và đơn vị. Không lướt chữ phủ định. |
| Giải tỏa | reassure | Âm ấm, vang, nhịp ổn định. Không hạ thành thì thầm. |
| Bật mí | delight | Nở giọng nhẹ ở đáp án rồi trả lại nhịp kể. Không cười chen lời. |
| Chốt | slam | Đặt lực vào hành động, hạ cuối có tiếng. Không nuốt âm cuối hay mắng người nghe. |

## Chọn take
Chạy voice.py --setup rồi voice.py. Lần đầu ưu tiên nhịp tự nhiên của mẫu. Câu nhiều số thử rate9=1.0. Câu hỏi khoảng 1.02, cảnh báo 1.03–1.06. Nghe trước khi tăng. gap9 giữa câu thường 190–270 ms cộng mép được giữ của hai take. Không lấy tốc độ làm cảm xúc. Dùng một người nói, tương phản căng → sáng tỏ → chắc. Nghe đoạn nối 0,5 giây hai bên để phát hiện đột ngột đổi tuổi giọng, âm lượng, vùng miền hay nhịp.

Nếu gãy hơi, viết gọn cụm từ và bỏ dấu ngắt giả trước. Nếu đều, sửa mục đích và từ nhấn, tăng take của riêng dòng lỗi. Nếu nghe nhầm thanh điệu, đổi câu dễ đọc và kiểm lại số liệu. Xóa word_ms và breath_ms cũ khi thay âm hoặc rate9. Sau hai lượt chưa đạt, đổi cách nói rồi thử tiếp, giữ nguyên tên và điều kiện. Không chọn bản sai chỉ vì to. Chỉ duyệt khi giọng nghe trực diện, rõ tiếng và chủ đích từng câu khác nhau. Chuyển bài 04.
