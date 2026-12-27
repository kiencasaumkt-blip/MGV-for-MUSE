---
name: mgv-workflow-tong-auto-run
description: "Điểm vào của MGV khi chủ kênh yêu cầu chạy video Muse AI hoặc tiếp tục ca. Tự điều phối B1 đến B7, mặc định đăng trực tiếp cho lệnh chạy trọn ca."
---

# Điều phối một ca từ đầu đến cuối

Đọc 00_van-hanh-lien-mach trước. Chốt số lượng, phạm vi (viết / lưu Drive / công khai ngay / hẹn giờ cụ thể), @kênh, giờ Việt Nam và yêu cầu riêng. Kiểm tra phạm vi trước mỗi bước và khi nối lại. Chỉ cài phần còn thiếu theo 01–04. Ca chỉ viết có thể dùng dữ liệu sẵn có trong workspace, không mở dự án dựng hay Studio. Không mở lại ca đã xong khi nhận cùng lệnh bị phát lại.

## Một ca, một người ghi

1. Trong thư mục ngày, dùng một tệp trạng thái nhỏ `mgv-<kênh>-<mã_ca>.md` cho cả lô. Dùng ID yêu cầu của Muse nếu có, nếu không lấy ngày giờ đến giây và lưu mã ở lần nhận đầu tiên. Lệnh “tiếp tục” tìm ca đang dở của đúng kênh, kể cả hôm trước. Dùng ID tệp, ngày, số lượng và phạm vi đã lưu. Không dựa riêng vào tên. Nếu mất liên kết, dò lịch sử, tệp ngày và Studio trước khi tạo mới. Chỉ một phiên Muse xử lý một kênh tại một thời điểm. Khi thấy phiên khác đang xử lý, nối theo dõi, không nhận đăng song song.
2. Tạo đúng N mã việc, mỗi mã là mã ca nối số thứ tự hai chữ số. Ghi trạng thái trước bước có tác động và đọc lại sau khi lưu. Nếu không thể lưu và đọc lại trạng thái bền vững, dừng trước khi gửi công khai. Tệp ca giữ các trường dưới đây, ghi đè đúng mục của việc, không lưu bí mật. Tệp này không gửi lên TikTok.

    Ca / ID yêu cầu / ngày / kênh / phạm vi / số lượng / thư mục Drive
    Mã việc / trạng thái / bước tiếp / số lần sửa / lỗi / giờ cập nhật
    Chủ đề / góc / URL nguồn / gói / giá và phiên bản / lời sạch / caption
    MGV / commit / phiên bản dựng / workspace S / trạng thái font
    Hội thoại dựng / bản rNN / ID MP4 Drive / SHA-256 / kết quả QC
    Âm TikTok / ID / nhóm nhạc / độ phổ biến và giờ đo / điểm bắt đầu / mức gốc và nhạc / bản nháp / trạng thái nhạc
    Ý định đăng lúc / trạng thái Studio / post ID / URL / giờ hẹn / đã ghi lịch sử

3. Chạy lần lượt. Trong lúc chờ render, soạn caption, chọn bìa và chuẩn bị đề tài khác nếu còn suất. Trước mỗi bước dùng lại dữ liệu đã kiểm tra, không viết lại hay render lại chỉ vì nối phiên. Việc hỏng riêng có thể để lại và xử lý việc khác. Nếu lỗi chung của tài khoản, tiếp tục phần có thể làm nhưng ngừng mọi lần gửi công khai trên kênh đó.

## Bước kế tiếp theo trạng thái đã lưu

| Trạng thái | Việc làm |
|---|---|
| NEW | B1–B2 theo 06. Giữ chủ đề mới, nguồn và gói, lưu RESEARCHED. |
| RESEARCHED | B3 theo 07, kiểm tra lời, nếu chỉ viết thì lưu WRITTEN và trả lời. Các ca khác lưu SCRIPTED. |
| SCRIPTED | Đọc toàn bộ 11, tạo Drive riêng. Ghi ID hội thoại, gửi lệnh A ở 08 và chờ WAITING_MUSE_IMAGES. |
| WAITING_MUSE_IMAGES | Lấy requests.json cùng refs của ca. Xác minh phiếu rồi ghi GENERATING. |
| GENERATING | Theo 11, tạo ảnh trong chính chat Muse, kiểm ảnh và upload đủ. Tiếp tục đúng phiếu chưa xong. |
| IMAGE_SENT | Lưu link và đối soát tin B ở Remote. Nếu chưa gửi thì gửi đúng một lần. Đọc receipt94.json. |
| IMAGE_FIX | Sửa riêng ID bị từ chối rồi gửi lại thông tin cùng hội thoại. Không mở ca khác. |
| FILES_RECEIVED | Kiểm danh sách và kết quả duyệt ảnh của máy dựng. Chỉ chuyển RENDERING sau khi đủ ảnh và ready. |
| RENDERING | Đọc hội thoại cũ, lấy kết quả theo đúng mã việc. Không gửi lại lệnh A hoặc tạo lại ảnh. Khi đã có đúng MP4 và báo cáo của mã việc, lưu RENDERED. Nếu chưa rõ, chỉ kiểm tra trạng thái, không tạo lệnh dựng thứ hai. |
| RENDERED | B5 theo 08. Chỉ sau kiểm tra và lưu đúng tệp mới ghi READY. |
| READY | Chỉ dựng thì ghi SAVED và trả Drive. Ca đăng chuyển B6 theo 09 sau khi đối chiếu lại phạm vi và kênh. |
| MUSIC_PENDING / MUSIC_READY | Tiếp tục đúng bản nháp ở 09 và 10. Đối chiếu MP4, kênh, đoạn nhạc và phạm vi, không tải trùng. |
| SUBMITTING / UNKNOWN / PROCESSING / SCHEDULED | Chỉ đối soát Studio theo 09. Không nhấn Đăng lần nữa. |
| PUBLISHED | B7, ghi nhật ký nếu thiếu, trả link rồi ghi DONE. |
| BLOCKED | Đọc lý do và bước trước. Chỉ quay về bước lỗi khi điều kiện đã đổi. Có dấu vết gửi bài thì luôn đối soát 09 trước. |
| WRITTEN / SAVED / DONE | Dùng lại kết quả, không phát sinh lần đăng mới. Nếu chỉ viết nhưng bản cũ lưu SCRIPTED thì chốt WRITTEN. |

Nếu việc ở trạng thái từ SUBMITTING trở đi, ưu tiên đối soát trước cài đặt, tìm tin hoặc dựng. Một yêu cầu mới cho N bài không được tự cộng thêm bài bù sau lỗi. Kết thúc lô bằng một báo cáo ghi số đã xác minh, đã hẹn, chỉ lưu, chờ xử lý, lỗi và link tương ứng. Không hứa theo dõi nền nếu môi trường không hỗ trợ.
