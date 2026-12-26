# 8.1 · Ánh sáng phải giải thích khối và dẫn mắt

> Về mỹ thuật, ưu tiên [35 · Chuyển động, phối chữ, bóng và vùng nét](35-motion-va-khau-do.md). Kiểm cả review/travel81.json trước khi xuất.

## Quyết định trước khi tải hình

Ở mỗi beat, ghi cụ thể vào composition, continuity và focus trong plan71.json. Ghi cả vật liệu, điểm sáng đầu tiên, hướng đèn, vùng giữ đen có chi tiết, chỗ đặt chữ, mặt nhận bóng và điều không được sửa. Ví dụ “Vành kính có vệt phản xạ từ cao bên trái. Giữ lỗ kính sâu, vòng lấy nét có vân, đọc rõ con số đã xác thực. Để phía trên trống cho dấu Ế. Chân kính tách khỏi mảng đỏ, không bóng đen quanh toàn bộ viền”. Nếu không trả lời được nhìn đâu trước, bỏ bớt nguồn sáng và chữ phụ.

Học mẫu video 1 về bố cục, nhịp và lớp che theo 22, 30, 31. Giữ giấy sáng, đen trắng và đỏ. Chọn một điểm sáng cục bộ trên vật. Nền giấy vẫn sáng rộng nhưng không cạnh tranh bằng vân sắc hoặc phản quang. Tắt chữ để kiểm. Nếu chỉ thấy đĩa đỏ, sửa độ sáng và kích thước vật trước. Nếu trên ảnh sản phẩm đã có vệt sáng bên phải thì đổi cả hướng đèn trong cảnh, hoặc chọn ảnh hợp hướng. Không lật chữ, mặt đồng hồ hoặc logo chỉ để đổi hướng sáng.

## Chọn ảnh theo ánh sáng

- Tìm ảnh chụp có hướng sáng rõ, thấy được mép ngoài và chất liệu ngay cả khi thu nhỏ. Đồ kim loại cần dải chuyển sắc và vệt phản chiếu mềm trên bề mặt. Tìm cả góc ba phần tư và cận chi tiết từ đúng phiên bản. Với người, mắt phải có điểm sáng nhỏ và da phải có chuyển sắc. Tránh ảnh xóa nền đã mất tóc, viền trắng hoặc lóe cháy.
- Kiểm bằng vùng thật sau khi trừ alpha, không lấy số pixel của cả tấm làm kích thước vật. Đối chiếu ảnh gốc với tình huống thật và giấy phép. Nếu ảnh bị mất vân, không bịa nhãn hay dấu khắc. Tìm nguồn mới, xin tư liệu riêng khi thực sự cần, hoặc chuyển sang góc có đủ chi tiết.
- Đưa đúng tham chiếu vào Nano Banana 3 theo 27. Lệnh mới hướng dẫn softbox lệch trên trái, giảm sáng đối diện, tách mép sau, giữ chi tiết đen và trắng. Trong composition hãy mô tả chất liệu và tiêu điểm thực, yêu cầu một vật sắc trên nền alpha, không đổ bóng sàn vào ảnh. Với ảnh đã dựng hoàn chỉnh, hạ lightGain8 thay vì cộng thêm một bộ đèn mạnh. Tuyệt đối không đưa bằng chứng, bảng giá và ảnh so sánh qua bước tái tạo làm lệch sự thật.

## Hai cách dựng trong cùng phim

**Ảnh tách lớp.** Dùng motion7.mjs bản 8.1. Module nạp relight8.mjs. Thêm lighting8 ở gốc paper7.json và material8 ở từng lớp kind=image. Ví dụ trường cần ghép vào kế hoạch thật:

    "lighting8": {"key":[0.27,0.32],"gain":1.0,"requireGPU":true}

    {"id":"lens","kind":"image","order":10,"src":"assets/nb3/lens.png",
     "material8":"glass","lightGain8":0.95,"shadow":true,
     "w":770,"h":1368,"at":176,"out":326,
     "keys":[{"f":176,"x":650,"y":950,"z":-110,"opacity":0},
             {"f":200,"x":540,"y":875,"z":0,"opacity":1,"ease":"out"},
             {"f":307,"x":532,"y":862,"z":28},
             {"f":325,"x":435,"y":792,"z":108,"opacity":0,"blur":6}]}

Thay id, thời gian, src, w, h. key dùng tọa độ 0–1 theo toàn bộ ảnh, kể cả biên trong suốt. [0,0] trên trái. Dùng key8 cho từng ảnh nếu điểm quan tâm khác đi, giữ cùng phía với đèn chính. gain hoặc lightGain8 trong 0–1,35. requireGPU=true yêu cầu có WebGL2. Trình duyệt có thể dùng dựng bằng phần mềm, do đó không suy ra GPU vật lý chỉ từ cờ. Thiếu WebGL2 ở chế độ mặc định thì dùng CSS nhẹ và báo css-fallback trong lighting8.json. Không tự thêm ray tracing, tải HDRI hay nâng cấu hình máy. Nếu cần đúng shader, khắc phục hỗ trợ WebGL2 rồi chạy lại. Dùng một lần bake lúc nạp cho mỗi tổ hợp ảnh, vật liệu và ánh sáng trong mỗi worker. Không chạy lại bộ lọc từng frame, không ghi đè ảnh gốc.

| material8 | Vùng cần giữ | Cách chọn |
| --- | --- | --- |
| glass | Phản chiếu cong, vân và vùng sâu | Ống kính, kính phủ. Khởi đầu 0,85–1,0. Giảm nếu đen bị bạc hoặc bóng che nhãn. |
| metal | Dải sáng hẹp và cạnh phản quang | Vành kim loại, sản phẩm đánh xước. Không dùng cho áo, da, giấy. |
| portrait | Mắt, chân tóc và vùng má chuyển mượt | Người thật, ảnh mắt. Giảm xuống 0,55–0,8 khi ảnh gốc đã có đèn mạnh. Không bóng nhựa hoặc làm mịn da. |
| fabric | Các nếp gấp và kết cấu mềm | Quần áo. Hạ gain trước khi tăng độ nét nếu dệt vải nổi hạt. |
| paper | Bề mặt khuếch tán, có rãnh mờ | Mô hình thạch cao, giấy, đá sáng. Giữ vùng đỉnh dưới ngưỡng cháy. |
| matte | Thông tin hình dạng, phản chiếu vừa phải | Đồ vật tổng hợp. Đây là dự phòng khi chưa chọn chất liệu. |
| proof | Toàn bộ pixel bằng chứng | Đặt thêm proof8=true, camera=false, dof=0, velocityBlur=0, shadow=false và không dùng mono. Đặt chuyển động ở lớp khác. |

Shader dùng độ sáng và alpha của ảnh, tăng tương phản chi tiết có giới hạn, làm sáng có hướng, tách mép theo alpha và giới hạn vệt bóng theo chất liệu. Không biết mặt khuất hay véc-tơ pháp tuyến thật. Với cú quay làm lộ mặt mới, thay bằng mesh có chiều sâu. Không dùng lớp ảnh bị biến dạng làm mô hình.

**Mesh thật.** Dùng studio8.mjs trong module 3D của dự án. Xem ví dụ examples/mesh-light8.mjs. Có một key chiếu xiên, nguồn bù bán cầu, rim và môi trường phòng lọc PMREM dựng một lần, tối đa một shadow map 1024. Dùng MeshStandardMaterial và môi trường cho kim loại. Đặt bán kính đúng kích thước cụm vật và tâm giữa mô hình. Đặt castShadow trên vật cần đổ bóng và receiveShadow trên mặt nhận. Chỉ dùng staticMesh=true khi vật, đèn và bóng không đổi. Đối với mesh chuyển động dùng mặc định. Thu hồi rig sau khi kết thúc toàn cảnh. Không gọi dispose giữa hai lần seek.

- Vật kim loại đánh xước thử metalness 0,85–1 và roughness 0,25–0,45. Nhựa sơn dùng metalness 0 và roughness 0,3–0,6. Vải, giấy trên 0,65. Kính ống kính ưu tiên phản chiếu môi trường và lớp trong tối, không bật truyền sáng nặng cho chi tiết rất nhỏ. Không dùng cùng thông số cho các phần khác chất liệu.
- Dùng texture màu ở sRGB, roughness, normal, AO là dữ liệu tuyến tính. Chỉ chuyển đổi màu đầu ra một lần. Căn shadow camera theo vật trước khi tăng map. Bóng bị tách chân thì kiểm normalBias, tỷ lệ thế giới và mặt nhận. Đừng chồng hai bóng sàn trên cùng vật.
- Đặt đèn tĩnh theo không gian. Dùng chuyển động chậm của vật và máy làm phản chiếu thay đổi. Không quét vệt sáng trắng qua chữ hay mặt người. Máy khóa vẫn có lớp khác tiếp tục đi theo 31. Với rig lớn hoặc mesh có sẵn môi trường, giữ một bộ đèn duy nhất và so trước/sau.

Đọc [MeshStandardMaterial](https://threejs.org/docs/pages/MeshStandardMaterial.html), [RoomEnvironment](https://threejs.org/docs/pages/RoomEnvironment.html) và [PMREMGenerator](https://threejs.org/docs/pages/PMREMGenerator.html). Các skill cục bộ threejs-lighting, threejs-shaders, threejs-materials, threejs-postprocessing lấy từ [cloudai-x/threejs-skills](https://github.com/cloudai-x/threejs-skills/tree/9dd1234d3a3bbc23be6d0d46bce63c2962b940c6). Xem library/sources-8.json và LICENSE từng thư mục.
