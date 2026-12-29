---
name: mgv-remote-setup
description: Cài đầy đủ Motion Video 11.0 trên máy dựng qua Antigravity Remote và xác nhận sẵn sàng.
---

# Thiết lập Antigravity Remote Web
1. Mở https://antigravity.google.com/remote, chọn dự án đám mây Remote Agents và Neon Medium. Lưu URL dự án và hội thoại riêng. Không yêu cầu kết nối laptop. Thiếu đăng nhập hoặc quyền Remote Agents thì báo BLOCKED_REMOTE.
2. Trong terminal của Remote Agent, lấy git clone --branch v5.0 --depth 1 https://github.com/kiencasaumkt-blip/MGV-for-MUSE.git MGV5, đối chiếu git -C MGV5 rev-parse HEAD với SHA phiên bản Muse. Vào MGV5 và theo WEB.md. Dùng bản đã có nếu khớp.
3. Kiểm scripts/remote5.py, 245 SFX và biên nhận runtime. Nếu chỉ cài thì chưa tạo ảnh hay giọng. Trước ca đầu, kiểm tra giọng thật, FFmpeg, Chromium, font, Drive và băng thông. Thiếu model ghi BLOCKED_VOICE, thiếu phương tiện chuyển ảnh ghi BLOCKED_TRANSFER, không âm thầm chuyển engine.
4. Chọn S trong Motion-Video-11.0. Đọc MGV5.md, SKILL.md và director10/11-GPU-101.md. Chỉ Muse tạo ảnh. Hai lệnh A và B vào cùng phiên Remote, giữ thư mục công việc ngoài repo và phục hồi cache khi có bằng chứng khớp.
