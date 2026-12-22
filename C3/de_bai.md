## C3. Phiếu hẹn của tiệm sửa xe máy

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: vùng đệm, viền, lề, bo góc, căn giữa khối bằng `margin: 0 auto`, `box-sizing: border-box` (Lesson 02)

**Bối cảnh.** Tiệm sửa xe máy Vòng Bi gửi khách đường dẫn tới phiếu hẹn bảo dưỡng. Phiếu hiện là một khối trắng sát mép màn hình, chữ dính vào mép khối, mã phiếu lẫn giữa các dòng; dòng lưu ý cuối trang không ai để ý. Chủ tiệm muốn phiếu trông như tấm vé có viền nét đứt, nằm giữa màn hình, mã phiếu đóng khung.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Viết trong `css/style.css` (giữ các khai báo có sẵn):

| Bộ chọn | Hiển thị cần có |
|---|---|
| `*` (quy tắc đầu tệp) | Bề rộng tính cả đệm và viền (`border-box`) |
| `.ticket` | Rộng 90% phần tử cha, nằm giữa, cách trên dưới 1.5rem; đệm trên dưới 1rem, trái phải 1.5rem; viền 2px nét đứt `#5b6770`; bo góc 12px |
| `.ticket-code` | Đệm trên dưới 0.25rem, trái phải 0.75rem; viền 1px liền `#1d5f8a`; bo góc 4px |
| `.note` | Rộng bằng phiếu, nằm giữa; đệm trên 0.75rem, phải 1rem, dưới 0.75rem, trái 1.25rem; viền trái 4px liền `#b35c00` |

Tệp phát: `C3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở ngăn Computed, chế độ thiết bị 390 px:

| Phần tử | Kiểu tính toán |
|---|---|
| `.ticket` | `width: 336.6px`, `margin-left` và `margin-right` bằng nhau (18.7px), `padding-left: 24px`; vùng nội dung rộng 284.6 px |
| `.note` | `padding-left: 20px`, `border-left-width: 4px` |

**Tự kiểm.** Trong thư mục `C3`, chạy `python kiem_tra.py`.
