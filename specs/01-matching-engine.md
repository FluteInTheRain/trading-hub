# Project 1: Order Book & Matching Engine

Nguồn: brief gốc của Khang (2026-11-30). Repo code: `matching-engine`.

## 1. Tổng quan

Xây dựng một hệ thống Order Book và Matching Engine cơ bản bằng Go, mô phỏng cách một sở giao dịch chứng khoán tiếp nhận, quản lý và khớp các lệnh mua/bán.

Hệ thống duy trì sổ lệnh mua (Bid) và bán (Ask), xử lý các lệnh mới và thực hiện khớp lệnh dựa trên nguyên tắc ưu tiên giá và thời gian (Price-Time Priority).

Đây là dự án phục vụ mục đích học tập, tập trung vào việc hiểu sâu logic khớp lệnh và các vấn đề kỹ thuật trong một Matching Engine, chưa hướng đến production-grade exchange.

## 2. Các chức năng chính

- Đặt lệnh giới hạn mua (Limit Buy) và bán (Limit Sell).
- Quản lý Bid Order Book và Ask Order Book.
- Khớp lệnh theo Price-Time Priority.
- Hỗ trợ Partial Fill và Full Fill.
- Hủy lệnh (Cancel Order).
- Quản lý trạng thái vòng đời của lệnh (Order Lifecycle).
- Ghi nhận các giao dịch được khớp (Trade Execution).
- Hiển thị Order Book, Best Bid, Best Ask và Market Depth.

## 3. Công nghệ dự kiến

- Go.
- REST API.
- WebSocket (có thể bổ sung sau).
- Docker.
- Unit Testing.

Ban đầu, dữ liệu lưu in-memory để tập trung vào logic xử lý lệnh. Database và các thành phần khác xem xét ở giai đoạn sau.

## 4. Các vấn đề kỹ thuật cần tìm hiểu

- Cấu trúc dữ liệu phù hợp để quản lý Order Book.
- Cách triển khai Price-Time Priority.
- Xử lý Partial Fill và Multiple Executions.
- Quản lý Order ID và Trade ID.
- Xử lý Cancel Order.
- Đảm bảo tính chính xác và nhất quán của dữ liệu.
- Xử lý concurrency và race conditions.
- Tối ưu hiệu năng khi số lượng lệnh tăng lên.

## 5. Mục tiêu đạt được

- Hiểu rõ cách hoạt động của Order Book.
- Nắm được cơ chế Matching Engine trong sở giao dịch.
- Hiểu các nghiệp vụ đặt lệnh, khớp lệnh và hủy lệnh.
- Có khả năng thiết kế cấu trúc dữ liệu và thuật toán xử lý lệnh.
- Hiểu các vấn đề concurrency và performance trong Go.
- Có một project thực tế để tiếp tục phát triển thành các thành phần khác của Trading System.

## 6. Định hướng triển khai

Vai trò của AI: Senior Go Backend Engineer có kinh nghiệm trong Trading Systems.

Trước khi viết code:
1. Review và làm rõ các yêu cầu nghiệp vụ.
2. Xác định các trường hợp xử lý và edge cases.
3. Đề xuất kiến trúc đơn giản, phù hợp quy mô ban đầu.
4. Đề xuất cấu trúc thư mục và tổ chức source code trong Go.
5. Phân tích và lựa chọn cấu trúc dữ liệu phù hợp.
6. Thiết kế các API cần thiết.
7. Xây dựng roadmap triển khai theo từng milestone.

Yêu cầu:
- Không overengineering.
- Không triển khai Microservices ở giai đoạn đầu.
- Ưu tiên tính đúng đắn của logic khớp lệnh.
- Giải thích lý do lựa chọn các giải pháp kỹ thuật.
- Chia nhỏ công việc để Khang tự implement và hiểu từng phần, không chỉ copy code.

Bắt đầu bằng phân tích yêu cầu và đề xuất thiết kế, chưa viết code ngay.
