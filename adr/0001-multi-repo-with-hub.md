# ADR-0001: Hub repo + repo code riêng cho từng project

- Trạng thái: accepted
- Ngày: 2026-11-30
- Repo liên quan: trading-hub, tất cả repo code
- Đề xuất bởi: Khang (hub + 6 repo); AI bổ sung "tạo dần" và cấu trúc hub
- Chốt bởi: Khang

## Bối cảnh
6 project có mức phụ thuộc khác nhau. P1 là lõi, P3 và P4 dùng lại. Python (P4) khác ngôn ngữ với Go.
Cần nơi lưu quyết định để người và AI cùng đọc được context. Tài khoản GitHub cá nhân, một người làm.

## Quyết định
Một repo `trading-hub` chỉ chứa tài liệu, ADR, hợp đồng dữ liệu, nhật ký. Mỗi project một repo code riêng,
tạo khi tới lượt (hiện tại chỉ hub và `matching-engine`). Repo đặt cạnh nhau trong `~/Downloads/trading/`.
Repo code trỏ về hub qua `CLAUDE.md`.

## Phương án đã loại và lý do
- Monorepo 1 `go.mod`: đơn giản hơn, nhưng Python lẫn Go, và không có từng repo riêng làm portfolio.
- Tạo cả 6 repo ngay: tốn công vận hành khi chưa có code, dễ bỏ hoang.
- Git submodule để gom repo: phức tạp, ít lợi.

## Hệ quả và trade-off
- Đổi API của `matching-engine` lan sang repo khác: chấp nhận, gắn tag `v0.x`, không giữ tương thích ngược sớm.
- Hub dễ bị bỏ quên: chỉ viết ADR cho quyết định thật sự có phương án thay thế.
- Phương án lùi: gộp thành monorepo, hub thành `docs/`.
