# Phân tích và thiết kế: thiết bị dùng chung

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `shared_devices` | `logins`: list các tuple `(account, device)`; `limit`: int | Dictionary `{device: list tài khoản khác nhau}` có ít nhất `limit` tài khoản | Ném `ValueError("Ngưỡng phải từ 2 trở lên")` nếu `limit < 2`; trả `{}` nếu không có thiết bị đáng ngờ |
| `suspicious_accounts` | `logins`: list các tuple `(account, device)`; `limit`: int | List tài khoản không trùng, theo thứ tự xuất hiện lần đầu trong kết quả `shared_devices` | Trả `[]` nếu không có tài khoản đáng ngờ; ném `ValueError` nếu `limit < 2` |
| `alert_lines` | `logins`: list các tuple `(account, device)`; `limit`: int | List chuỗi cảnh báo cho từng thiết bị đáng ngờ | Trả `["Không có thiết bị đáng ngờ"]` nếu không có thiết bị đáng ngờ; ném `ValueError` nếu `limit < 2` |

## 2. Chạy tay shared_devices(logins, 3)

| Lượt | Cặp đã gặp | Tài khoản theo thiết bị |
|---|---|---|
| 1 | KH001 - DEV-A1 | DEV-A1: [KH001] |
| 2 | KH002 - DEV-B7 | DEV-A1: [KH001]; DEV-B7: [KH002] |
| 3 | KH003 - DEV-A1 | DEV-A1: [KH001, KH003]; DEV-B7: [KH002] |
| 4 | KH001 - DEV-A1 (trùng) | DEV-A1: [KH001, KH003]; DEV-B7: [KH002] |
| 5 | KH004 - DEV-A1 | DEV-A1: [KH001, KH003, KH004]; DEV-B7: [KH002] |
| 6 | KH005 - DEV-C3 | DEV-A1: [KH001, KH003, KH004]; DEV-B7: [KH002]; DEV-C3: [KH005] |
| 7 | KH002 - DEV-C3 | DEV-A1: [KH001, KH003, KH004]; DEV-B7: [KH002]; DEV-C3: [KH005, KH002] |
| 8 | KH006 - DEV-B7 | DEV-A1: [KH001, KH003, KH004]; DEV-B7: [KH002, KH006]; DEV-C3: [KH005, KH002] |
| 9 | KH005 - DEV-B7 | DEV-A1: [KH001, KH003, KH004]; DEV-B7: [KH002, KH006, KH005]; DEV-C3: [KH005, KH002] |
## 3. Khóa tuple và kiểm tra đăng nhập lại

- Trong hàm shared_devices, sử dụng tuple: `pair = (account, device)`
- Tuple này đại diện cho một cặp tài khoản và thiết bị.
- Sử dụng tuple làm phần tử của set giúp kiểm tra một tài khoản đã đăng nhập trên thiết bị đó hay chưa.
- Nếu cặp chưa xuất hiện, thêm vào seen và thêm tài khoản vào danh sách của thiết bị.
- Nếu cặp đã xuất hiện, bỏ qua để không đếm trùng.
- Một tài khoản đăng nhập trên hai thiết bị khác nhau vẫn được tính riêng cho từng thiết bị.

## 4. So sánh list và set các cặp

| Tiêu chí | List | Set |
|---|---|---|
| Kiểm tra phần tử đã tồn tại | O(n) | O(1) trung bình |
| Thêm phần tử | O(1) trung bình | O(1) trung bình |
| Tự loại bỏ phần tử trùng | Không | Có |
| Giữ thứ tự thêm vào | Có | Không đảm bảo thứ tự |
| Phù hợp với bài toán | Không tối ưu khi dữ liệu lớn | Phù hợp để kiểm tra đăng nhập trùng |

## 5. Vị trí kiểm tra limit

Kiểm tra limit ngay đầu hàm shared_devices

Lý do:

- Ngăn ngưỡng không hợp lệ trước khi xử lý dữ liệu.
- Tránh thực hiện các phép tính không cần thiết.
- Đảm bảo thông báo lỗi đúng yêu cầu.
- Kể cả khi logins rỗng, ngưỡng không hợp lệ vẫn phải gây ra ValueError.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `shared_devices(LOGINS, 3)` | DEV-A1 và DEV-B7 | Đúng |
| Đăng nhập lặp lại cùng tài khoản, cùng thiết bị | Không đếm tài khoản trùng | Đúng |
| `suspicious_accounts(LOGINS, 2)` | `["KH001", "KH003", "KH004", "KH002", "KH006", "KH005"]` | Đúng |
| `suspicious_accounts([], 2)` | `[]` | Đúng sau khi sửa vị trí khởi tạo `result` |
| `shared_devices([], 2)` | `{}` | Đúng sau khi sửa vị trí khởi tạo `result` |
| `shared_devices(LOGINS, 1)` | `ValueError("Ngưỡng phải từ 2 trở lên")` | Đúng |
| `alert_lines(LOGINS, 3)` | `["Thiết bị DEV-A1: 3 tài khoản (KH001, KH003, KH004)", "Thiết bị DEV-B7: 3 tài khoản (KH002, KH006, KH005)"]` | Đúng |
| Dữ liệu 400.000 lượt đăng nhập | 50.000 thiết bị, mỗi thiết bị có 4 tài khoản khác nhau; hoàn thành dưới 3 giây | Cần kiểm tra lại sau tối ưu |

## 7. Độ phức tạp

- `n` là tổng số lượt đăng nhập.
- `d` là số thiết bị khác nhau.
- `u` là tổng số cặp tài khoản - thiết bị khác nhau.
- `a` là tổng số tài khoản xuất hiện trong các thiết bị đáng ngờ.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `shared_devices` | O(n + u + d), trung bình O(n) | O(u + d) |
| `suspicious_accounts` | O(n + u + d + a), trung bình O(n + a) | O(u + d + a) |
| `alert_lines` | O(n + u + d + a), trung bình O(n + a) | O(u + d + a) |git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/toanhoinon207/HN_K25_CNTT2_IT301_Session15_Ex11.git
git push -u origin main