## N1. Dọn CSS cho trang nhóm yoga công viên

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: ba chỗ đặt CSS, tệp ngoài (Lesson 01); bốn cách viết màu, kiểu tính toán, tỷ lệ tương phản (Lesson 02)

**Bối cảnh.** Nhóm yoga Sen Sớm có trang giới thiệu do nhiều người sửa: có thẻ `style`, có `style="..."` trên thẻ, màu viết đủ kiểu tên màu, `rgb()`, `hsl()`. Nhóm sắp làm thêm trang thứ hai nên muốn mọi kiểu nằm trong một tệp chung, màu ghi một kiểu cho dễ đối chiếu. Một bác lớn tuổi phản ánh dòng chân trang xám khó đọc.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N1, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N1, 1280 px](mau/mau_1280.png)

**Yêu cầu.**

- Chuyển toàn bộ CSS sang `css/style.css` nối bằng `link`; trang không còn CSS trong trang và nội tuyến.
- Màu ghi bằng mã HEX chữ thường; riêng nền câu trích có độ trong suốt giữ `rgba()`.
- Trang hiển thị giữ nguyên như bản cũ, trừ màu chữ chân trang: đổi sang một màu xám đạt tỷ lệ tương phản từ 4,5 : 1 trên nền trang. Màu nào đạt cũng được, không cần trùng bạn khác.
- `hsl()` đổi sang HEX có thể ra số lẻ ở một kênh, nên mã HEX lệch 1 đơn vị mỗi kênh so với `rgb(...)` trình duyệt tính vẫn được chấp nhận.

Tệp phát: `N1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`.

**Đầu ra.** `index.html`, `css/style.css` và `tra_loi.md` gồm bảng dưới (đo bằng ngăn Computed trước và sau khi sửa; tỷ lệ đọc ở bảng chọn màu của DevTools):

| Phần tử | Kiểu tính toán bản cũ | Mã HEX đã viết | Kiểu tính toán bản mới |
|---|---|---|---|
| `h1` | `color: rgb(27, 94, 32)` | `#1b5e20` | `color: rgb(27, 94, 32)` |
| `h2`, `strong`, nền `body`, chân trang | ... | ... | ... |

Thêm một dòng: màu chân trang đã chọn và tỷ lệ tương phản đo được.

**Tự kiểm.** Trong thư mục `N1`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
