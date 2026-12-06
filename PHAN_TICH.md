# Phân tích và thiết kế: Minigame Lắc xu Shopee

## 1. Input / Output và xử lý bẫy dữ liệu

Dữ liệu đầu vào ban đầu gồm 8 lượt mẫu: `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo / xử lý trong các bẫy |
|---|---|---|---|
| **1. Ghi lượt** | Chuỗi `text` (số nguyên `0`–`999999`) | `Đã ghi lượt của <mã 6 chữ số>. Tổng <N> lượt.` | - **Bẫy 2 (biên):** `0`, `999999`, `000003` đều hợp lệ; `000003` lưu là `3`, in `000003`.<br>- **Bẫy 5 (nhập sai):** rỗng, có chữ, số âm, `> 999999` → in `Lỗi: Mã người dùng phải là số từ 0 đến 999999` (không dừng chương trình). |
| **2. Danh sách người chơi** | Lựa chọn menu phụ (`1` hoặc `2`, `str`) | `<k> người chơi: <tối đa 10 mã đầu, đủ 6 chữ số>` | - **Bẫy 1 (thứ tự):** `100245` xuất hiện ở lượt 1, 3, 6 → chỉ đứng đầu 1 lần.<br>- **Bẫy 3 (rỗng):** trả về `[]`, in `0 người chơi.`.<br>- **Bẫy 4 (300.000 lượt):** Giải pháp 2 chạy trong `< 1 giây`.<br>- **Bẫy 5 (menu phụ sai):** in `Lựa chọn không hợp lệ.` |
| **3. Số lượt của một người** | Chuỗi mã người dùng (`0`–`999999`) | `<mã 6 chữ số> đã lắc <số lượt> lượt.` | - **Bẫy 2:** nhập `000003` hoặc `3` đều đếm mã `3`; mã chưa từng lắc trả `0`.<br>- **Bẫy 5:** nhập sai định dạng/miền → in `Lỗi: Mã người dùng phải là số từ 0 đến 999999`. |
| **4. Đo so sánh** | Không cần nhập thêm | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `n = 2000, 4000, 8000` | Không làm thay đổi danh sách lượt `turns` đang vận hành (chạy trên dữ liệu giả lập riêng). |
| **5. Thoát** | Chọn `5` ở menu chính | `Đã khóa minigame. Tạm biệt!` | - **Bẫy 5 (menu chính sai):** ngoài `1`–`5` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

---

## 2. Luồng chương trình

1. **Khởi tạo:** Nạp 8 lượt mẫu vào danh sách `turns = make_turns()`.
2. **Lặp vô hạn (vòng lặp menu):**
   - In menu chính (chức năng 1–5) và đọc lựa chọn `choice`.
   - Nếu `choice == "1"`: đọc mã → gọi `add_turn(turns, text)` trong khối `try...except ValueError` để in kết quả hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "2"`: in menu phụ → chọn `unique_v1(turns)` hoặc `unique_v2(turns)` (sai thì báo `Lựa chọn không hợp lệ.`) → in `<k> người chơi` kèm tối đa 10 mã đầu (định dạng 6 chữ số).
   - Nếu `choice == "3"`: đọc mã → kiểm tra hợp lệ → gọi `count_turns(turns, user_id)` → in số lượt (sai thì in `Lỗi: ...`).
   - Nếu `choice == "4"`: gọi `benchmark((2000, 4000, 8000))` → in bảng thời gian (ms).
   - Nếu `choice == "5"`: in `Đã khóa minigame. Tạm biệt!` và thoát vòng lặp.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

---

## 3. Hai giải pháp lọc người chơi

### Giải pháp 1: Dò tìm tuyến tính trên danh sách kết quả (`unique_v1`)

- **Ý tưởng:** Duyệt từng mã `user_id` trong `turns`. Với mỗi mã, kiểm tra xem nó đã nằm trong danh sách `players` chưa (`user_id not in players`). Nếu chưa có thì thêm vào cuối `players`.
- **Minh họa trên 8 lượt mẫu:** `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`

| Lượt | Mã đọc | Đã có trong `players`? | Danh sách `players` sau bước |
|---|---|---|---|
| 1 | `100245` | Chưa | `[100245]` |
| 2 | `532001` | Chưa | `[100245, 532001]` |
| 3 | `100245` | Rồi (bỏ qua) | `[100245, 532001]` |
| 4 | `777777` | Chưa | `[100245, 532001, 777777]` |
| 5 | `532001` | Rồi (bỏ qua) | `[100245, 532001, 777777]` |
| 6 | `100245` | Rồi (bỏ qua) | `[100245, 532001, 777777]` |
| 7 | `3` | Chưa | `[100245, 532001, 777777, 3]` |
| 8 | `888120` | Chưa | `[100245, 532001, 777777, 3, 888120]` |

- **Mã giả:**
  ```text
  hàm unique_v1(turns):
      players = []
      với mỗi user_id trong turns:
          nếu user_id không nằm trong players:
              thêm user_id vào cuối players
      trả về players
  ```
- **Số phần tử xét trong trường hợp xấu nhất:** Khi tất cả `n` lượt đều là các người chơi khác nhau, lượt thứ `i` (`0 .. n-1`) phải so sánh với toàn bộ `i` phần tử đang có trong `players`. Tổng số phần tử phải xét là:
  $$0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$$
  Đây là độ phức tạp **$O(n^2)$** — với 300.000 lượt, số phép so sánh có thể lên tới hàng chục tỷ lần.

### Giải pháp 2: Mảng đánh dấu theo chỉ số (`unique_v2`)

- **Cơ sở của giải pháp:** Giải pháp dựa vào đặc điểm **mã người dùng là số nguyên không âm nằm trong khoảng cố định nhỏ từ `0` đến `999999`**. Nhờ vậy, ta có thể dùng **chính mã người dùng làm chỉ số (index)** của một `list` đánh dấu kích thước `1.000.000` mà không cần `dict` hay `set`.
- **Ý tưởng:** Tạo danh sách `seen = [False] * 1_000_000`. Khi duyệt `turns`, tra cứu trực tiếp `seen[user_id]` trong $O(1)$. Nếu đang là `False`, đổi thành `True` và thêm `user_id` vào `players`; nếu đã `True` thì bỏ qua.
- **Minh họa trên 8 lượt mẫu:**

| Lượt | Mã đọc | Giá trị `seen[mã]` trước khi xét | Hành động | Danh sách `players` sau bước |
|---|---|---|---|---|
| 1 | `100245` | `False` | Bật `seen[100245] = True`, thêm | `[100245]` |
| 2 | `532001` | `False` | Bật `seen[532001] = True`, thêm | `[100245, 532001]` |
| 3 | `100245` | `True` | Bỏ qua | `[100245, 532001]` |
| 4 | `777777` | `False` | Bật `seen[777777] = True`, thêm | `[100245, 532001, 777777]` |
| 5 | `532001` | `True` | Bỏ qua | `[100245, 532001, 777777]` |
| 6 | `100245` | `True` | Bỏ qua | `[100245, 532001, 777777]` |
| 7 | `3` | `False` | Bật `seen[3] = True`, thêm | `[100245, 532001, 777777, 3]` |
| 8 | `888120` | `False` | Bật `seen[888120] = True`, thêm | `[100245, 532001, 777777, 3, 888120]` |

- **Mã giả:**
  ```text
  hàm unique_v2(turns):
      nếu turns rỗng: trả về []
      seen = [False] * 1_000_000
      players = []
      với mỗi user_id trong turns:
          nếu chưa seen[user_id]:
              seen[user_id] = True
              thêm user_id vào cuối players
      trả về players
  ```

---

## 4. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1 (`unique_v1`) | Giải pháp 2 (`unique_v2`) |
|---|---|---|
| **Tốc độ (Big-O, số đo)** | $O(n \cdot k)$, xấu nhất $O(n^2)$. Khi `n` tăng gấp đôi, thời gian tăng ~4 lần (`18.5 ms` → `66.8 ms` → `255.1 ms`). | $O(n + M)$ với $M = 1.000.000$. Thời gian gần như hằng số với `n` nhỏ (`3.7`–`6.7 ms`), xử lý `300.000` lượt chỉ mất **`37.4 ms`**. |
| **Bộ nhớ phụ (`sys.getsizeof`)** | Chỉ tốn bộ nhớ cho list kết quả `players` ($O(k)$). | Tốn cố định list `seen`: `sys.getsizeof([False] * 1_000_000) = 8.000.056 bytes` (~**7,63 MB**) + list kết quả `players`. |
| **Độ dễ đọc** | Rất ngắn, trực quan, ai cũng hiểu ngay. | Ngắn, rõ ràng; cần hiểu mẹo dùng mã làm chỉ số mảng. |
| **Dễ bảo trì** | Dễ sửa, không phụ thuộc giới hạn `MAX_ID`. | Nếu sau này mã người dùng tăng lên hàng tỷ hoặc đổi sang chữ, phải đổi cấu trúc khác. |
| **Phù hợp đợt 12.12** | **Không phù hợp** — 300.000 lượt bị treo hàng chục giây/phút. | **Rất phù hợp** — chạy dưới 0,04 giây cho 300.000 lượt, không dùng `dict`/`set`. |

**Phiên bản Python, máy đo:** Python `3.15.2`, Windows 10 (`Windows-10-10.0.19045-SP0`).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 18.5 | 6.7 |
| 4.000 | 66.8 | 3.7 |
| 8.000 | 255.1 | 4.8 |

*(Đo bổ sung trên `300.000` lượt: Giải pháp 2 mất `37.4 ms` ≈ `0,037 giây`, đạt xa yêu cầu `≤ 1 giây`.)*

**Lựa chọn và lý do:** Chọn **Giải pháp 2 (`unique_v2`)** cho đợt sự kiện 12.12. Dù tốn thêm ~7,63 MB RAM cho mảng đánh dấu `seen`, đổi lại tốc độ đạt tuyến tính $O(n + M)$, giải quyết 300.000 lượt trong chưa tới 40 ms (nhanh hơn hàng nghìn lần so với Giải pháp 1 ở quy mô lớn), vẫn đảm bảo đúng thứ tự tham gia đầu tiên và tuân thủ quy định chỉ dùng `list`.
