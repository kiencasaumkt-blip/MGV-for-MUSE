> Bản 9.6 ưu tiên [phối âm theo sự kiện](../library/sound96/SKILL.md). Các ví dụ cũ chỉ minh họa. Không tắt âm chữ tự động của score96.py, không lặp pop/ting liên tục.

Dùng duy nhất VoiceStudio Fish Drama 3 theo director10/11-GPU-101.md.

# 5.0 · Quét thời điểm chữ hiện để biên tập tiếng

Không nhạc nền. Xem 16-sound-design.md để lập kế hoạch. Mọi chữ nhìn thấy là một ứng viên. Hành động, lời và khoảng trống quyết định có phát âm hay không. Dùng data-sfx="ignore" cho chi tiết trang trí, không dùng để giấu lỗi. Tách chữ theo grapheme tiếng Việt, ghép các phần cùng nghĩa. Giữ ID ổn định khi chữ đổi màu, kích thước hoặc tọa độ. Đừng tách số khỏi đơn vị.

## Tạo khung chữ

Ưu tiên words4.mjs do new.py chép. Một root cho một bố cục. Dùng các root chồng cùng tọa độ khi đổi tiêu đề để span cũ ẩn vẫn không đẩy dòng sau. Xem examples/color-test.html. Ví dụ trong module của phim.

    import {words4} from './words4.mjs'
    const title = words4(document.querySelector('#main'), [
      {id:'a',text:'ĐỔI',at:3,out:44},
      {id:'b',text:'NỀN',at:10,out:44,className:'hot'},
      {id:'c',text:'SAO LẠI ĐỔI MẶT?',at:20,out:44,block:true}
    ])
    // Trong hàm seek của phim, sau cập nhật hình
    title(textFrame)

at là frame đầu chữ thấy được. out là frame không còn thấy. ID không trùng. Tạo node một lần. Ở mỗi lần seek tính toàn bộ opacity, transform và blur từ textFrame nguyên, không dùng đồng hồ thực hoặc phát MP3 trong JS. title là ví dụ, không thay toàn bộ hàm seek. Lớp cha không được có lần fade vào khác làm lùi onset.

Dùng data-sfx-id duy nhất. mode auto là mặc định cho dự án mới. Giá trị pop và ting cũ chỉ được đọc để phân loại word/phrase trong dự án cũ, không chọn file âm.

1. Chốt font, asset, DOM và window.__v2Ready. Dùng camera5.mjs trong __seekToFrame. Chạy scripts/text_sync.py. Công cụ đọc HTML từng frame, gộp chữ mới cùng frame, xem opacity tổng hợp, viewport và thay đổi nội dung. Đọc review/text-cues.json và dense_frames. Thấy chữ cũ vào lại sai thì sửa ID, xử lý opacity của lớp cha, font hiện trễ, phần ẩn hoặc code phụ thuộc thời gian thực.
2. Với chữ vẽ bằng canvas, video hoặc mesh, thêm canvas-text.json. Ví dụ một mảng [{"frame":26,"id":"price","text":"9 CÁ","mode":"auto"}]. Không khai báo trùng DOM. Đối với mask hoặc lớp che, soi f−1, f, f+1 ở ảnh thật. Dùng ignore trên DOM khi đã có mốc thay thế chính xác trong canvas-text.json. Khi hoàn toàn không có chữ mới dùng no_text=true trong sound.json.
3. Chạy mix.py và đọc review/sfx-plan.json. So cue với chuyển động và các từ quan trọng. Nếu là lời dẫn, câu phủ định hoặc nhãn trang trí, để im. Khi đề xuất chưa đúng, chuyển auto_text thành false và chọn chủ động các điểm theo 16. Sau mỗi lần đổi hình hoặc lời, chạy lại mix. Khi thay nội dung ảnh/video mà vẫn cùng tên, chạy lại text_sync.py trước. Đừng sửa file trong review để qua kiểm tra.
4. Quét và xuất là hai giai đoạn. Dùng render.py all, sau đó mgv_qc.py theo 12. Đối chiếu hit ở MP4, mở contact.jpg và rà motion.json. Chỉ giao khi cả bản hình và âm đều đã được kiểm tra, ghi rõ giới hạn khi không nghe trực tiếp được.
