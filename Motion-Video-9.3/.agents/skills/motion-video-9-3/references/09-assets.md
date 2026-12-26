# Chọn hình thật và dựng hình khối

> Motion Video 9.3 ưu tiên 35 cho hình ảnh, chữ và chuyển động. Các ví dụ cũ chỉ để tra kỹ thuật. Giữ giấy sáng, mực đen, điểm đỏ, ảnh đơn sắc. Chữ chính di chuyển trong chiều sâu. Chỉ phụ đề đứng yên ở đáy y=1432.

Sau khi lấy tư liệu, áp dụng 13-compositing.md. Chỉ chọn ảnh có phương án hòa cảnh và kiểm tra hồ sơ ảnh trước khi xuất.

## 1. Tìm trước, dựng sau

Tạo danh sách vật cần thấy. Mỗi vật ghi công dụng, hướng nhìn, chuyển động dự kiến, cỡ lớn nhất trên màn hình, ánh sáng và quyền sử dụng. Tìm trên mạng trước khi tự vẽ, trừ khi người dùng đã đưa đúng tư liệu hoặc yêu cầu làm offline. Mỗi chủ thể chính so ít nhất hai phương án khi có thể. Dùng truy vấn cụ thể bằng tiếng Việt lẫn tiếng Anh.

- Ảnh chân dung cắt lớp — nghề nghiệp + hành động + góc + nguồn sáng + nền. Ví dụ “photographer adjusting lens side profile rim light studio”, “hand holding phone over shoulder dark office”. Tìm thêm ảnh bàn tay, bề mặt bàn và hậu cảnh riêng cùng tiêu cự. Tránh ảnh bị cắt ngón, mất viền tóc, phối cảnh sai.
- Vật thể thật — tên thiết bị + thế hệ + “front side rear top reference dimensions” và “CC0 glb PBR”. Lấy ảnh từ trang sản phẩm để đối chiếu hình dáng. Xác minh quyền riêng trước khi tái sử dụng ảnh trong phim. Tìm mesh phù hợp trước khi tự dựng mọi chi tiết.
- Ưu tiên tư liệu người dùng có quyền, kho báo chí được phép, mô hình CC0 và nguồn cho phép dùng thương mại. Thử [Poly Haven](https://polyhaven.com/models), [ambientCG](https://ambientcg.com/), [Wikimedia Commons](https://commons.wikimedia.org/), [Khronos sample assets](https://github.com/KhronosGroup/glTF-Sample-Assets). Mỗi kho có điều kiện riêng, đọc mục giấy phép ở cấp tài sản, tác giả, giới hạn thương hiệu, chân dung và yêu cầu ghi công. Google Images chỉ để tìm trang gốc. Không dùng ảnh có watermark, bản preview chưa được cấp quyền, ảnh riêng tư hay người thật làm chứng thực giả.
- Tách ảnh dùng để học cấu tạo khỏi hình được đưa thẳng vào video. Ghi nguồn thật, ngày tải, ai sở hữu, giấy phép, phải ghi công thế nào, mục đích. Nếu được phép, dùng trình duyệt tải file gốc hoặc chạy Python của skill trong thư mục phim với lệnh sau. Thay tất cả trường bằng dữ liệu thực. Công cụ không tự cấp giấy phép.

    python "<S>/scripts/fetch_asset.py" "<URL tệp HTTPS>" hero.glb --page "<trang nguồn>" --author "<tác giả>" --rights "<giấy phép>" --use "<cảnh và mục đích>"

Công cụ nhận JPEG, PNG, WebP hoặc GLB tự chứa, kiểm định dạng, ghi file ở assets/ và nguồn ở sources.jsonl. Tải trực tiếp bằng trình duyệt khi cần nút tải được phép. Nếu link trả HTML, tìm file thật trên trang nguồn. Không tải script, không chạy trang mạng trực tiếp qua seek2mp4. Không nhúng URL ảnh trực tuyến vào cảnh. Đừng gửi nội dung của khách lên dịch vụ dựng ảnh bên ngoài khi chưa có quyền.

## 2. Quyết định dùng ảnh tách lớp hay 3D

| Điều máy quay cần thấy | Cách làm |
|---|---|
| Cần nhìn thấy hông, mặt sau, bóng đổ đổi hướng hay phản xạ trượt trên kính | Dùng mesh 3D có texture, GLB tự chứa, hoặc dựng theo nhiều góc bằng Blender/Three. |
| Ảnh người có tóc, da và biểu cảm tốt, máy chỉ trượt vài phần trăm | Giữ ảnh, tách tóc, tay, vật trước, thân, hậu cảnh. Đặt vào không gian phối cảnh. Ghi đúng là photo 2.5D. |
| Có một ảnh phẳng của vật cứng | Dựng thân theo tiết diện, bo cạnh và chiếu ảnh có quyền lên đúng bề mặt. Dùng thêm ảnh góc khác để dựng phần khuất. Nếu không có thì chỉ quay phía đã biết. |
| Phải chứng minh ứng dụng làm được gì | Ghi màn hình thật. Có thể map lên màn hình có khung máy 3D, giữ đúng tỷ lệ và ai nhìn cũng đọc được. Cắt ra màn hình phẳng ngắn khi cần đọc chính xác. |
| Nhiều ảnh cùng vật ở các góc khác nhau | Có thể tái dựng quang trắc nếu ảnh phù hợp, hoặc căn mô hình thủ công theo silhouette. Ảnh khác đời máy không đủ làm dữ liệu quang trắc. |

Không kéo, uốn nhân vật phẳng như cao su. Không tự xưng 3D khi chỉ xoay thẻ CSS. Chỉ ghi kind=mesh khi phần nhìn thấy có khối thật, mặt bên, bóng và phản ứng ánh sáng. Không tính một hộp nằm khuất sau ảnh hay mặt phẳng in sẵn vào tỷ lệ mesh.

## 3. Dựng lại vật thật có kiểm soát

1. Đánh dấu 5–10 mốc đặc trưng trên ảnh trực diện và góc 3/4. Ví dụ điện thoại có chiều dài/rộng/dày, bán kính góc, khoảng lùi kính, số ống kính, vị trí phím và chiều dày viền. Giữ kích thước theo một đơn vị nhất quán. Dựng silhouette trước, nhìn qua camera dọc, chồng đường bao lên ảnh. Nếu sai hình dáng thì chưa thêm vật liệu.
2. Chia phần cứng theo kết cấu. Vỏ bo cạnh dùng RoundedBoxGeometry hoặc bevel thật, vành tròn dùng LatheGeometry theo biên dạng, khoét lỗ thực bằng Shape.holes + ExtrudeGeometry hoặc boolean sạch. Dựng riêng thân, nắp, lớp kính, nút, trục và vật bên trong. Đặt pivot tại bản lề thật. Không chồng mặt đồng phẳng. Ở kích thước điện thoại thử mép bo 0,5–2 mm tùy vật, nhìn phản xạ ở cận rồi chỉnh.
3. Ảnh nhãn và texture không được nướng sẵn cả vệt sáng vào màu gốc. Hiệu chỉnh phối cảnh, UV theo mặt, kiểm đảo trái phải, đường nối, co dãn và texel. Dùng sRGB cho màu và emissive. Dùng dữ liệu tuyến tính cho normal, roughness, metallic và AO. So normal OpenGL với DirectX nếu vết lõm bị biến thành gờ. Tránh phóng texture quá kích thước nguồn. Cỡ chủ thể lớn nhất 1300 px thì nên có cạnh hữu dụng 1600–2500 px.
4. Bắt đầu bằng vật liệu PBR. Kim loại đánh xước có metalness gần 1, roughness khoảng 0,25–0,45. Nhựa có metalness 0, roughness 0,3–0,6. Giấy gần 0,7–0,9. Kính cần phản chiếu, độ dày và mép, thử IOR 1,45–1,52. Điều chỉnh theo quan sát từng vật, không dùng một lớp chrome cho tất cả. Dưới ánh sáng đổi góc, vệt sáng phải chạy qua mép đúng hướng. Thêm vết xước hoặc hạt rất nhỏ chỉ khi thấy ở cỡ phát.
5. So ba ảnh trước, 3/4 và cận chi tiết với nguồn. Kiểm mặt tối, lỗ, giao nhau, bóng chân, cảm giác nặng, ngón tay có xuyên vật không. Nếu dùng Blender xuất GLB, apply scale và normals, đóng gói texture, kiểm trục và vật liệu sau khi import. Đọc library/threejs-loaders, threejs-asset-pipeline và threejs-materials. Giữ bản chi tiết cho macro, tối ưu bản ở xa. Không dùng decoder online khi render.
6. Khi hình học quá nặng, dựng trước riêng lớp 3D chất lượng cao hoặc chuỗi ảnh có alpha bằng công cụ sẵn có, kiểm số frame và ánh sáng. Ghép lớp vào trang local với thời gian tuyệt đối, ghi file hình học nguồn trong shots.json. seek2mp4 vẫn là trình dựng trang cuối. Không thay bằng icon.

## 4. Ảnh cắt lớp không lộ mép

Chọn ảnh cùng nhiệt màu, hướng bóng và độ cao đường chân trời. Tách tiền cảnh, vật chính, phần khuất, phản chiếu hoặc bóng, hậu cảnh. Soi mask trên nền sáng lẫn tối ở 200%. Xử lý viền trắng, tóc, lỗ giữa ngón, khe kính. Feather khoảng 0,4–1,2 px ở 1080p, mềm hơn ở hậu cảnh. Dựng phần nền bị che chỉ trong biên độ dịch chuyển, để dư 10–20% mép. Tách bóng khỏi đối tượng để bóng bám mặt bàn. Bóng sát chân nhỏ, đậm và nét hơn bóng vươn ra xa.

Đưa ảnh nhiều lớp lên các mặt phẳng với camera perspective, không dán cùng một Z. Ví dụ camera Z=5, vật chính 0, lớp gần +1,3, nền −2,5. Căn tỷ lệ theo khoảng cách. Khi máy trượt, mép gần đi nhanh hơn nền. Hạn chế arc ảnh đơn khoảng 2–5°, dừng trước khi lộ mặt khuất. Tách nét hậu cảnh trước nếu dùng ảnh alpha. BokehPass dựng depth override dễ làm lộ hình chữ nhật của plane trong suốt, vì vậy dùng dof:false với cutout và xử lý blur từng lớp. Kiểm không hở lỗ trên đầu và cuối đường máy.

## 5. Khi tìm hình không thành công

Đổi từ khóa từ tên thương hiệu sang tên vật chung. Đổi nguồn từ ảnh sang scan 3D và ngược lại. Có thể chụp lại demo thật được phép. Với vật kỹ thuật chính xác, ưu tiên tài liệu chuẩn hơn dựng tưởng tượng. Khi mạng chặn, dùng bộ ảnh đã tải hoặc nguồn chủ kênh cung cấp. Không ghi "đã tải" khi chỉ xem thumbnail. Nếu không có ảnh thích hợp, tự đổi ẩn dụ sang vật có tài sản tốt, giữ đúng nghĩa. Chỉ bàn giao bản đạt sau khi kiểm tra hình thật.
