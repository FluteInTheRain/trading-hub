# Roadmap

Nguyên tắc: incremental, không overengineering, chạy được trước rồi mới mở rộng.

## Thứ tự và phụ thuộc

```
P1 Matching Engine ──┬──> P3 Paper Trading ──┬──> P6 Risk & Observability
                     │                       │
P2 Market Data ──────┼──> P4 Backtesting     │
                     │                       │
                     └──> P5 FIX Gateway ────┘
```

| Thứ tự | Project | Phụ thuộc | Lý do đặt vị trí này |
|---|---|---|---|
| 1 | P1 Matching Engine | không | Lõi nghiệp vụ, các project khác dùng lại |
| 2 | P2 Market Data | hợp đồng Trade/Event từ P1 | Có nguồn dữ liệu để P3, P4 dùng |
| 3 | P3 Paper Trading | P1, P2 | Cần khớp lệnh và giá |
| 4 | P4 Backtesting | P1 (logic), P2 (dữ liệu) | Replay dữ liệu qua engine |
| 5 | P5 FIX Gateway | P3 | Cần OMS để gửi/nhận lệnh |
| 6 | P6 Risk & Observability | P3, P5 | Chặn lệnh trước khi gửi, cần luồng lệnh có sẵn |

Thứ tự này là đề xuất ban đầu, có thể đổi và ghi ADR khi đổi.

## Milestone P1 (chi tiết sẽ viết sau bước phân tích nghiệp vụ)

M0 dựng khung repo `matching-engine` và CI; M1 kiểu dữ liệu Order, Trade, OrderBook; M2 khớp lệnh Limit theo Price-Time Priority; M3 Partial Fill, Cancel, vòng đời lệnh; M4 REST API và hiển thị book, best bid/ask, depth; M5 concurrency, benchmark, Docker.

## Tiến độ

Theo dõi ở GitHub Project "Trading Platform": https://github.com/users/FluteInTheRain/projects/1
(Trường: Status, Project, Stage, ADR.) File này chỉ giữ thứ tự và phụ thuộc, không giữ trạng thái.
