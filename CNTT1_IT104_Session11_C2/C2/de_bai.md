## C2. Khung trang co giãn của trạm xe đạp thuê

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: bố cục chất lỏng bằng `%`, `box-sizing: border-box` (Lesson 01, Session 07)

**Bối cảnh.** Trạm xe đạp thuê Bánh Gió dựng trang bằng bề rộng px cố định. Trên máy tính trang gọn gàng; trên điện thoại khách phải kéo ngang mới đọc hết từng cung đường, khối giá thuê lệch hẳn sang phải.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C2, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu C2, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu C2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`, không dùng truy vấn phương tiện:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.page` | Rộng 92% bề rộng màn hình, nằm giữa |
| `.route-card` | Rộng bằng `.page`, tính cả vùng đệm và viền, không vượt mép phải |
| `.side-note` | Rộng một nửa `.page` |

Tệp phát: `C2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở chế độ thiết bị: `.page` rộng 358.8 px ở 390 px và 1177.6 px ở 1280 px; `.side-note` rộng 179.4 px và 588.8 px; không cuộn ngang ở 390, 768, 1024 và 1280 px (tệp khởi đầu: trang rộng 996 px ở 390 px).

**Tự kiểm.** Trong thư mục `C2`, chạy `python kiem_tra.py`.
