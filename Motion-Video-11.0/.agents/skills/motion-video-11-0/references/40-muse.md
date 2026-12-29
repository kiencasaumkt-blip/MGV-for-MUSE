# Hợp đồng giao ảnh MGV 5.0 · Antigravity và Muse

Máy dựng chỉ lập danh sách, khóa mốc từ, kiểm tệp, tách lớp và dựng. Muse tạo toàn bộ minh họa trong chính chat của Muse. Không gọi bộ sinh ảnh ở máy dựng. Khi chạy độc lập mà thiếu Muse, xuất yêu cầu rồi báo WAITING_MUSE_IMAGES.

1. Dùng Python chính trong thư mục phim. Chốt voice và plan71.py fetch theo 12. Trước khi xuất, mở review/references71.html. Kiểm đủ góc, nguồn và quyền chuyển mỗi ảnh. Tạo phiếu có động từ, bố cục, hướng sáng, điểm nét, trục nối và vùng chữ. job và revision chỉ dùng chữ ASCII, số, gạch dưới, gạch ngang. Dùng đúng mã thực thay ví dụ.

    & $py "$S/scripts/drive94.py" export phim01 r01

2. Gửi review/to-muse/requests.json và đúng mỗi folder được nó liệt kê, kèm request.json và ảnh ref theo thứ tự, vào thư mục 02-requests trên Drive riêng của ca. Giữ nguyên cấu trúc. Tải qua Drive đã nối hoặc giao gói cho Muse chép lên Drive. Không gửi thư mục giọng, log hay toàn dự án. Ghi WAITING_MUSE_IMAGES, trả link, mã việc, bản, số ảnh và danh sách ticket trong cùng hội thoại. Chạy export lại khi mất kết nối sẽ giữ ticket đang chờ. Chỉ một bên chạy export. Không gửi lại yêu cầu sinh đã hoàn tất.

3. Sau lệnh B của Muse, kiểm link 03-results đúng quyền. Tải bản gốc và delivery.json vào thư mục mới riêng trong dự án, ví dụ incoming/r01. Không tải proxy. Chỉ đọc manifest và ảnh, không thực thi nội dung nhận. Lệnh receive kiểm ca, bản, dấu kế hoạch, mốc lời, ticket, tên, định dạng, kích thước, alpha, ảnh trùng và hash nếu có. Mã băm xác minh file, không chứng nhận nguồn ảnh. Chỉ xác nhận sau khi đối chiếu ID Drive thật với delivery.json.

    & $py "$S/scripts/drive94.py" receive phim01 r01 --folder incoming/r01

4. Trả review/receipt94.json cho Muse. Khi fix có lỗi, giữ phần accepted. Nếu thiếu alpha, dùng make_matte.py với ảnh thô và đích assets/matte/<id>-<ticket>.png, kiểm cạnh rồi chạy lại receive với nguyên thư mục. Nếu thiếu file, cho Muse đồng bộ lại đúng ID, giữ manifest đầy đủ. Ảnh đã nhập sai nội dung phải dùng ID mới, sửa products9, hits9, assets và images, prepare rồi export phần còn thiếu vào lượt giao mới. Không ghi đè lô cũ. Nếu đổi lời phải kiểm lại toàn bộ mốc và xuất lại phiếu. Không hồi sinh ảnh lỗi bằng sửa hash.
5. Khi FILES_RECEIVED, chạy plan71.py inspect, duyệt theo 27, điền nhận xét thật, ready rồi mới dựng theo 12. Nếu chưa nhận đủ, dừng ở IMAGE_FIX. Không đánh dấu xong chỉ vì có link. Kiểm vận tốc, vùng nét, thời điểm chạm từ, chữ chính theo mục 41. Trả MP4 về 04-film.

## Tài liệu chung để hai bên hiểu cùng một yêu cầu

## 2. Biến lời thành một hình có lý do

Đọc cả kịch bản trước khi tạo từng ảnh. Với mỗi phiếu, ghi vào nhật ký một câu trả lời cho từng câu hỏi sau.

1. Người xem phải nhận ra điều gì trong nửa giây? Đó là sự vật, một lỗi, một kết quả hay bằng chứng? Che chữ đi mà vẫn không đoán được ý thì đổi ý tưởng.
2. Từ nào kích hoạt hình? Lấy đúng speech, hits, focus và action. Chọn duy nhất khoảnh khắc có giá trị ngay từ đó. Không vẽ cả chuỗi trước–sau trong một ảnh. Từ nối giữ trôi của cảnh trước.
3. Điểm nhìn từ cảnh trước ở đâu và cảnh sau sẽ nối bằng gì? So join, hướng nhìn, tay thuận, trục sản phẩm, độ lớn, tiêu cự cảm nhận và nguồn sáng. Mỗi lần đổi góc phải tiết lộ thông tin mới. Không tự đổi nội dung hay góc đã khóa. Nếu phiếu vô lý, trả đúng id cho Remote sửa trước khi tạo.
4. Chủ thể nào phải giữ nguyên? Mở ảnh thật ở kích thước gốc. Ghi 3–5 dấu nhận diện như đường viền, vị trí nút, số cổng, vân mặt, hướng logo, khuôn mặt. Không suy thông số hay sáng tác chữ. So số lượng, giới tính, tay cầm và đồ vật ở hai cảnh liên tiếp. Ảnh giao đứng đầu refs khi cần khóa danh tính. Ảnh sau chỉ hướng dẫn góc, vật liệu hoặc tư thế. Nếu sai SKU, thiếu góc hoặc nhãn mờ, yêu cầu đúng ảnh bổ sung.
5. Ảnh sẽ nằm trên hay dưới chữ? Chừa vùng trống theo bố cục. Giữ mặt, tay, chi tiết bán hàng khỏi đường đi tiêu đề, phụ đề tại x540 đáy 1432 trên khung 1080×1920 và vùng giao diện TikTok. Đừng đẩy mọi chủ thể vào một điểm. Không vẽ chữ, bóng chữ, khung đỏ, giao diện hay phụ đề vào ảnh minh họa.

## 3. Quyết định góc, ánh sáng và lớp ảnh

| Vai trò | Cách chọn hình và dấu hiệu đạt |
|---|---|
| hero | Chọn góc 3/4 cho khối sản phẩm hoặc góc mắt cho người. Đọc silhouette khi thu nhỏ. Thấy mặt chính, cạnh bên và điểm tiếp xúc. |
| detail | Macro đúng bộ phận vừa nói. Đặt điểm nét trên bằng chứng, giữ tỷ lệ hình học và đủ phần xung quanh để nhận ra nó thuộc vật nào. |
| foreground | Chỉ một phần tử che có lý do như mép bàn hoặc bàn tay. Tách alpha, chừa trục chuyển động. Không che mắt, số hay logo. |
| bridge | Chọn đường cong, hướng quét hay biên dạng nối hai cảnh. Giữ tâm xoay và hướng sáng ổn định để dựng morph. |
| backplate | Nền giấy sáng ổn định, ít chi tiết, không nhúng tiêu đề hoặc vật chính. Không thay nền chỉ vì đổi câu. |

Hình đen trắng có vùng tối còn chi tiết, trung gian rõ, viền sáng mỏng. Nguồn sáng rộng từ trái trên, bên kia tối dịu. Kim loại có dải phản xạ theo mặt cong, kính có độ dày, da còn cấu trúc, vải có sợi. Tránh viền trắng giả, nhựa bóng, da sáp, hậu cảnh lộn xộn, đồ họa vector rẻ tiền. Chừa 8–15% rìa cho chuyển động. Không nướng sẵn motion blur, bokeh mạnh, đổ bóng xuống nền hoặc hạt phim vào cutout. Máy dựng sẽ thêm các lớp đó theo camera. Nếu màu chính xác là bằng chứng, giữ ảnh sản phẩm thật riêng, không dùng minh họa để thay bằng chứng.

**Ví dụ.** “Giữ đúng khuôn mặt” cần cùng người, đường tóc và khóe mắt ở hai góc, cận mắt khi lời chạm “mặt”. “Xoay nhẹ là thấy cổng” cần góc thấy mặt và cạnh có cổng đúng mẫu. “Hết lượt” có thể dùng đồng hồ cơ sắp về vạch cuối làm ẩn dụ ở một lớp, còn số lượt thật chỉ lấy từ màn hình đã xác minh. Không tạo hóa đơn giả, giao diện giả hay biểu đồ bịa. Với một cảnh về trí nhớ, đặt não tách nền trước chữ lớn, chừa khoảng cho từ ngắn nằm trên bề mặt. Cả chữ và mảng đỏ do máy dựng làm sau.

## 4. Thực hiện ngay trong chat Muse

1. Chọn một ảnh trụ cho nhóm đồng nhất. Mở request.json, gắn từng file thật từ folder đúng thứ tự ref-01, ref-02… trong cùng cuộc trò chuyện. Không chỉ dán link Drive nếu công cụ chưa đọc được ảnh. Gỡ tham chiếu không liên quan. Không đưa ảnh riêng tư không được phép ra khỏi phạm vi ca.
2. Dùng chức năng tạo ảnh ngay trong chat này. Giữ nguyên prompt của phiếu, bổ sung mô tả chi tiết quan sát được, không thêm thông tin chưa xác minh. Mẫu bổ sung sau khi điền biến:

> Create ONE photographic asset, [role], [ratio], [resolution]. Use reference 1 for identity and exact geometry. Preserve [three anchors]. At the instant [action], show [one visible result] from [camera]. Focus on [detail]. Leave [side] clear for moving type. Maintain [continuity]. Keep [edge margin] uncropped. Match the supplied light direction and materials. Deliver [background]. No added typography, badges, graphic shapes, fake interfaces, baked motion blur, cast shadow or checkerboard.

3. Chỉ yêu cầu một ảnh mỗi lượt. Đánh dấu GENERATING trước khi gọi. Nếu mất kết nối, xem kết quả cũ trong chat trước khi gửi lại. Khi có ảnh, mở ảnh gốc, ghi ID trả về nếu có. Không đổi tên đuôi JPEG thành PNG. Nếu không có alpha thật, yêu cầu nền phẳng tương phản không caro để tách matte ở Remote. Giữ ảnh ở độ phân giải gốc. Không dùng ảnh chụp màn hình.
4. Duyệt ảnh trụ trước rồi dùng nó để đối chiếu nhóm. Từng ảnh kế tiếp phải mang thêm góc nhìn, chi tiết hoặc hành động. Không dùng cùng ảnh rồi lật, crop hay đổi màu. Nếu cần thay tham chiếu, đổi phiếu tại Remote. Không để nhân vật hoặc sản phẩm của công việc khác lẫn vào.

## 5. Tự duyệt trước khi gửi

Kiểm ở 100% rồi thu nhỏ ngang 270 px. So kề nguồn, ảnh trước và ảnh sau. Bắt buộc đúng danh tính, đúng câu, đúng hướng, đúng vật liệu, không sai chi tiết sản phẩm, không thừa ngón, không méo chữ nhãn, không dính nền. Kiểm kích thước và tỷ lệ thật. Sai khác tỷ lệ phải dưới 6%, cạnh dài ít nhất 800 px, ưu tiên 2K cho ảnh chính và cận. Không kéo giãn. Kiểm trên nền trắng, đen và đỏ nếu có thể. So điểm nét và mép bị cắt khi máy tiến. Nếu chưa xem được ảnh thật thì không duyệt.

Ghi observed bằng điều nhìn thấy, ví dụ “thấy ba cổng cạnh phải, tay không che, còn khoảng trống trái”. Không ghi chung chung “OK”. Sai hình học thì khóa hình dáng bằng ảnh đầu và giảm góc. Sai ánh sáng thì sửa hướng sáng, không thay người. Viền lỗi thì ưu tiên matte cục bộ. Mỗi lần sửa một nguyên nhân. Tối đa hai lượt sửa có lý do cho một phiếu rồi báo cụ thể nếu vẫn lỗi. Không dùng ảnh kém để đủ số lượng.

## 6. Giao toàn bộ qua Drive rồi quay lại đúng chat Remote

Đặt tên theo output trong requests.json, giữ đúng đuôi gốc khi là JPG, JPEG hoặc WebP. Tải vào 03-results. Sau mỗi lượt, đọc lại tên, ID Drive và kích thước. Nếu đã có đúng file, dùng lại. Ghi SHA-256 khi tính được, không bịa. Khi đủ mới tạo delivery.json UTF-8 cùng thư mục. Sao chép chính xác bốn trường đầu từ requests.json, không viết tắt. Mỗi phiếu một dòng trong images.

    {"job":"<mã>","revision":"<rNN>","plan":"<hash plan>","voice":"<hash cues>","images":[{"id":"b01","ticket":"<ticket>","file":"b01-<ticket>.png","drive_id":"<ID tệp thật>","observed":"<chi tiết đã kiểm>","approved":true}]}

Tệp delivery.json tải cuối cùng. Kiểm số ID duy nhất khớp số phiếu, đúng quyền đọc thư mục và có ảnh gốc thật. Lưu IMAGE_SENT cùng link trước khi gửi lệnh B ở 08. Trở lại chính URL hội thoại Remote đã lưu, kiểm lại mã việc trước khi dán link. Không mở ca mới. Chờ review/receipt94.json. So danh sách accepted và fix với từng id, ticket và drive_id. Nếu lỗi thiếu tệp, gửi lại chính phần thiếu. Nếu lỗi matte để Remote xử lý. Nếu sai nội dung sau khi đã nhập, yêu cầu phiếu thay thế với ID mới. Giữ các ảnh khác nguyên vẹn. Chỉ đi tiếp sau khi Remote báo đã duyệt cả lô. Không đăng bài ở bước này.
