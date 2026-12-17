# Phân tích và thiết kế: hồ sơ bồi thường trùng Bảo Việt

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số hồ sơ | Không nhập thêm | `Đang có <k> hồ sơ.` | Không có |
| 2. Nhận hồ sơ mới | `CCCD;ngày;số tiền` (`str`) | `Đã nhận hồ sơ HS<xxxx>.` (mã tăng dần) | Bẫy 4 (lỗi không tăng mã): `Lỗi: Hồ sơ phải có dạng CCCD;ngày;số tiền`; `Lỗi: CCCD phải gồm 12 chữ số`; `Lỗi: Ngày khám phải có dạng YYYY-MM-DD`; `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Danh sách hồ sơ trùng | Không nhập thêm | Từng dòng `<mã> trùng <mã gốc>`, hoặc `Không có hồ sơ trùng.` | Bẫy 1 (khớp bản cũ); Bẫy 2 (trùng nhiều lần vẫn trỏ về hồ sơ gốc đầu tiên); Bẫy 3 (khác 1 trong 3 thông tin thì không trùng) |
| 4. Đo bản cũ và bản mới | Không nhập thêm | Bảng `n \| bản cũ (ms) \| bản mới (ms)` với `n = 1000, 2000, 4000` | Không có |
| 5. Thoát | Không nhập thêm | `Đã chuyển danh sách cho bộ phận thẩm định. Tạm biệt!` và kết thúc | Nhập menu ngoài `1–5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo claims = make_claims()
Lặp vô hạn:
    In menu chính (1..5)
    Đọc choice
    Nếu choice == '1':
        In "Đang có <len(claims)> hồ sơ."
    Nếu choice == '2':
        Đọc dòng "CCCD;ngày;số tiền"
        Gọi add_claim(claims, line) -> in "Đã nhận hồ sơ <code>."
        Nếu ValueError -> in "Lỗi: <thông báo>" (không tăng mã)
    Nếu choice == '3':
        Gọi pairs = duplicates_fast(claims)
        Nếu rỗng -> in "Không có hồ sơ trùng."
        Ngược lại -> in từng dòng "<mã> trùng <mã gốc>"
    Nếu choice == '4':
        Gọi benchmark((1000, 2000, 4000)) -> in bảng kết quả
    Nếu choice == '5':
        In "Đã chuyển danh sách cho bộ phận thẩm định. Tạm biệt!" và thoát
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số đo trên máy của bạn

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
| 1000 | 48.3 | 0.26 |
| 2000 | 204.5 | 0.37 |
| 4000 | 816.3 | 0.73 |

## 4. Phân tích duplicates_slow

- **Số phép so sánh trường hợp xấu nhất** (không có hồ sơ nào trùng): với mỗi `j` từ `0` đến `n - 1`, vòng lặp trong chạy `j` lần nên tổng số phép so sánh là:
  $$0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$$
- **Độ phức tạp:** $O(n^2)$.
- **Với $n = 300{,}000$ hồ sơ:**
  $$\frac{300{,}000 \times 299{,}999}{2} = 44{,}999{,}850{,}000 \approx 4.5 \times 10^{10}\text{ phép so sánh.}$$

## 5. Thiết kế duplicates_fast

- **Ý tưởng:** Dùng một `dict` `seen` ánh xạ khóa `(CCCD, ngày khám, số tiền)` tới `mã hồ sơ gốc` (hồ sơ đầu tiên có bộ ba này). Duyệt danh sách `claims` một lần: nếu khóa đã có trong `seen`, ghi nhận `(mã hiện tại, seen[key])`; nếu chưa có, lưu `seen[key] = mã hiện tại`.
- **Vì sao khóa là `tuple`:** `tuple` là kiểu bất biến (immutable) và băm được (hashable), trong khi `list` không băm được nên không dùng làm khóa `dict` được.
- **Trạng thái `seen` sau từng hồ sơ mẫu:**
  1. Sau `HS0001`: `{("001203004567", "2026-11-02", 1250000): "HS0001"}`
  2. Sau `HS0002`: thêm `("079204001234", "2026-11-02", 800000): "HS0002"`
  3. Sau `HS0003`: trùng khóa với `HS0001` -> ghi `("HS0003", "HS0001")`, `seen` giữ nguyên
  4. Sau `HS0004`: thêm `("001203004567", "2026-11-03", 1250000): "HS0004"`
  5. Sau `HS0005`: trùng khóa với `HS0002` -> ghi `("HS0005", "HS0002")`, `seen` giữ nguyên
  6. Sau `HS0006`: trùng khóa với `HS0001` -> ghi `("HS0006", "HS0001")`, `seen` giữ nguyên
- **Độ phức tạp:** Mỗi hồ sơ tra và chèn `dict` tốn $O(1)$ kỳ vọng, tổng thời gian là $O(n)$, bộ nhớ phụ $O(n)$.

## 6. Nghiên cứu mở rộng

- **Cách cài đặt `dict` trong CPython (Python 3.6+):**
  - Sử dụng **địa chỉ mở (open addressing)** kết hợp **compact dict**: thay vì lưu một mảng thưa chứa trực tiếp `(hash, key, value)`, CPython tách thành 2 mảng: mảng chỉ mục `dk_indices` (thưa, kích thước lũy thừa của 2) và mảng `dk_entries` (dày đặc, lưu các mục theo đúng thứ tự chèn).
  - Khi bảng chỉ mục đầy khoảng **2/3** ($\approx 66.7\%$), CPython cấp phát bảng mới lớn hơn (thường gấp đôi số ô) để giữ xác suất đụng độ thấp.
- **So sánh với `HashTable` chaining (Session 13):**
  - *Chaining:* mỗi ô là một danh sách liên kết/list phụ; dễ cài đặt, chịu được hệ số tải cao hơn, nhưng tốn bộ nhớ cho các list/con trỏ phụ và kém thân thiện với CPU cache.
  - *Open addressing (compact dict):* không cần list phụ ở mỗi ô, dữ liệu `dk_entries` nằm liên tiếp trong bộ nhớ nên tận dụng CPU cache rất tốt, tiết kiệm ~20–25% bộ nhớ và giữ nguyên thứ tự chèn.
- **Kết quả thực nghiệm từ [nghien_cuu.py](file:///d:/bai%20tap%20po/cau%20truc%20du%20lieu%20va%20giai%20thuat/b16/CNTT7_IT301_Session14_TH10/nghien_cuu.py):**
  - `0` khóa: `64 bytes` -> `1` khóa: `224 bytes` (khởi tạo bảng 8 ô).
  - Các mốc tăng kích thước tiếp theo: `6` khóa (`352 bytes`), `11` khóa (`632 bytes`), `22` khóa (`1168 bytes`), `43` khóa (`2264 bytes`), `86` khóa (`4688 bytes`), `171` khóa (`9304 bytes`).
  - **Nhận xét:** Các mốc `6/8 = 0.75`, `11/16 ≈ 0.69`, `22/32 ≈ 0.69`, `43/64 ≈ 0.67`, `86/128 ≈ 0.67`, `171/256 ≈ 0.67` khớp đúng với ngưỡng đổi kích thước ~2/3 của CPython.
- **Nguồn tham khảo:** Tài liệu mã nguồn CPython (`Objects/dictobject.c`, PEP 412 / Compact Dict Python 3.6+) và tổng hợp kiến thức với trợ lý AI.
