# Bài 3 - Lịch suất chiếu

## Input, output

- Xem suất: chọn giờ tăng dần hoặc ghế giảm dần; in suất đã xếp và số lượt Bubble sort. Bằng khóa thì mã nhỏ trước; 0 ghế in `Hết vé`. Xếp trên bản chép để lịch gốc không đổi.
- Thêm suất: nhập mã, tên phim, giờ và số ghế. Giờ cần `HH:MM` từ 08:00 đến 23:59, ghế từ 0 đến 200. Sai dữ liệu thì báo lỗi, không thêm.
- Đặt vé: nhập mã và 1–10 vé. Mã không có, số vé sai hoặc ghế không đủ thì báo lỗi, không trừ ghế.
- Thoát: in lời chào rồi kết thúc.

Mã suất không phân biệt hoa thường. Các trường tên và mã được bỏ khoảng trắng ở hai đầu.

## Thứ tự và Bubble sort

Theo giờ, `a` đứng trước `b` nếu giờ a sớm hơn, hoặc giờ bằng nhau và mã a nhỏ hơn. Theo ghế, a đứng trước nếu còn nhiều ghế hơn, hoặc bằng ghế thì mã nhỏ hơn.
