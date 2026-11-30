# trading-hub

Trung tâm tài liệu và quyết định của dự án **Trading System Engineering Platform** (học tập, cá nhân).
Repo này **không chứa code chạy**. Code nằm ở các repo riêng, xem bảng dưới.

## Bản đồ repo

| # | Repo | Vai trò | Ngôn ngữ | Trạng thái |
|---|---|---|---|---|
| 0 | `trading-hub` (repo này) | Spec, ADR, roadmap, hợp đồng dữ liệu, nhật ký | Markdown | Đang dựng |
| 1 | `matching-engine` | Order Book và Matching Engine | Go | Chưa tạo (tiếp theo) |
| 2 | `market-data` | Market Data Service | Go | Chưa tạo |
| 3 | `paper-trading` | Paper Trading / OMS | Go | Chưa tạo |
| 4 | `backtesting` | Backtesting Engine | Python | Chưa tạo |
| 5 | `fix-gateway` | FIX Trading Gateway | Go | Chưa tạo |
| 6 | `risk-observability` | Risk và Observability | Go | Chưa tạo |

## Bố cục thư mục trên máy

```
~/Downloads/trading/
├── trading-hub/        # repo này
├── matching-engine/    # tạo khi bắt đầu Project 1
└── ...                 # các repo khác tạo khi tới lượt
```

Không dùng git submodule. Thư mục cha chỉ là thư mục thường, không phải repo.

## Thứ tự đọc

1. `roadmap.md`: làm gì, theo thứ tự nào.
2. `specs/`: yêu cầu gốc của từng project.
3. `adr/`: các quyết định đã chốt và lý do.
4. `contracts/`: schema dùng chung giữa các repo.
5. `journal/`: nhật ký học, vấn đề gặp, kết quả đo.

## Quy ước

- **ADR**: `adr/NNNN-ten-ngan.md`, mẫu ở `adr/TEMPLATE.md`. Chỉ viết cho quyết định có phương án thay thế thật. Luôn ghi "phương án đã loại".
- **Ai quyết định**: mỗi ADR ghi rõ ai đề xuất, ai chốt (người hay AI gợi ý, người đồng ý).
- **Repo code trỏ về hub**: mỗi repo có `CLAUDE.md` link tới spec và ADR liên quan; PR nhắc số ADR.
- **Hợp đồng dữ liệu** (`contracts/`) là nguồn sự thật duy nhất cho Order, Trade, Event.
- **Làm việc với AI**: chạy Claude trong repo đang làm và thêm hub: `claude --add-dir ../trading-hub`.
