## N2. Thẻ món đúng số đo của bản thiết kế

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức:V bốn lớp của hộp, `padding`, `margin` viết gọn, viền từng cạnh, `box-sizing`, căn giữa khối (Lesson 02); `rem` (Lesson 01)

**Bối cảnh.** Bếp cơm hộp Nồi Đất nhờ một bạn thiết kế vẽ thẻ món cho thực đơn trưa. Bản vẽ ghi số đo đến từng cạnh: thẻ rộng 320 px tính cả viền, vạch màu đất nung ở cạnh trái. Lần trước người dựng trang đặt đúng `width` mà thẻ vẫn rộng hơn bản vẽ, vạch trái thì mất; chị chủ bếp so từng thẻ với bản vẽ và trả về hai lần.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Viết `css/style.css` để ba thẻ món đúng bản vẽ dưới (1rem = 16 px ở cỡ chữ mặc định). Không sửa HTML, không thêm lớp.

| Phần | Số đo của bản vẽ |
|---|---|
| Thẻ `.dish-card` | Rộng 320 px tính đến viền, nằm giữa phần tử cha, cách thẻ sau 24 px; đệm trên 16, phải 20, dưới 24, trái 20; viền 1 px liền `#d8cfc4`, riêng cạnh trái 6 px liền `#b4532a`; bo góc 10 px |
| Tên món `.dish-name` | Lề trên 0, lề dưới 8 px |
| Dòng giá `.dish-price` | Lề 0 |

Số đo viết bằng `rem` (trừ viền và bo góc giữ `px`); `padding` viết gọn một dòng.

Bề rộng 320 px là số đo cố định của bản vẽ (viết `20rem`), không dùng `max-width` (bài đọc Lesson 02 chỉ giới thiệu, bài tập buổi này chưa dùng). Vì vậy khi đổi Cỡ chữ của Chrome sang Lớn, `20rem` thành 400 px và thẻ rộng hơn khung 390 px của điện thoại: ở bài này đó là điều được chấp nhận, và yêu cầu "không cuộn ngang" chỉ xét ở Cỡ chữ Trung bình.

Tệp phát: `N2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** `css/style.css` và `tra_loi.md` gồm bảng dưới, đo ở chế độ thiết bị 390 px (hình hộp ở ngăn Computed), và hai câu: nếu bỏ quy tắc `box-sizing`, thẻ rộng bao nhiêu và vì sao; vì sao ở Cỡ chữ Lớn thẻ rộng hơn khung 390 px.

| Đo trên thẻ "Cơm cá kho tộ" | Số đo |
|---|---|
| Bề rộng tính đến viền | 320 px |
| Bề rộng vùng nội dung | ... |
| Lề trái, lề phải | ... |
| Chiều cao tính đến viền | ... |
| Bề rộng thẻ tính đến viền khi Cỡ chữ Lớn (tải lại trang) | ... |

**Tự kiểm.** Trong thư mục `N2`, chạy `python kiem_tra.py`.
