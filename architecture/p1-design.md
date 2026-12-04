# P1 Matching Engine: thiết kế MVP

- Ngày: 2026-11-30. Repo code: `matching-engine`.
- Đọc trước: `specs/01-matching-engine-analysis.md` (nghiệp vụ, edge case, bất biến) và ADR-0002..0007.

## Cách tiếp cận: MVP trước, tối ưu sau

Làm một bản **baseline đúng và chạy được** end-to-end sớm để demo, rồi từng bước đào sâu. Bản baseline cũng là **mốc so sánh** khi Khang tự viết lại/tối ưu phần lõi: có bộ test và bất biến sẵn làm lưới an toàn.

```
HTTP client ──> internal/api (REST, JSON) ──> engine (lõi thuần, có mutex) ──> in-memory books
                                                  │
                                                  └─ trả về Result{Order, Events}
```

## Cấu trúc repo `matching-engine`

```
matching-engine/
├── cmd/exchange/main.go        # nối dây: flag, engine, server, shutdown
├── engine/                     # LÕI (public để repo khác import)
│   ├── types.go                # Order, Trade, Event, Level, Depth, Side, Status
│   ├── errors.go               # lỗi có mã
│   ├── book.go                 # cấu trúc dữ liệu sổ lệnh (ADR-0006)
│   ├── engine.go               # Submit, Cancel, đọc sổ, khớp lệnh
│   └── *_test.go               # ví dụ nghiệp vụ, bất biến, test ngẫu nhiên
├── internal/api/               # REST + trang demo
├── scripts/demo.sh
└── .github/                    # CI, Dependabot, template
```

Hướng phụ thuộc: `cmd → internal/api → engine`. `engine` không import `net/http`, không dùng `time.Now()`, không I/O.

## API REST (MVP)

| Method | Đường dẫn | Việc |
|---|---|---|
| POST | `/orders` | đặt lệnh Limit `{symbol, side, price, quantity}` |
| DELETE | `/orders/{id}` | hủy lệnh |
| GET | `/orders/{id}` | xem một lệnh |
| GET | `/books/{symbol}?levels=N` | sổ lệnh: best bid/ask + depth N mức |
| GET | `/trades?symbol=&limit=` | các giao dịch gần nhất |
| GET | `/symbols` | các mã và tick size |
| GET | `/healthz` | kiểm tra sống |

Phản hồi đặt/hủy lệnh: `{ "order": {...}, "events": [ ... ] }` (ADR-0005).

Mã lỗi: `invalid_side`, `invalid_price`, `invalid_quantity`, `price_not_on_tick`, `unknown_symbol`, `order_not_found`, `order_already_filled`, `order_already_cancelled` (HTTP 400 / 404 / 409).

## Roadmap milestone P1 (đã đổi theo hướng MVP-first)

| Stage | Nội dung | Ai |
|---|---|---|
| M0 | Khung repo, CI | Khang |
| M1 | **MVP end-to-end**: lõi baseline, REST, trang demo, test + bất biến | Khang |
| M2 | 10 test edge case mục 7 của phân tích, kiểm bằng cách phá code có chủ đích (PR #9) | Khang |
| M3 | Benchmark baseline và so với `google/btree`; chốt giữ slice (ADR-0008) | Khang |
| M4 | Benchmark song song; chốt giữ mutex chung (ADR-0009) | Khang |
| M5 | Luồng sự kiện + WebSocket (ADR-0010), Docker, hoàn thiện | Khang |
