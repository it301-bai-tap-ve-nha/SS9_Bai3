# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | sub_choice (1 hoặc 2); nếu chọn 2 nhập thêm start_text (kiểu str) | Cách 1 in chuỗi danh sách dạng A -> B -> None và Tổng: <n> khách; Cách 2 in tối đa 3 dòng dạng <vị trí>. <mã khách> | Chọn sai menu phụ in Lựa chọn không hợp lệ.; vị trí trang sai kiểu in Lỗi: Vị trí phải là số nguyên; vị trí ngoài khoảng in Lỗi: Vị trí phải từ 1 đến <n>; danh sách rỗng khi xem trang in Lỗi: Danh sách đặt cọc đang trống |
| 2 | raw_code (kiểu str) | Đã nhận cọc của <mã>, vị trí <n>. | Mã sai dạng in Lỗi: Mã khách phải có dạng KH và 3 chữ số; mã đã tồn tại in Lỗi: Khách <mã> đã có trong danh sách |
| 3 | raw_code (kiểu str), raw_pos (kiểu str) | Đã chèn <mã> vào vị trí <k>. | Kiểm tra mã trước vị trí: mã sai hoặc trùng báo lỗi mã như chức năng 2; vị trí không phải số nguyên in Lỗi: Vị trí phải là số nguyên; vị trí ngoài 1 đến n + 1 in Lỗi: Vị trí phải từ 1 đến <n + 1> |
| 4 | raw_pos (kiểu str) | Đã hủy suất của <mã> (vị trí <k>). | Danh sách trống in Lỗi: Danh sách đặt cọc đang trống; vị trí không phải số nguyên in Lỗi: Vị trí phải là số nguyên; vị trí ngoài 1 đến n in Lỗi: Vị trí phải từ 1 đến <n> |
| Menu | choice (kiểu str) | Chạy chức năng từ 1 đến 4, chọn 5 in Đã lưu danh sách đặt cọc. Tạm biệt! rồi kết thúc | Nhập sai (chữ, số ngoài 1-5, Enter trống) in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và lặp lại |

## 2. Luồng chương trình

1. Gọi make_list() để khởi tạo danh sách liên kết đơn customers gồm 5 khách mẫu từ KH101 đến KH105.
2. Chạy vòng lặp vô hạn while True:
   - Gọi show_menu() hiển thị 5 chức năng đặt cọc.
   - Đọc lựa chọn choice người dùng nhập từ bàn phím.
   - Nếu choice là 1: gọi view_menu(customers) hỏi chọn 1 (in toàn bộ qua to_text và count) hoặc 2 (đọc vị trí bắt đầu, gọi hàm page lấy tối đa 3 khách và in từng dòng; dính ValueError thì in Lỗi: kèm thông báo).
   - Nếu choice là 2: đọc mã khách, gọi deposit(customers, raw_code) chuẩn hóa và kiểm tra trùng qua check_code rồi thêm vào cuối bằng add_last; hợp lệ thì in thông báo nhận cọc, dính ValueError thì in lỗi.
   - Nếu choice là 3: đọc mã khách và vị trí chèn, gọi prioritize(customers, raw_code, raw_pos) kiểm tra mã trước rồi mới kiểm tra vị trí từ 1 đến n + 1 bằng parse_position, sau đó gọi insert_at để chèn; hợp lệ thì in kết quả, lỗi thì in thông báo.
   - Nếu choice là 4: đọc vị trí cần hủy, gọi cancel_at(customers, raw_pos) kiểm tra danh sách có rỗng không, kiểm tra vị trí từ 1 đến n rồi gọi remove_at để gỡ khách ra; hợp lệ thì in mã khách đã hủy, lỗi thì in thông báo.
   - Nếu choice là 5: in lời chào lưu danh sách và dùng break thoát chương trình.
   - Trường hợp khác: báo lựa chọn không hợp lệ và hỏi lại.

## 3. Sơ đồ con trỏ khi chèn, hủy

Giả sử danh sách đang có 3 khách: head -> [KH101] -> [KH102] -> [KH103] -> None (tail trỏ tại KH103).

1. Chèn KH200 vào vị trí 1 (chỉ số 0, trước head):
   - Node mới KH200 đặt next trỏ tới head cũ (KH101).
   - Cập nhật head trỏ sang KH200; tail giữ nguyên ở KH103 (nếu danh sách ban đầu rỗng thì cả head và tail cùng trỏ tới node mới).
   - Kết quả: head -> [KH200] -> [KH101] -> [KH102] -> [KH103] -> None (tail tại KH103).

2. Chèn KH200 vào vị trí 2 (chỉ số 1, giữa KH101 và KH102):
   - Node mới KH200 đặt next trỏ tới KH102 (node sau của KH101).
   - Node đứng trước là KH101 đổi next trỏ sang KH200; cả head và tail đều giữ nguyên.
   - Kết quả: head -> [KH101] -> [KH200] -> [KH102] -> [KH103] -> None (tail tại KH103).

3. Chèn KH200 vào vị trí n + 1 (vị trí 4, chỉ số 3, sau tail):
   - Node mới KH200 đặt next trỏ tới None.
   - Node cuối cũ (KH103) đổi next trỏ sang KH200, đồng thời cập nhật con trỏ tail dịch sang KH200; head giữ nguyên ở KH101.
   - Kết quả: head -> [KH101] -> [KH102] -> [KH103] -> [KH200] -> None (tail tại KH200).

4. Hủy suất ở vị trí n (vị trí 3, chỉ số 2, xóa node tail KH103):
   - Node đứng ngay trước tail là KH102 đổi next từ KH103 sang None.
   - Cập nhật con trỏ tail lùi về node kế cuối KH102; head giữ nguyên ở KH101 (nếu danh sách chỉ có 1 node thì sau khi xóa cả head và tail cùng về None).
   - Kết quả: head -> [KH101] -> [KH102] -> None (tail tại KH102).

## 4. Số node đi qua và Big-O

Với n là số khách hiện có trong danh sách và k là vị trí người dùng nhập (đếm từ 1 đến n, hoặc n + 1 khi chèn cuối):

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| get(k - 1) | Đi qua k node (từ head qua k - 1 bước nhảy next để tới node thứ k) | O(n) |
| insert_at(k - 1, val) | Với k = 1 đi qua 0 node (chỉ đổi head); với k từ 2 trở lên đi qua k - 1 node để tới node đứng ngay trước vị trí chèn | O(n) |
| remove_at(k - 1) | Với k = 1 đi qua 1 node (node head); với k từ 2 trở lên đi qua k - 1 node để tới node đứng ngay trước node bị xóa | O(n) |
| page(customers, k) | Đi qua k node đầu để tới vị trí bắt đầu, sau đó đọc thêm tối đa 3 node kế tiếp (tổng tối đa k + 2 node) | O(n) |

## 5. So với list Python

- Khi chèn một khách ưu tiên vào vị trí 1 (đầu danh sách):
  - Với danh sách liên kết đơn (PreorderList): chỉ cần tạo một node mới trỏ tới head hiện tại và gán lại head sang node mới. Thao tác không phải đụng tới bất kỳ khách nào phía sau nên luôn chạy trong thời gian hằng số O(1).
  - Với list Python thông thường (gọi insert(0, value)): toàn bộ n phần tử đang nằm trong mảng liên tiếp phải dịch chuyển lùi sang phải một ô để nhường chỗ cho ô đầu tiên, làm tốn n phép chép tham chiếu với độ phức tạp O(n).