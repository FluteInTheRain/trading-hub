---
name: hub-sync
description: Use after finishing a milestone or learning something worth keeping in the Trading System Platform, or when the user says "cập nhật hub" / "ghi nhật ký" - updates trading-hub roadmap, repo map and journal, then commits (and pushes only on request).
---

# Hub Sync

Giữ `trading-hub` (`~/Downloads/trading/trading-hub/`) khớp với thực tế các repo code.

## Các bước

1. Xác định đã xong gì từ commit/test thật của repo code (`git -C <repo> log`, kết quả test). Không ghi điều chưa xảy ra.
2. Tiến độ nằm ở **GitHub Project "Trading Platform"** (https://github.com/users/FluteInTheRain/projects/1), không ghi trạng thái trong `roadmap.md`. Cập nhật bằng `gh project item-*` / đóng issue ở repo tương ứng, với token cá nhân. Trường: `Status` (Todo/In Progress/Done), `Project` (P1..P6, Hub), `Stage` (M0..M5), `ADR`. `roadmap.md` chỉ sửa khi **thứ tự hoặc phụ thuộc** đổi (và ghi ADR).
3. `README.md`: cập nhật cột "Trạng thái" trong bản đồ repo nếu đổi.
4. `journal/YYYY-MM-DD-chu-de.md` (ngắn, dễ đọc): Vấn đề → Cách giải → Kết quả. Số đo (benchmark, độ phủ test) chỉ ghi khi đã đo; chưa đo thì ghi "chưa có số đo". Hub là **public**: không ghi thông tin công ty hay bí mật.
5. Có quyết định mới có phương án thay thế: dùng skill `adr`, không viết trong journal.
6. Đổi hợp đồng dữ liệu: cập nhật `contracts/` trước, rồi nhắc repo bị ảnh hưởng.
7. Commit trong hub với danh tính cá nhân (kiểm `git config user.email` ra `khangnl2000@gmail.com`), message dạng `docs: ...`. **Chỉ push khi Khang yêu cầu**; push theo cách ghi trong skill `new-repo`.
8. Báo một dòng đã cập nhật những file nào.
