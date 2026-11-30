---
name: adr
description: Use when a technical or design decision with real alternatives has just been made or proposed in the Trading System Platform (data structure, price representation, broker choice, API style, repo layout), or when the user says "ghi ADR" / "lưu quyết định" - writes a numbered ADR into trading-hub/adr.
---

# ADR

Ghi quyết định vào `trading-hub/adr/` (đường dẫn tuyệt đối khi repo hiện tại không phải hub: `~/Downloads/trading/trading-hub/adr/`).

## Khi nào ghi

Chỉ khi có **phương án thay thế thật** và việc chọn ảnh hưởng nhiều bước sau. Không ghi cho chi tiết nhỏ, đặt tên, format.

## Các bước

1. Đọc `adr/` hiện có: lấy số tiếp theo (`NNNN`, 4 chữ số), kiểm tra không trùng ý với ADR cũ. Trùng thì cập nhật ADR cũ (đánh dấu `superseded by` nếu bị thay thế).
2. Sao chép `adr/TEMPLATE.md` thành `adr/NNNN-ten-ngan-kebab.md`.
3. Điền đủ các mục. Bắt buộc:
   - **Đề xuất bởi / Chốt bởi**: ghi trung thực ai đề xuất (Khang hay AI) và Khang đã chốt. Chưa chốt thì trạng thái `proposed`.
   - **Phương án đã loại và lý do**: ít nhất một phương án, nếu không có thì chưa phải ADR.
   - **Hệ quả**: nêu rõ khi nào cần xem lại.
4. Chỉ ghi điều có thật từ cuộc trao đổi. Không bịa số đo; chưa đo thì ghi "chưa có số đo".
5. Cập nhật tham chiếu: nếu quyết định ảnh hưởng `contracts/` hoặc `roadmap.md` thì sửa luôn.
6. Báo một dòng: `Đã lưu ADR-NNNN: <tiêu đề>`. Commit/push theo skill `hub-sync`.
