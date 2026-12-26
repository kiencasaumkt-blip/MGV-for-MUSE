# 9.3 · Từ giọng đã chốt đến từng frame

Đọc [39](39-gap8.md) trước khi tạo giọng. Ví dụ dùng cho mốc bên dưới.

    {"speaker":"Gap8","lines":[{"id":"c01","tts":"Khoan đã! Nhìn kỹ chỗ này.","stress":"Nhìn","emotion":"snap","take":1}]}

Lời cho TTS khác ghi chú diễn xuất. Mỗi câu một trọng âm. Tách câu dài trước khi thử. Kiểm ASR trên chính take đã chỉnh thời gian. Nếu máy nghe sai dù người nghe xác nhận giọng đúng, thêm word_ms cho toàn bộ tiếng của dòng, tính từ đầu review/<id>-dry.wav theo mili giây, tăng nghiêm ngặt trong độ dài take. Không đoán. Chạy lại voice.py. Với nhiều lần lặp của từ nhấn, dùng occurrence tính từ 1. Đổi lời phải đo lại mốc. Không để tiếng hiệu ứng che vấp.

## Từ lời sang ảnh

timeline.json.frames bằng cues.json.frames, tính từ tổng mẫu giọng cuối kể cả nghỉ. Không giới hạn thời lượng. Xem review/guide9.json. hits9 là mảng trong mỗi beat. Ví dụ câu mẫu ở trên có {"i":2,"word":"Nhìn","layer":"eye","job":"b01","fx":"focus","sfx":"reveal"}. i tính từ 0 trong cả cue, word khớp cả dấu câu. Thêm một hit trên chủ thể đang thấy ở từ đầu trong 15 frame mở, dùng shock hoặc bright. Kiểm vị trí ảnh khi khách chỉ định. job phải đúng ảnh đã duyệt. Một beat một hay nhiều điểm rơi, từ nối thì giữ chuyển động nhẹ. Dẫn mắt vào từ trước, cho chạm, bật hoặc rõ nét ngay frame at của từ khóa. punch phóng, lift nâng, turn xoay, slide dịch, focus làm rõ. Chuẩn bị 4 frame và trả 8 frame. Không làm lộ đáp án trước lời. Để SFX null khi nhiều lớp cùng nhấn, một âm chính cho một hành động. Luân phiên thao tác, va chạm, lướt, bằng chứng và chốt. Cách tối thiểu 6 frame giữa các âm chính.

Sau khi sửa giọng, làm lại cue và so lại toàn bộ bảng hình, không kéo giãn video cuối. Chạy direct9.py sync sau ready, kiểm review/sync9.json và observed9.json, sfx-plan.json rồi nghe bản trộn. Ở 30 fps, mỗi khung ứng với 1600 mẫu mix 48 kHz. So f−1, f, f+1 và tốc độ thật. Không coi mốc tự động là bảo đảm tuyệt đối. Không báo đã nghe khi mới kiểm máy.

