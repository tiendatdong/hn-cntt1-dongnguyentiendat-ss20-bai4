# PHÂN TÍCH VÀ THIẾT KẾ – VIETTEL POST MANIFEST CLI

## 1. Phân tích chức năng

| Chức năng     | Đầu vào                   | Đầu ra                               |
| ------------- | ------------------------- | ------------------------------------ |
| Xem bưu cục   | Danh sách bưu cục         | Tên và số bưu phẩm                   |
| Nhận bưu phẩm | Số bưu cục, mã, giờ nhận  | Thêm bưu phẩm hoặc thông báo lỗi     |
| Xem bảng kê   | Danh sách bưu cục         | Danh sách đã trộn và số phép so sánh |
| Lọc khung giờ | Giờ bắt đầu, giờ kết thúc | Các bưu phẩm trong khoảng thời gian  |

## 2. Lựa chọn cấu trúc dữ liệu

Sử dụng **List** để lưu danh sách bưu cục và danh sách bưu phẩm.

Mỗi bưu phẩm được biểu diễn bằng tuple `(giờ nhận, mã bưu phẩm)`.

Ưu điểm:

- Dễ truy cập và thêm bưu phẩm.
- Giữ được thứ tự nhận hàng tại từng bưu cục.
- Thuận tiện khi trộn các danh sách đã sắp xếp.

## 3. Thuật toán merge_two

Thuật toán sử dụng hai chỉ số `i`, `j` để duyệt hai danh sách.

Các bước:

1. Khởi tạo danh sách kết quả rỗng.
2. So sánh giờ nhận của hai phần tử hiện tại.
3. Đưa phần tử có giờ nhỏ hơn vào kết quả.
4. Nếu hai giờ bằng nhau, lấy phần tử bên trái trước.
5. Khi một danh sách hết phần tử, đưa toàn bộ phần còn lại vào kết quả.
6. Trả về danh sách mới và số phép so sánh.

## 4. Thuật toán merge_all

- Khởi tạo kết quả bằng danh sách rỗng.
- Duyệt lần lượt từng bưu cục.
- Dùng `merge_two` trộn kết quả hiện tại với danh sách của bưu cục tiếp theo.
- Cộng dồn số phép so sánh.
- Trả về bảng kê chung và tổng số phép so sánh.

### Minh họa quá trình trộn

Dữ liệu ban đầu:

- Cầu Giấy: 07:10, 08:40, 10:05
- Hà Đông: 07:10, 09:00
- Long Biên: 06:55, 08:40, 11:30

| Bước                | Kết quả sau khi trộn                                   | Số phép so sánh |
| ------------------- | ------------------------------------------------------ | --------------: |
| Trộn với Cầu Giấy   | 07:10, 08:40, 10:05                                    |               0 |
| Trộn thêm Hà Đông   | 07:10, 07:10, 08:40, 09:00, 10:05                      |               4 |
| Trộn thêm Long Biên | 06:55, 07:10, 07:10, 08:40, 08:40, 09:00, 10:05, 11:30 |              11 |

### Lưu đồ thuật toán

```text
Bắt đầu
   |
Khởi tạo result = []
   |
Duyệt từng bưu cục
   |
Trộn result với danh sách bưu phẩm
   |
Cộng số phép so sánh
   |
Còn bưu cục?
   | Có
   └──── Quay lại bước duyệt
   |
  Không
   |
Trả về result và tổng so sánh
   |
Kết thúc
```

## 5. Xử lý trường hợp cùng giờ

Trong `merge_two`, sử dụng điều kiện:

`left[i][0] <= right[j][0]`

Dấu `<=` giúp phần tử bên trái được đưa vào trước khi hai giờ bằng nhau.

Trong `merge_all`, các bưu cục được trộn theo thứ tự ban đầu. Vì vậy, khi cùng giờ, bưu phẩm của bưu cục đứng trước được ưu tiên.

## 6. Độ phức tạp

Gọi:

- `k` là số bưu cục.
- `m` là số bưu phẩm trung bình mỗi bưu cục.

Mỗi lần trộn có độ phức tạp tuyến tính theo tổng số phần tử của hai danh sách.

Với cách trộn tuần tự, tổng số phần tử phải xử lý xấp xỉ:

`m × (2 + 3 + ... + k)`

Do đó, độ phức tạp tổng quát là:

`O(m × k²)`

Bộ nhớ phụ của mỗi lần trộn tỷ lệ với số phần tử trong danh sách kết quả.

Với nhiều bưu cục, có thể cải thiện bằng cách sử dụng **Min-Heap**: đưa phần tử đầu tiên của mỗi bưu cục vào heap, mỗi lần lấy phần tử có giờ nhỏ nhất rồi bổ sung phần tử tiếp theo từ cùng bưu cục. Độ phức tạp khi đó khoảng `O(N log k)`, với `N` là tổng số bưu phẩm.

## 7. Kiểm thử

Chạy chương trình kiểm tra:

```bash
python kiem_tra.py
```

Chạy trực tiếp chương trình:

```bash
python main.py
```

Các trường hợp cần kiểm tra:

- Thêm bưu phẩm hợp lệ.
- Mã bưu phẩm trùng hoặc sai định dạng.
- Giờ nhận không hợp lệ hoặc sớm hơn bưu phẩm cuối.
- Hai bưu phẩm có cùng giờ nhận.
- Bưu cục rỗng hoặc chỉ có một bưu cục.
- Lọc khung giờ hợp lệ và không hợp lệ.
- Trộn 20 bưu cục với 40.000 bưu phẩm.
