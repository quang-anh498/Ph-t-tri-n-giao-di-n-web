# S08-B02 [Dễ] Quy tắc đặt lại hộp và bộ nhận diện cho trang Đèn Đom Đóm

- Mức độ: Dễ (EASY) · Thời gian dự kiến: 20 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: bộ chọn `*` (Session 05 Lesson 03); `box-sizing`, lề mặc định của trình duyệt, đơn vị `rem` (Session 07 Lesson 01, 02)

Tệp phát: `S08_B02.zip`, giải nén rồi mở thư mục `S08_B02/bai_02` (link tải gắn trên LMS)

## 1. Bối cảnh

Trang của tiệm Đèn Đom Đóm (đèn bàn học cho sinh viên) đã nối CSS và gắn lớp. Giờ bạn mở đầu tệp CSS bằng quy tắc đặt lại hộp, để mọi khoảng cách sau này do chính bạn đặt theo bản thiết kế, không do trình duyệt đoán; rồi áp màu và phông. Tiệm, sản phẩm, câu chữ đều là hư cấu.

## 2. Bạn nhận được

- `starter/`: dự án đã có `index.html` mang đủ lớp (`site-name`, `intro`, `intro-title`, `intro-text`, `product-card`...), ba thẻ nhúng Google Fonts (Noto Sans, Quicksand), `images/`, và `css/style.css` mới có quy tắc `body` đặt nền `#faf6ee`.
- `ban_giao_thiet_ke/thiet_ke.md`: bản thiết kế (mục 3 Khởi tạo, mục 4 Các thành phần).
- `kiem_tra.py`: script tự kiểm.

## 3. Việc cần làm

1. Trước khi viết, mở trang ở chế độ thiết bị 390 px, chọn `h1`, ngăn Computed: ghi lại lề trên, lề dưới. Chọn danh sách lý do (`ul`): ghi lại đệm trái.
2. Đặt **ở đầu** `css/style.css` quy tắc:

   ```css
   * {
     box-sizing: border-box;
     margin: 0;
     padding: 0;
   }
   ```

3. Tải lại, đo lại hai phần tử ở bước 1.
4. Viết các quy tắc chữ và màu theo `thiet_ke.md` cho: `body` (thêm vào quy tắc đã có), `.site-name`, `nav a`, `.intro-title`, `.intro-text`, `h2`, `footer`. Cỡ chữ ghi bằng rem (px của bản thiết kế chia 16).
5. Chỉ chữ và màu ở bài này; không thêm lề, đệm, bề rộng.

## 4. Kết quả mong đợi

Chữ đúng màu, đúng phông, dính sát nhau và sát mép: đó là chủ ý của quy tắc `*` (lề `h1` từ 21,44 px về 0; đệm trái `ul` từ 40 px về 0, dấu đầu dòng tạm thời ra ngoài mép trái). Rendered Fonts của tên tiệm ghi Quicksand, "Network resource" (tên mặt có thể kèm "Light"). Script báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mong đợi, 390 px](mau/ket_qua_390.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script: (1) VS Code, File > Open Folder, chọn thư mục `bai_02`; (2) Terminal > New Terminal; (3) gõ lệnh dưới rồi Enter. Windows báo không có `python` thì thử `py`, macOS thử `python3`.

```text
python kiem_tra.py 2
```

- Script báo mọi mục đạt.
- Chọn tên tiệm, ngăn Computed, mục Rendered Fonts: Quicksand, Network resource.

Lỗi thường gặp:

- Đặt quy tắc `*` ở cuối tệp: quy ước của môn đặt nó ở đầu để đọc tệp thấy ngay điểm xuất phát.
- `font-size: 24px` thay cho `1.5rem`: không lớn theo khi người xem chọn cỡ chữ Lớn.
- Viết `'Quick Sand'`: không trùng tên họ trong mã nhúng, chữ hiện bằng Arial.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S08_B02` (ví dụ `CNTT1_IT104_S08_B02`). Gốc kho là các tệp trong `starter`: `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
