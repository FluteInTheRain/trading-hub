# Project: Trading System Engineering Platform

Nguồn: brief gốc của Khang (2026-11-30).

## 1. Tổng quan

Xây dựng một hệ thống mô phỏng nền tảng giao dịch chứng khoán (Trading System) bằng các công nghệ hiện đại, tập trung vào backend engineering, system design và các nghiệp vụ cốt lõi trong hệ thống giao dịch.

Dự án kết hợp 6 thành phần chính, mô phỏng quy trình từ tiếp nhận dữ liệu thị trường, quản lý sổ lệnh, khớp lệnh, quản lý giao dịch cho đến kiểm soát rủi ro và giám sát hệ thống.

Mục tiêu không chỉ là xây dựng một ứng dụng có thể chạy được, mà còn hiểu cách thiết kế và vận hành một hệ thống trading thực tế.

## 2. Các thành phần chính

### Project 1: Order Book & Matching Engine
- Quản lý sổ lệnh mua (Bid) và bán (Ask).
- Tiếp nhận và xử lý các lệnh giao dịch.
- Khớp lệnh theo Price-Time Priority.
- Hỗ trợ Partial Fill, Full Fill và Cancel Order.
- Sinh các bản ghi giao dịch (Trade Execution).

### Project 2: Market Data Service
- Tiếp nhận dữ liệu giá và giao dịch từ các nguồn dữ liệu.
- Chuẩn hóa dữ liệu thị trường.
- Phân phối dữ liệu theo thời gian thực.
- Hỗ trợ WebSocket và Message Broker.
- Quản lý timestamp, sequence và dữ liệu lỗi hoặc bị trễ.

### Project 3: Paper Trading System
- Xây dựng hệ thống giao dịch giả lập.
- Quản lý tài khoản và số dư tiền.
- Quản lý vị thế chứng khoán (Positions).
- Quản lý vòng đời lệnh và giao dịch.
- Tính toán tài sản và PnL.
- Đảm bảo tính nhất quán của dữ liệu giao dịch.

### Project 4: Backtesting Engine
- Xây dựng hệ thống kiểm thử chiến lược giao dịch bằng dữ liệu lịch sử.
- Replay dữ liệu thị trường theo thời gian.
- Mô phỏng quá trình đặt lệnh và khớp lệnh.
- Đánh giá hiệu quả chiến lược.
- Tính toán các chỉ số như Return, CAGR, Sharpe Ratio, Maximum Drawdown và Win Rate.

### Project 5: FIX Trading Gateway
- Xây dựng gateway giao tiếp với hệ thống giao dịch bên ngoài.
- Tìm hiểu và triển khai FIX Protocol.
- Quản lý kết nối TCP.
- Xử lý session, sequence number và heartbeat.
- Gửi lệnh và tiếp nhận Execution Report.
- Xử lý reconnect và recovery.

### Project 6: Risk Management & Observability Platform
- Kiểm soát rủi ro trước khi gửi lệnh (Pre-trade Risk).
- Giới hạn khối lượng, giá trị và mức độ phơi nhiễm.
- Kiểm soát vị thế và mức lỗ tối đa.
- Hỗ trợ Kill Switch.
- Theo dõi trạng thái hệ thống và các chỉ số vận hành.
- Logging, Metrics, Tracing và Audit Trail.
- Hỗ trợ đối soát dữ liệu giao dịch (Reconciliation).

## 3. Công nghệ dự kiến

- Go: Backend services, Matching Engine, OMS, Risk Management và FIX Gateway.
- Python: Backtesting, quantitative analysis và xử lý dữ liệu.
- PostgreSQL: Lưu trữ dữ liệu giao dịch và thông tin tài khoản.
- Redis: Cache và một số dữ liệu realtime khi cần thiết.
- NATS / Kafka: Message Broker và truyền tải dữ liệu.
- REST API / WebSocket / gRPC.
- Docker và Linux.
- Prometheus / Grafana / OpenTelemetry.
- GitHub Actions: CI/CD.

Công nghệ có thể được điều chỉnh tùy theo kiến trúc và yêu cầu thực tế.

## 4. Mục tiêu dự án

- Hiểu kiến trúc tổng thể của một Trading System.
- Nắm được quy trình xử lý dữ liệu thị trường và giao dịch.
- Hiểu sâu về Order Book, Matching Engine, OMS và FIX Protocol.
- Phát triển kỹ năng Go Backend Engineering.
- Làm quen với Python trong Quantitative Finance và Backtesting.
- Nắm được các vấn đề về concurrency, performance, consistency và fault tolerance.
- Có kinh nghiệm thiết kế, triển khai, kiểm thử và vận hành một hệ thống backend có nhiều thành phần.

## 5. Định hướng triển khai

Vai trò của AI: Technical Architect và Senior Trading Systems Engineer, đồng hành trong quá trình xây dựng.

Trước tiên:
1. Phân tích tổng thể các yêu cầu và nghiệp vụ.
2. Đề xuất kiến trúc hệ thống và cách các thành phần giao tiếp với nhau.
3. Xác định data flow và luồng xử lý giao dịch.
4. Đề xuất cấu trúc repository và công nghệ phù hợp.
5. Phân chia dự án thành các giai đoạn và milestone.
6. Xác định thứ tự triển khai hợp lý và các dependency giữa 6 thành phần.

Ưu tiên phát triển incremental. Không xây dựng toàn bộ hệ thống cùng lúc, không overengineering. Bắt đầu từ hệ thống đơn giản chạy được, rồi mở rộng dần về kiến trúc, hiệu năng, khả năng mở rộng và độ tin cậy.

Giải thích các quyết định kỹ thuật, trade-off và các vấn đề thực tế thường gặp.
