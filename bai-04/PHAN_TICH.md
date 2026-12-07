# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi / biên |
|---|---|---|---|
| 1.1 Xem mọi hộ | Không nhập thêm | Mỗi hộ: mã, tên, kWh tiêu thụ và tiền điện | Hộ dùng 0 kWh vẫn hiện 0 kWh, 0đ |
| 1.2 Xem chi tiết | Mã hộ, không phân biệt hoa thường | Tiền từng bậc có sử dụng, theo thứ tự tăng dần | Mã không tồn tại báo lỗi; 0 kWh in “Tháng này không dùng điện.”; lựa chọn menu phụ khác 1/2 báo “Lựa chọn không hợp lệ.” |
| 2. Ghi chỉ số | Mã hộ và chỉ số mới dạng số nguyên | Cập nhật chỉ số mới rồi in kWh và tiền | Mã sai, chỉ số không phải số nguyên/âm, hoặc chỉ số mới thấp hơn chỉ số cũ: báo lỗi cụ thể; dữ liệu không đổi khi lỗi |
| 3. Tổng tiền | Không nhập thêm | Tổng tiền của tất cả hộ | Danh sách rỗng có tổng 0đ |
| 4. Hộ dùng nhiều nhất | Không nhập thêm | Hộ tiêu thụ nhiều nhất | Nếu bằng nhau chọn hộ đứng trước; danh sách rỗng trả về None |
| 5. Thoát | Chọn 5 | In lời chào tạm biệt và kết thúc | Lựa chọn chính ngoài 1–5 báo “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.” rồi hiện lại menu |

## 2. Luồng chương trình

1. Tạo bản sao danh sách hộ mẫu bằng `make_customers()`.
2. Hiện menu chính, đọc lựa chọn và xử lý tương ứng. Lựa chọn sai chỉ báo lỗi rồi quay lại menu.
3. Với chức năng 1, hiện menu phụ. Chọn 1 để đệ quy in danh sách hộ; chọn 2 để tìm mã hộ, lấy `breakdown()` và in từng bậc. Mã không có thì báo lỗi.
4. Với chức năng 2, gọi `update_reading()`. Nếu thành công, tính lại kWh và tiền để in kết quả; nếu có `ValueError`, in thông báo lỗi và tiếp tục menu.
5. Chức năng 3 gọi `total_bill()`. Chức năng 4 gọi `top_user()`. Chức năng 5 kết thúc vòng lặp.

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `bill(kwh, tiers)` | kWh không dương hoặc hết bảng giá: 0; nếu ở bậc cuối hoặc kWh nằm trọn trong bậc hiện tại thì tính trực tiếp | Tính tiền phần bậc hiện tại rồi gọi lại với kWh còn lại và `tiers[1:]` | Mỗi lần bỏ một bậc khỏi bảng giá hữu hạn; bậc cuối có sức chứa không giới hạn |
| `breakdown(kwh, tiers, level)` | kWh không dương hoặc hết bậc: danh sách rỗng; bậc không dùng không được thêm | Tạo dòng cho lượng điện ở bậc hiện tại, nối kết quả đệ quy cho phần còn lại với `level + 1` | Mỗi lần giảm bậc còn lại; dừng khi hết điện hoặc đến bậc cuối |
| `total_bill(customers, tiers)` | Danh sách hộ rỗng: 0 | Tiền hộ đầu cộng kết quả cho `customers[1:]` | Mỗi lần bỏ một hộ; dừng khi danh sách rỗng |
| `top_user(customers)` | Danh sách rỗng: `None`; một hộ: chính hộ đó | Tìm người đứng đầu trong phần đuôi rồi so sánh với hộ đầu. Dùng `>=` để giữ hộ trước nếu bằng nhau | Mỗi lần giảm danh sách một hộ; dừng ở danh sách rỗng hoặc một phần tử |

### Chạy tay `bill(230, TIERS)`

| Tầng gọi | kWh còn lại | Bậc | kWh tính ở bậc | Tiền bậc |
|---:|---:|---:|---:|---:|
| 1 | 230 | 1 | 50 | 50 × 1.893 = 94.650đ |
| 2 | 180 | 2 | 50 | 50 × 1.956 = 97.800đ |
| 3 | 130 | 3 | 100 | 100 × 2.271 = 227.100đ |
| 4 | 30 | 4 | 30 | 30 × 2.860 = 85.800đ |

Ở tầng 4, 30 kWh nằm trọn trong hạn mức 100 kWh của bậc 4 nên trả về trực tiếp. Tổng tiền là **505.350đ**.

## 4. Độ sâu đệ quy

`bill` đệ quy theo **số bậc cần đi qua**, không theo số kWh: 230 hay 230.000 kWh đều chỉ đi qua tối đa số bậc trong bảng. `total_bill` đệ quy theo số hộ, nên 2.000 hộ cần độ sâu xấp xỉ 2.000 lời gọi. `top_user` cũng có độ sâu tuyến tính theo số hộ. Python giới hạn độ sâu đệ quy mặc định khoảng 1.000, vì vậy danh sách 2.000 hộ có thể gây `RecursionError` nếu giữ cách cài đặt đệ quy trực tiếp này; với quy mô lớn nên dùng vòng lặp hoặc chia nhỏ dữ liệu, nhưng yêu cầu bài tập bắt buộc đệ quy.
