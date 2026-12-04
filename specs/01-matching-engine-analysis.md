# P1 Matching Engine: phân tích nghiệp vụ

- Trạng thái: **đã chốt Q1-Q6 theo đề xuất mặc định (2026-11-30)**; ADR-0002 (giá), ADR-0003 (ID), ADR-0004 (symbol), ADR-0005 (sự kiện)
- Ngày: 2026-11-30
- Nguồn: `specs/01-matching-engine.md` (brief gốc). File này làm rõ yêu cầu và edge case, **chưa chọn cấu trúc dữ liệu, chưa thiết kế API** (làm ở bước sau).

## Mục lục

1. Khái niệm cơ bản (đọc đầu tiên nếu mới)
2. Mô hình dữ liệu nghiệp vụ
3. Luật khớp lệnh
4. Vòng đời lệnh
5. Ví dụ có số, đi từng bước
6. Phạm vi: làm và không làm
7. Edge case
8. Bất biến (invariant) luôn phải đúng
9. Câu hỏi cần Khang chốt
10. Bước tiếp theo

---

## 1. Khái niệm cơ bản

**Sổ lệnh (Order Book)** là danh sách các lệnh **đang chờ khớp** của một mã chứng khoán. Có hai phía:

- **Bid** (mua): người mua muốn mua với giá tối đa là X.
- **Ask** (bán): người bán muốn bán với giá tối thiểu là Y.

```
        ASK (bán) - giá tăng dần lên trên
        102   x 7
        101   x 4      <- Best Ask = 101 (giá bán thấp nhất đang chờ)
  ------------------   spread = Best Ask - Best Bid = 1
        100   x 9      <- Best Bid = 100 (giá mua cao nhất đang chờ)
         99   x 5
        BID (mua) - giá giảm dần xuống dưới
```

Chừng nào còn khoảng cách (spread) giữa Best Bid và Best Ask thì **chưa ai khớp được**. Khớp xảy ra khi có lệnh mới "chạm" phía đối diện.

| Thuật ngữ | Giải thích đơn giản |
|---|---|
| **Limit order** | Lệnh có giá giới hạn: "mua tối đa 101" hoặc "bán tối thiểu 100". Chỉ khớp ở giá bằng hoặc tốt hơn giá đó. |
| **Resting (maker) order** | Lệnh đã nằm sẵn trong sổ, đang chờ. |
| **Incoming (taker) order** | Lệnh vừa đến, đi "ăn" các lệnh đang chờ. |
| **Price-Time Priority** | Ưu tiên giá tốt hơn trước (bid cao hơn, ask thấp hơn). Cùng giá thì lệnh đến trước được khớp trước. |
| **Partial fill** | Khớp một phần: lệnh 10 cổ phiếu mới khớp được 4. |
| **Full fill** | Khớp hết toàn bộ số lượng. |
| **Trade (execution)** | Một lần khớp giữa đúng hai lệnh (một mua, một bán), có giá và số lượng. |
| **Price level** | Tất cả lệnh cùng giá trên cùng một phía, xếp hàng theo thời gian. |
| **Depth** | Tổng số lượng chờ ở từng mức giá, hiển thị N mức tốt nhất mỗi phía. |

## 2. Mô hình dữ liệu nghiệp vụ

Chỉ nói **có gì**, chưa nói lưu thế nào.

**Order** (lệnh)

| Trường | Ý nghĩa | Ghi chú |
|---|---|---|
| `id` | định danh lệnh | engine cấp (đề xuất, xem Q3) |
| `symbol` | mã chứng khoán | ví dụ `AAA` |
| `side` | `BUY` hoặc `SELL` | |
| `price` | giá giới hạn | số nguyên theo đơn vị nhỏ nhất (tick), xem Q4 |
| `quantity` | số lượng ban đầu | số nguyên dương |
| `filled_quantity` | đã khớp | bắt đầu 0 |
| `remaining` = `quantity - filled_quantity` | còn lại | suy ra, không lưu trùng |
| `status` | trạng thái | mục 4 |
| `sequence` | số thứ tự đến của lệnh | engine cấp, tăng dần; **dùng làm thước đo "đến trước"** |

**Trade** (giao dịch khớp)

| Trường | Ý nghĩa |
|---|---|
| `trade_id` | định danh giao dịch, tăng dần |
| `symbol`, `price`, `quantity` | giá và số lượng của lần khớp này |
| `buy_order_id`, `sell_order_id` | hai lệnh tham gia |
| `taker_order_id` hoặc `aggressor_side` | bên nào là lệnh mới đến |
| `sequence` | thứ tự sự kiện |

**Thứ tự "đến trước" dựa vào `sequence` do engine cấp, không dựa vào đồng hồ thời gian thực.** Lý do: hai lệnh có thể có cùng giờ (mili-giây), đồng hồ có thể lùi, và backtesting (Project 4) cần chạy lại kết quả giống hệt. Có thể lưu thêm `timestamp` để hiển thị, nhưng không dùng để xếp hàng.

## 3. Luật khớp lệnh

### 3.1 Khi nào hai lệnh "chạm" nhau (crossing)

- Lệnh **BUY** khớp được với ask nếu `giá BUY >= giá ask`.
- Lệnh **SELL** khớp được với bid nếu `giá SELL <= giá bid`.

### 3.2 Thứ tự ưu tiên

1. Giá tốt hơn trước: với lệnh BUY đến, ăn ask giá **thấp nhất** trước; với lệnh SELL đến, ăn bid giá **cao nhất** trước.
2. Cùng mức giá: lệnh có `sequence` **nhỏ hơn** (đến trước) khớp trước.
3. **Khớp một phần không làm mất chỗ.** Lệnh đang chờ bị khớp một phần vẫn đứng nguyên vị trí đầu hàng.
4. **Hủy lệnh của người khác không đổi thứ tự** của những lệnh còn lại.

### 3.3 Giá của giao dịch

**Giá giao dịch = giá của lệnh đang chờ trong sổ (resting), không phải giá của lệnh mới đến.**
Lý do: lệnh nằm sẵn là bên đã "treo giá" trước; lệnh đến sau chỉ nói "tôi chấp nhận tới mức này". Hệ quả: người đến sau có thể được giá tốt hơn mức mình đặt (gọi là price improvement). Xem ví dụ 1.

### 3.4 Quy trình xử lý một lệnh mới (mô tả bằng lời)

1. Kiểm tra hợp lệ. Không hợp lệ thì từ chối, không đụng tới sổ.
2. Cấp `sequence` (và `id`). Trạng thái `NEW`.
3. Lặp khi lệnh còn `remaining > 0` **và** phía đối diện còn lệnh **và** giá đang chạm nhau:
   1. Lấy lệnh đứng đầu hàng ở mức giá tốt nhất của phía đối diện.
   2. Số lượng khớp = nhỏ hơn giữa `remaining` của hai lệnh.
   3. Tạo một `Trade` ở giá của lệnh đang chờ. Cộng `filled_quantity` cho cả hai.
   4. Nếu lệnh đang chờ khớp hết: bỏ khỏi sổ, và nếu mức giá đó trống thì xóa mức giá.
4. Hết vòng lặp, nếu lệnh mới vẫn còn `remaining > 0`: **đặt vào sổ** ở phía của nó, **cuối hàng** của mức giá đó.
5. Trả về **danh sách sự kiện theo đúng thứ tự** (lệnh được nhận, các trade, đổi trạng thái...).

Không có bước nào "tìm lại" hay sắp xếp lại toàn bộ sổ: mỗi bước chỉ động vào đầu hàng của mức giá tốt nhất.

## 4. Vòng đời lệnh

```
              +--> PARTIALLY_FILLED --+--> FILLED
   NEW -------+          |            |
              |          +--> CANCELLED
              +--> FILLED
              +--> CANCELLED
   (không hợp lệ) ----> REJECTED
```

| Từ | Sự kiện | Sang |
|---|---|---|
| (mới) | validate fail | `REJECTED` (kết thúc) |
| (mới) | validate ok | `NEW` |
| `NEW` | khớp một phần | `PARTIALLY_FILLED` |
| `NEW` | khớp hết | `FILLED` (kết thúc) |
| `NEW` | hủy | `CANCELLED` (kết thúc) |
| `PARTIALLY_FILLED` | khớp thêm, còn dư | `PARTIALLY_FILLED` |
| `PARTIALLY_FILLED` | khớp hết phần còn lại | `FILLED` (kết thúc) |
| `PARTIALLY_FILLED` | hủy | `CANCELLED` (kết thúc, `filled_quantity` > 0 vẫn giữ) |

Quy tắc:
- `FILLED`, `CANCELLED`, `REJECTED` là trạng thái cuối, **không đổi nữa**.
- Lệnh vừa đến mà khớp hết ngay thì đi `NEW → FILLED` trong cùng một thao tác, chưa từng nằm trong sổ.
- Hủy một lệnh đã khớp một phần: phần đã khớp vẫn là giao dịch thật, chỉ hủy phần còn lại.

## 5. Ví dụ có số

Quy ước: `A1 100x5` nghĩa là lệnh bán A1, giá 100, số lượng 5.

### Ví dụ 1: quét nhiều mức giá, được giá tốt hơn mức đặt

Sổ ban đầu (ask): `A1 100x5`, `A2 100x3`, `A3 101x4` (A1 đến trước A2).
Lệnh đến: **BUY B1 giá 101, số lượng 10**.

| Bước | Khớp với | Số lượng | Giá trade |
|---|---|---|---|
| 1 | A1 (đầu hàng mức 100) | 5 | 100 |
| 2 | A2 | 3 | 100 |
| 3 | A3 (mức 101 chạm vì 101 <= 101) | 2 | 101 |

Kết quả: B1 `FILLED` (5+3+2 = 10). A1, A2 `FILLED` và rời sổ, mức 100 bị xóa. A3 `PARTIALLY_FILLED`, còn 2 ở mức 101. Người mua đặt tới 101 nhưng 8 cổ phiếu được giá 100.

### Ví dụ 2: khớp một phần rồi phần dư vào sổ

Sổ: ask `A1 100x4`, `A2 101x5`. Lệnh đến: **BUY B1 giá 100, số lượng 10**.
- Khớp A1: 4 @ 100. Còn lại 6.
- A2 giá 101 > 100, **không chạm**, dừng.
- Phần dư 6 vào phía bid ở mức 100.

Kết quả: B1 `PARTIALLY_FILLED` (khớp 4, còn 6 trong sổ). Sổ lúc này: Best Bid = 100 (x6), Best Ask = 101 (x5), spread = 1.

### Ví dụ 3: cùng giá, đến trước khớp trước

Sổ: ask `A1 100x5` (sequence 1), `A2 100x3` (sequence 2). Lệnh đến: **BUY B1 100x6**.
- A1 trước: 5 @ 100 (A1 `FILLED`).
- A2: 1 @ 100 (A2 `PARTIALLY_FILLED`, còn 2, **vẫn đứng đầu hàng**).

### Ví dụ 4: hủy lệnh đã khớp một phần

Tiếp ví dụ 3, hủy A2. A2 còn 2 bị rút khỏi sổ, trạng thái `CANCELLED`, `filled_quantity` = 1 vẫn giữ. Trade 1 @ 100 trước đó **không bị đảo**.

### Ví dụ 5: phía bán (đối xứng)

Sổ: bid `B1 100x5`. Lệnh đến: **SELL S1 giá 99, số lượng 2**. Chạm vì 99 <= 100. Trade 2 @ **100** (giá lệnh đang chờ B1). S1 `FILLED`. B1 `PARTIALLY_FILLED`, còn 3.

## 6. Phạm vi

**Trong phạm vi P1** (theo brief):
- Limit Buy, Limit Sell. Bid/Ask book. Price-Time Priority. Partial/Full fill. Cancel. Order lifecycle. Trade record. Xem Best Bid, Best Ask, Depth, toàn bộ sổ.
- Lưu in-memory. REST API. Unit test.

**Ngoài phạm vi (cố ý để sau), nêu ra để không bị hỏi lại:**

| Chưa làm | Vì sao |
|---|---|
| Market order, IOC, FOK, post-only | Brief chỉ yêu cầu Limit. Thêm sau không đổi lõi (là các biến thể của bước khớp). |
| Sửa lệnh (amend) | Thực tế là hủy + đặt lại (mất chỗ xếp hàng). Chưa cần. |
| Self-trade prevention (cùng tài khoản mua và bán) | P1 chưa có khái niệm tài khoản. Xuất hiện ở P3. |
| Phiên ATO/ATC, giá trần/sàn, lô chẵn | Quy tắc thị trường cụ thể, không cần để hiểu matching engine. |
| Persistence (DB), recovery sau crash | Brief: in-memory trước. Có sẵn danh sách sự kiện để làm event-sourcing sau. |
| Phí, ký quỹ, số dư | Thuộc P3. |

## 7. Edge case

Mỗi dòng nên thành ít nhất một test.

### 7.1 Đầu vào không hợp lệ (trả lỗi, không đổi sổ)
- `quantity <= 0`, `price <= 0`, `side` lạ, `symbol` lạ hoặc rỗng.
- Giá không chia hết cho tick size (nếu chọn Q4).
- `price * quantity` tràn số (overflow) khi tính giá trị: phải kiểm hoặc tránh.
- Lệnh trùng `id` (nếu cho client tự đặt id).

### 7.2 Khớp lệnh
- Giá **bằng đúng** giá đối diện (BUY 100 vs ask 100): phải khớp (dấu `>=`, không phải `>`). Lỗi off-by-one hay gặp.
- Sổ đối diện **rỗng**: lệnh vào sổ luôn, không lỗi.
- Quét qua **nhiều mức giá** và **nhiều lệnh cùng mức** trong một lần (ví dụ 1).
- Lệnh đến **lớn hơn toàn bộ** phía đối diện: khớp hết, dư vào sổ.
- Khớp **đúng bằng** số lượng của lệnh đang chờ: lệnh đó phải bị xóa, không để lại lệnh có `remaining = 0`.
- Mức giá bị rút hết lệnh phải **biến mất khỏi** sổ và khỏi depth (không hiện mức với số lượng 0).
- Lệnh vào sổ ở mức giá đã từng có rồi bị xóa trống: tạo hàng mới, không dính trạng thái cũ.
- Hai lệnh cùng giá, cùng thời điểm hiển thị: thứ tự phân định bằng `sequence`.

### 7.3 Hủy lệnh
- Hủy lệnh `NEW` (còn nguyên số lượng): rút khỏi sổ.
- Hủy lệnh `PARTIALLY_FILLED`: chỉ rút phần còn lại.
- Hủy lệnh **đã FILLED / CANCELLED / không tồn tại / của mã khác**: trả lỗi **phân biệt được** từng trường hợp, không đổi sổ.
- Hủy cùng một lệnh hai lần: lần hai lỗi rõ ràng, trạng thái không đổi.
- **Hủy chạy đua với khớp**: lệnh bị khớp hết ngay trước khi hủy tới. Vì mọi thao tác trên một sổ được xử lý lần lượt, kết quả luôn là "đã khớp hết, không hủy được" hoặc "đã hủy, không bị khớp", không bao giờ vừa khớp vừa hủy.
- Hủy lệnh đứng đầu hàng: lệnh kế tiếp lên đầu, giữ nguyên thứ tự.

### 7.4 Hiển thị
- Best Bid/Best Ask khi phía đó trống: trả "không có" (rỗng/null), **không trả 0** (0 là một giá hợp lệ về mặt số).
- Depth với N lớn hơn số mức giá có thật: trả ít hơn N, không lỗi.
- Depth gộp theo mức giá: tổng số lượng còn lại (`remaining`) và số lượng lệnh ở mức đó, bid giảm dần, ask tăng dần.
- Sổ bị đổi trong lúc đọc: ảnh chụp phải **nhất quán** (không nửa cũ nửa mới).

### 7.5 ID và thứ tự
- `id`, `trade_id`, `sequence` chỉ tăng, **không bao giờ dùng lại**, kể cả sau khi lệnh bị hủy hay khớp hết.
- Trade phát sinh từ một lệnh đến phải ra theo thứ tự khớp (mức giá tốt nhất trước).

### 7.6 Đồng thời (concurrency)
- Nhiều yêu cầu REST gửi cùng lúc cho một mã: kết quả phải **giống như** các yêu cầu được xử lý lần lượt theo một thứ tự nào đó (tính tuần tự hóa được). Chọn cách làm là chuyện thiết kế ở bước sau.
- Hai mã khác nhau về nguyên tắc không cần chờ nhau.

## 8. Bất biến (invariant)

Những điều **luôn đúng** sau mỗi thao tác. Nên viết thành hàm kiểm và chạy sau mỗi bước trong test (kể cả test ngẫu nhiên/fuzz), vì đây là cách bắt lỗi khớp lệnh hiệu quả nhất.

| # | Bất biến | Bắt được lỗi gì |
|---|---|---|
| I1 | **Sổ không bao giờ bị chéo**: `Best Bid < Best Ask` (khi cả hai có) | quên khớp khi chạm giá |
| I2 | Mỗi lệnh: `0 <= filled <= quantity`; `remaining = quantity - filled` | sai số lượng |
| I3 | Lệnh trong sổ luôn `remaining > 0` và trạng thái `NEW` hoặc `PARTIALLY_FILLED` | lệnh "ma" rác trong sổ |
| I4 | Mỗi trade: tổng khớp bên mua = tổng khớp bên bán (**bảo toàn số lượng**) | tạo/mất số lượng |
| I5 | Với mỗi lệnh: tổng `quantity` các trade của nó = `filled_quantity` | lệch giữa trade và lệnh |
| I6 | Trong một mức giá, thứ tự hàng tăng dần theo `sequence` | vi phạm Price-Time |
| I7 | Giá trade = giá của lệnh đang chờ; và nằm trong giới hạn giá của cả hai lệnh | sai giá khớp |
| I8 | Không có mức giá rỗng trong sổ; tổng depth = tổng `remaining` các lệnh | mức giá ma, depth lệch |
| I9 | Mỗi `id`/`trade_id`/`sequence` xuất hiện đúng một lần, tăng dần | trùng ID |
| I10 | **Tính xác định**: cùng chuỗi lệnh đầu vào cho đúng cùng chuỗi sự kiện đầu ra | cần cho replay/backtest |

## 9. Câu hỏi đã chốt

Khang đồng ý toàn bộ đề xuất mặc định. Q1 → ADR-0004, Q3 và Q5 → ADR-0003, Q4 → ADR-0002, Q6 → ADR-0005, Q2 là quyết định phạm vi (chỉ Limit GTC).

Mỗi câu có đề xuất mặc định. Nếu ổn thì chỉ cần nói "ok hết". Những câu có phương án thay thế thật sẽ được ghi thành ADR.

| # | Câu hỏi | Đề xuất mặc định | Lý do ngắn / phương án khác |
|---|---|---|---|
| Q1 | Một mã hay nhiều mã? | Mỗi mã một sổ độc lập; engine giữ nhiều sổ; API có trường `symbol` ngay từ đầu. Test và milestone đầu chạy một mã. | Thêm `symbol` về sau sẽ đổi hợp đồng dữ liệu của các project khác. Khác: chỉ một mã cứng, rẻ hơn nhưng phải sửa sau. |
| Q2 | Phạm vi loại lệnh | Chỉ Limit (GTC). Market/IOC/FOK là mở rộng sau M5. | Đúng brief, tập trung độ đúng. |
| Q3 | Ai cấp `id` lệnh | Engine cấp, số nguyên tăng dần; chưa có `client_order_id`. | Đơn giản, không trùng. Khác: client tự đặt id (cần kiểm trùng, hữu ích cho retry/idempotency ở P3, P5). |
| Q4 | Biểu diễn giá và số lượng | Số nguyên: giá theo **tick** (`int64`), số lượng theo đơn vị nguyên (`int64`). Mỗi mã có `tick_size`. | Số thực (float) cho kết quả sai (0.1 + 0.2 != 0.3), nguy hiểm với tiền. Khác: dùng thư viện decimal, chậm hơn và nặng hơn. Sẽ thành ADR. |
| Q5 | Lệnh bị REJECTED có được cấp `id` không | Không. Trả lỗi, không tạo bản ghi lệnh. | Giữ sổ sự kiện gọn. Khác: cấp id để audit đầy đủ (hợp với P6 sau này). |
| Q6 | Kết quả mỗi thao tác | Trả một **danh sách sự kiện có thứ tự** (nhận lệnh, trade, đổi trạng thái, hủy). | P2, P3, P4 sẽ dùng chính luồng này, và đảm bảo I10. |

## 10. Bước tiếp theo

1. Xong: chốt Q1-Q6 và ghi ADR-0002 đến ADR-0005.
2. Thiết kế: cấu trúc dữ liệu cho sổ, đóng gói lõi, API REST, cấu trúc thư mục Go (mục 3-6 trong brief).
3. Viết milestone chi tiết, tạo issue trong GitHub Project, rồi mới dựng repo `matching-engine`.
