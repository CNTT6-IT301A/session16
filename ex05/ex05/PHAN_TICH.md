# Bài 5 - Xếp sản phẩm theo giá

## Input, output

- Xem: chọn Selection, Bubble hoặc Insertion; in sản phẩm giá tăng dần, cùng giá theo mã, rồi số lần so sánh.
- Thêm: nhập mã DMX và ba số, tên, giá nguyên 10–100000; dữ liệu sai báo lỗi, không thêm.
- Đo: tạo trước dữ liệu có seed 5 cho 500, 1000, 2000 sản phẩm; in mili giây của ba cách.
- Thoát: kết thúc chương trình.

Ba cách dùng bản sao gồm cả từng cặp con, nên lần xếp và đo không sửa danh sách gốc.

## Đếm phép so sánh

Mỗi lần so sánh hai sản phẩm được tính một lần, kể cả lần Insertion dừng vì gặp phần tử đúng vị trí.

- Selection: mỗi cặp vị trí được so, luôn `n(n-1)/2`.
- Bubble: so cặp kề nhau, dừng nếu hết lượt mà không đổi chỗ.
- Insertion: so từ phần đã xếp ngược về trước, dời sản phẩm lớn hơn sang phải.

Với mẫu 5 sản phẩm, thứ tự cuối của cả ba là DMX101, DMX102, DMX107, DMX104, DMX110. Selection cần 10, Bubble cần 9, Insertion cần 7 lần. Với 100 sản phẩm tăng dần, số lần là 4950, 99, 99; xếp ngược là 4950 cho cả ba.

Số phép so sánh giúp so thuật toán ổn định hơn thời gian vì không bị ảnh hưởng bởi máy và tác vụ đang chạy. `timeit` vẫn hữu ích để xem thời gian thực tế, nhưng dữ liệu phải được dựng trước khi bắt đầu đo.

## Đo trên máy

Đo bằng Python 3.14.5 trên máy hiện tại. Thời gian thay đổi theo máy, nhưng khi n gấp đôi trong lần đo này thì thời gian tăng khoảng 4 lần.

```text
n | selection (ms) | bubble (ms) | insertion (ms)
500 | 9.2 | 10.4 | 5.0
1000 | 37.4 | 46.9 | 20.8
2000 | 147.4 | 189.8 | 78.6
```

Đây chỉ là một lần đo nên có thể dao động; số phép so sánh ở trên phù hợp hơn để so sánh ổn định.
