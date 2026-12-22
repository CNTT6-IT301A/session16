# Bài 1 - Bảng giá rau củ

## Input, output

- Xem bảng: không cần input; in giá tăng dần, cùng giá theo tên.
- Thêm: nhập tên và giá; hợp lệ thì thêm, nếu tên trống/trùng hoặc giá sai thì báo lỗi và không đổi bảng.
- Đổi giá: nhập tên và giá mới; trả thông tin giá cũ/mới. Tên không có thì báo lỗi.
- Xem k món: nhập k từ 1 đến số mặt hàng; in k món rẻ nhất, sai thì báo giới hạn.
- Thoát: in số mặt hàng còn có.

Tên dò không phân biệt hoa thường. Giá phải là số nguyên 1000–500000.

## Selection sort

Chép từng cặp tên-giá. Từ đầu danh sách, tìm món nhỏ nhất trong phần chưa xếp rồi đổi lên đầu phần đó. Lặp đến hết.

```text
bắt đầu -> chép từng cặp -> chọn vị trí nhỏ nhất
  so với các phần tử phía sau -> đổi lên đầu phần chưa xếp
  còn phần tử chưa xếp? có: lặp; không: trả bản chép
```

Chạy trên mẫu (mã món ghi bằng tên):

| Sau lượt | Thứ tự |
|---|---|
| 1 | Hành lá, Cải ngọt, Cà chua, Khoai tây, Cà rốt |
| 2 | Hành lá, Cải ngọt, Cà rốt, Khoai tây, Cà chua |
| 3 | Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây |
| 4 | Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây |

So sánh luôn là `n(n-1)/2`, dù danh sách đã gần xếp vẫn phải quét phần chưa xếp để tìm món nhỏ nhất. Với n=5 là 10 lần.

Phải chép cả list con: nếu chỉ chép list ngoài, đổi giá một món sau đó có thể làm thay đổi món trong kết quả đã xếp. Nhờ chép từng cặp, bảng gốc và kết quả tách biệt.
