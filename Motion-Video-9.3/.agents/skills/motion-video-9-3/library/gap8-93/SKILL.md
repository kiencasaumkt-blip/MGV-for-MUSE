---
name: gap8-93
description: "Đọc tiếng Việt giọng nam Gấp 8 cho video bán hàng, diễn gấp, kiểm từng điểm nhấn và phối tiếng."
---

Đọc [39](../../references/39-gap8.md) rồi [37](../../references/37-giong-khop-loi.md). Dùng scripts/voice.py trong skill chính. Kiểm máy bằng --setup. Model VoxCPM2 cục bộ dùng assets/Gap8.wav làm mốc âm sắc. Chia câu theo hơi trước khi chỉnh tốc độ. Chỉ nhấn một cụm ở mỗi take, kiểm từ nghi ngờ bằng tai. Khóa voice.wav, cues.json rồi dựng hình. Cuối quy trình kiểm review/master93.json cùng đỉnh AAC. Không chuyển máy đọc.
