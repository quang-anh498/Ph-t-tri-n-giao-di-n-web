# S12-B03 [Trung bình] Phần đầu trang xếp dọc và vùng chạm 44 px cho Góc Phím Chuột

- Mức độ: Trung bình (MEDIUM) · Thời gian dự kiến: 25 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: hộp linh hoạt xếp dọc (`flex-direction: column`), `gap`; liên kết dạng khối có đệm; vùng chạm (Session 09 Lesson 01, 02; Session 07)

Tệp phát: `S12_B03.zip`, giải nén rồi mở thư mục `S12_B03/bai_03` (link tải gắn trên LMS)

## 1. Bối cảnh

Góc Phím Chuột là quầy phụ kiện máy tính của hai sinh viên ở ký túc xá khu B. Khách xem trang bằng điện thoại kêu chữ menu nhỏ, bấm liên kết hay trượt sang liên kết bên cạnh. Trang đã có thẻ viewport và đã xóa bố cục cũ. Việc của bạn: trên điện thoại, phần đầu trang xếp thành cột (logo, bốn liên kết menu xếp dọc, nút Giỏ hàng), mỗi liên kết và nút là một vùng chạm cao từ 44 px. Cửa hàng, sản phẩm, giá đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đủ nội dung, tên lớp, thẻ viewport.
- `starter/css/style.css`: Bộ nhận diện và quy tắc ảnh `img`. Giữ nguyên, viết tiếp ở cuối tệp.
- `starter/images/`: 8 ảnh sản phẩm.
- `ban_giao_thiet_ke/thiet_ke.md`: bản bàn giao ba khung. Bài này dùng mục 3 và mục 4. Chỉ đọc.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_03`).
- `mau/chang_2_390.png`: ảnh mẫu kết quả.

## 3. Việc cần làm

**Vùng chạm.** Vùng chạm là vùng ngón tay bấm được, cần cao từ 44 px. Một liên kết mặc định là phần tử **nội tuyến**: đệm trên dưới vẽ nền to ra nhưng không đẩy dòng, nên vùng bấm vẫn chỉ cao bằng chữ. Đặt `display: block` thì liên kết thành một khối, đệm trên dưới cộng vào chiều cao:

| Phần | Cách tính | Số |
|---|---|---|
| Dòng cao | `line-height` 1.6 nhân cỡ chữ 16 px (1rem, kế thừa từ `body`) | 25,6 px |
| Đệm trên và dưới | `padding: 10px 12px` | 10 + 10 = 20 px |
| Vùng chạm | 25,6 + 20 | **45,6 px** |

**Đọc bản vẽ thành mã.** Khung điện thoại ghi Site Header và Main Nav "**dọc**". Hộp linh hoạt xếp dọc là `display: flex; flex-direction: column;`; khoảng cách giữa các khối vẫn là `gap`. Đây là **quy tắc gốc**: viết ngoài mọi khối `@media`.

1. Viết quy tắc `.site-header` theo dòng Site Header của mục 4 trong `thiet_ke.md`.
2. Viết quy tắc `.main-nav ul` theo dòng Main Nav.
3. Viết quy tắc `.main-nav a` theo dòng liên kết menu (liên kết là khối).
4. Viết quy tắc `.cart-link` theo dòng Cart Link.
5. Không đặt `width`, `position` cho khối nào của phần đầu trang. Thứ tự trong mỗi quy tắc: bố cục, hộp, chữ, màu.

## 4. Kết quả mong đợi

- Ở 390 px phần đầu trang ba khối, mỗi khối một dòng; bốn liên kết menu xếp dọc, mỗi liên kết rộng hết bề ngang và cao 45,6 px; nút Giỏ hàng cao 45,6 px; phần đầu trang cao khoảng 321 px.
- `python kiem_tra.py 2` báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mẫu, 390 px](mau/chang_2_390.png)

## 5. Tự kiểm trước khi nộp

1. Chạy `python kiem_tra.py 2`. Script ước chiều cao vùng chạm trên mã (đệm cộng dòng cao).
2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload") và trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
3. Chế độ thiết bị 390 px: chọn một liên kết menu trong thẻ Elements, rê chuột để đọc kích thước (bề rộng x chiều cao). Không phải cuộn ngang.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_03`.
2. Chọn Terminal > New Terminal.
3. Gõ lệnh rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py 2`; macOS thử `python3 kiem_tra.py 2`.

Lỗi thường gặp:

- Quên `display: block` cho liên kết: nền xanh nhạt vẫn hiện quanh chữ nhưng nền của các liên kết đè lên nhau. Script báo "là phần tử nội tuyến".
- Đệm `8px 12px`: vùng chạm 41,6 px, dưới 44 px. Script báo kèm cách tính.
- Viết `.site-header` hàng ngang ngay ở quy tắc gốc (thói quen viết cho máy tính): ở 390 px logo, menu, giỏ hàng chen một hàng, chữ logo gãy dòng.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S12_B03` (ví dụ `CNTT1_IT104_S12_B03`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
