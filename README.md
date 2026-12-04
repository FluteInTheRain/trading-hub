# trading-hub

Trung tâm tài liệu và quyết định của dự án **Trading System Engineering Platform**: một dự án học
tập gồm sáu phần, mô phỏng cách xây một hệ thống giao dịch (order book và matching engine, market
data, paper trading, backtesting, FIX gateway, risk và observability).

Repo này **không chứa code chạy**. Nó chứa yêu cầu, thiết kế, mọi quyết định kiến trúc kèm các
phương án đã loại, roadmap và nhật ký học. Code của từng project nằm ở repo riêng.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="architecture/img/platform-dark.svg">
  <img alt="Sáu project và mỗi project phụ thuộc vào gì. Matching Engine đã xong và cấp dữ liệu cho Market Data, Paper Trading và Backtesting. Market Data là bước tiếp theo. Paper Trading cấp dữ liệu cho FIX Gateway và Risk và Observability." src="architecture/img/platform-light.svg">
</picture>

## Các project

| # | Repo | Vai trò | Ngôn ngữ | Trạng thái |
|---|---|---|---|---|
| 1 | [matching-engine](https://github.com/FluteInTheRain/matching-engine) | Order Book và Matching Engine, API REST và WebSocket | Go | Đã xong |
| 2 | market-data | Market Data Service | Go | Tiếp theo |
| 3 | paper-trading | Paper Trading / OMS | Go | Chưa làm |
| 4 | backtesting | Backtesting Engine | Python | Chưa làm |
| 5 | fix-gateway | FIX Trading Gateway | Go | Chưa làm |
| 6 | risk-observability | Risk và Observability | Go | Chưa làm |

Repo được tạo khi tới lượt, không tạo trước. Tiến độ cập nhật ở
[GitHub Project](https://github.com/users/FluteInTheRain/projects/1); `roadmap.md` chỉ giữ thứ tự
và phụ thuộc.

## Trong repo này có gì

| Đường dẫn | Nội dung |
|---|---|
| [`specs/`](specs) | Yêu cầu gốc và phân tích nghiệp vụ của từng project |
| [`adr/`](adr) | Bản ghi quyết định kiến trúc: bối cảnh, quyết định, phương án đã loại, đánh đổi |
| [`architecture/`](architecture) | Tài liệu thiết kế, ví dụ [`p1-design.md`](architecture/p1-design.md), và các sơ đồ |
| [`contracts/`](contracts) | Schema dữ liệu dùng chung giữa các repo (sẽ có) |
| [`journal/`](journal) | Nhật ký học: vấn đề gặp, cách giải, kết quả đo |
| [`roadmap.md`](roadmap.md) | Thứ tự làm và phụ thuộc |
| [`scripts/check-hub.sh`](scripts/check-hub.sh) | Kiểm tra trong CI: số ADR liên tục và link tương đối trỏ tới file có thật |

Thứ tự đọc gợi ý: `roadmap.md`, rồi `specs/`, rồi `adr/`.

## Cách làm việc

- **Từng bước, không overengineering.** Có khung chạy được trước rồi mới mở rộng. Không microservice,
  không thêm thư viện, không tối ưu nếu chưa có số đo đòi hỏi.
- **Quyết định được viết ra.** Quyết định có phương án thay thế thật thì ghi ADR theo mẫu
  [`adr/TEMPLATE.md`](adr/TEMPLATE.md), kể cả các phương án đã loại.
- **Đo rồi mới quyết.** Hai trong mười quyết định (0008, 0009) là kết quả của các benchmark mà
  kết quả hoàn toàn có thể ngược lại.
- **Hợp đồng dữ liệu** (`contracts/`) là nguồn sự thật duy nhất cho Order, Trade, Event.

## Bố cục thư mục trên máy

```
~/Downloads/trading/
├── trading-hub/        repo này
├── matching-engine/    Project 1
└── ...                 các project khác, tạo khi tới lượt
```

Thư mục cha chỉ là thư mục thường, không phải repo. Không dùng git submodule.

## Sơ đồ

Sơ đồ nền tảng được vẽ thành SVG bằng [`architecture/img/generate.py`](architecture/img/generate.py)
(chỉ dùng thư viện chuẩn của Python). Sửa script rồi chạy `python3 architecture/img/generate.py`.
