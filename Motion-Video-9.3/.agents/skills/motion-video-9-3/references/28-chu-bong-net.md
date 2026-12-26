# 7.1 · Chọn chữ theo giọng hình, bóng rộng và lấy nét

> Về mỹ thuật, ưu tiên [35 · Chuyển động, phối chữ, bóng và vùng nét](35-motion-va-khau-do.md). Kiểm cả review/travel81.json trước khi xuất.

Đọc 24 cho chuyển động và 21 cho phụ đề. Ở đây chỉ thay đổi lớp tiêu đề và ảnh. Không dùng cùng hiệu ứng trên phụ đề. Giữ một dòng, một font và một cỡ suốt phim, không gắn vào rig máy.

## Bộ chữ cho lớp type

Chọn face trong paper7.json. Có thể mở bản xem thử minh họa cũ nếu có để đổi phông và so cùng chuỗi ảnh. Các file ở fonts trong project, không phụ thuộc Google Fonts khi render.

| face | Kiểu chữ | Dùng khi |
|---|---|---|
| poppins | Poppins ExtraBold / Bold | Tiêu đề lớn và cụm chính, đọc 33 trước khi đặt chữ |
| viet | Be Vietnam Pro ExtraBold | Một động từ mạnh, chữ nhiều dấu, câu hỏi đầu |
| serif | Lora Italic | Dẫn lời có cảm xúc trước dòng chính nặng |
| narrow | Oswald | Dòng dọc cao, tiêu đề hẹp, từ lướt cận |
| space | Space Grotesk | Số liệu, đối chiếu kỹ thuật, tên tính năng |
| manrope | Manrope | Dẫn rõ, trung tính, cân lại sau nhịp nhanh |
| barlow | Barlow Condensed | Chữ to tràn khung, môi trường hình hẹp |
| editorial | Newsreader Italic | Một cụm chuyển giọng hoặc kết luận ngắn |

Dùng một cặp chính mỗi đoạn và một kiểu phụ nếu có lý do. Đừng đổi phông theo từng từ. Đề tài công nghệ thử space cho số và viet cho động từ. Câu chuyện thử serif dẫn vào viet. Cảnh báo thử narrow cho từ lướt và manrope cho lời giải. Tạo độ đa dạng bằng tương phản tỷ lệ và chất nét, giữ nhất quán theo vai trò. Kiểm từng dấu trên dòng có Ắ, Ễ, Ộ, Ứ và các dấu kép ở cỡ điện thoại. Dùng weight trong khoảng phông hỗ trợ. Để mặc định nếu không chắc.

## Bóng không dính viền

Đen trên giấy có lớp tiếp xúc 3 px, lớp tách 21 px và lớp rộng 51 px. Trắng trên ảnh dùng 4, 28 và 63 px. Bóng rơi xuống theo hướng sáng của hình. Không vẽ nhiều đường viền đen. Khi tiêu đề rất nhỏ hoặc vệt lướt đã có đủ tương phản, dùng style flat. Nếu chữ đã rõ mà bóng che mắt, giảm alpha bóng xa trước khi đổi hướng. Không đặt bóng lên bản chữ lặp trong vệt chuyển động. Duyệt lúc dừng và lúc lướt.

## Làm mờ theo nguyên nhân

- Xóa phông theo khoảng cách từ z đến focus. Lớp ảnh xa tiêu điểm được làm mềm mạnh hơn, lớp nét vẫn giữ nguyên chi tiết khi dừng. Mặc định ảnh có blurGain 1,30, tiêu đề 1,24. Độ mờ theo vận tốc tự rút khi giảm tốc. Giới hạn tổng cho ảnh 42 px và chữ 35 px ở 1080×1920. Đây là trần hiệu ứng cho lúc lướt sát máy.
- Chuyển nét gợi ý. Từ frame 0–9 để chi tiết gần nét, hậu cảnh mờ. Từ 10–20 kéo focus sang ảnh giữa. Đến nhịp động từ cho mặt người và chữ chính gần cùng mặt phẳng. Giữ 12–24 frame đủ đọc. Chỉ sau đó cho vật gần lao qua, tăng blur và để lộ ảnh mới. Khi kết thúc chuyển cảnh, keyframe phải đặt blur về 0, không để kế thừa nhòe. Hãy đặt mốc theo âm thật thay vì sao chép số.
- Với vật đang chuyển động dùng velocityBlur từ 0 đến 1. Với bằng chứng gốc cần tĩnh dùng dof=0, velocityBlur=0, blur=0 và camera=false. Nếu chỉ muốn mờ phông, tách vật thể rõ khỏi phông thay vì áp bộ lọc trên cả ảnh. Không làm mờ số, nhãn thật, mắt người ở mốc cần đọc hay chữ máy đánh. Tránh chồng nhiều lớp lặp với subframes nếu thấy viền đôi.
- Mở bản đang chạy, dừng trước, giữa, sau đổi nét. Có ít nhất một điểm bám mắt rõ ngoài vài frame che chuyển cảnh. Nếu ảnh nhòe vì thiếu độ phân giải, lấy lại ảnh, không bù bằng làm mờ sâu hơn.
