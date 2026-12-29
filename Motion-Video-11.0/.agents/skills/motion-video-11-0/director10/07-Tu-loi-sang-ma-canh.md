Đọc trước [quy tắc ưu tiên 11.0](../director10/12-11.md).

# Đạo diễn hành động có thể chạy

## Lập lịch
Dùng examples/story99.json làm cấu trúc, thay toàn bộ nội dung. Đọc cues.json sau khi duyệt thoại. cue=[id, chỉ số bắt đầu 0, chữ kể cả dấu câu] lấy theo subtitle_words. hit là frame của từ, f là frame bắt đầu cảnh, thường sớm hơn lead=3. Beat đầu ở 0. Khoảng giữa hai f tối thiểu 19 frame cho vùng nối mặc định. Không làm hai cảnh chồng nhau vì muốn bám hai tiếng rất gần. Dùng một cảnh có hai sự kiện.

Ví dụ cho câu “Vẫn còn lượt mà sao lại không xuất được video?”. Các số dưới là ví dụ trên ảnh khóa, phải đo lại ở ảnh mới. Đo theo sân 1080×1920. Chọn cửa nối trên beat đến.

    {
      "subject":"padlock","cue":["a",2,"lượt"],
      "intent":"Phân biệt còn lượt với có quyền xuất",
      "action":"Tín hiệu tới chốt rồi bật ngược",
      "reject":"Đỉnh âm không trùng điểm chặn hoặc tín hiệu xuyên khóa",
      "title":"BỊ CHẶN?","kicker":"Vẫn còn lượt","anchor":[580,930],
      "size":840,"side":1,"light":"paper","layout":"orbit",
      "move":"push","join":"portal","signal":[90,960,560,960],
      "arrival":["a",6,"không"],"sfx":47,"level":-15,
      "accents10":[{"kind":"recoil","cue":["a",6,"không"],"sfx":31,"db":-18}]
    }

## Từ mô tả đến hình
- signal bắt đầu ở x0,y0 đi đến x1,y1. arrival đặt thời điểm chạm theo tiếng. recoil trùng arrival, tín hiệu lùi tối đa 18% quãng đường trong 5 frame rồi trở lại trong 13 frame. Kiểm vị trí khi camera đã chiếu từng lớp. Nếu cần tín hiệu bị chặn hẳn, viết thêm trạng thái giữ thay vì mô tả suông.
- punch tiến nhẹ bắt đầu 9 frame trước và hãm 15 frame sau từ. Dùng khi phát hiện mang ý nghĩa, tránh bơm theo mọi âm. Không chồng đỉnh lên số đang đọc. Camera thường vẫn chạy liên tục.
- detail đặt vòng đánh dấu trên ảnh với point=[0.4,0.73] theo hộp sau cắt, đi cùng góc xoay của ảnh. Kiểm tâm trước, lúc và sau nhấn. Dùng cho nút hoặc chứng cứ, không tự gán vị trí chung cho mắt, kim, logo.
- reveal cần tail là dòng phụ. Khi tới đúng từ, dòng phụ đi lên và ổn định trong 6 frame. Không nhân đôi phụ đề. Muốn lộ bằng mặt nạ hay animation bộ phận phải viết hàm vẽ tương ứng.
- hand là số frame chuyển động của kim. pivot đo từ trái trên trong hộp ảnh, arm theo rộng. spin quay cả ảnh. track dịch theo dọc. secondary cho một ảnh phụ có id,x,y,w,z,tilt. Khi cần nhiều bộ phận hoặc thể tích, chuyển tuyến không gian thay vì ép phẳng.

## Kiểm trước khi xuất
direct99.py bind gọi stage10.compile_marks rồi ghi marks10 vào film99.json. Kiểm frame thật và tìm nơi đọc trong assets/press99.js và scripts/press99.py. Một trường lạ trong JSON không tự biến thành hiệu ứng. Dùng đoạn thử có và không có trường đó. Nếu hai hình đúng thời điểm giống nhau, xem tọa độ, alpha, thứ tự lớp và điều kiện thời gian. Thử tắt tiêu đề để chắc hành động tự có nghĩa.

Mỗi beat cần hành động bằng mã. Nếu cách nhau quá 120 frame giữa các mốc, phân tách ý hoặc dùng hành động phụ có nguyên nhân. holdReason10 chỉ dành cho bố cục có lý do giữ lâu, ví dụ bảng giá cần đọc ổn định trong khi máy trôi nhẹ. Không điền đại. Ba lần lặp liên tiếp một chuỗi 1–4 kiểu nối sẽ bị chặn. Đổi theo ý nghĩa hoặc ghi motif10 trên beat kết thúc chu kỳ khi có chủ ý như so sánh cùng trục. Không dùng motif để che lặp máy móc. Kiểm cả đoạn chuyển trong 9 frame hai phía, không chỉ khung đại diện.