# Nhật ký rà soát CSS – Xưởng nến thơm Sáp Ong

| Đoạn mã (dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| `main { width: 90%; margin: 0 auto; }` (CSS gốc dòng 37–40; bản sửa dòng 45–48) | Giữ | Đúng ý 3: nội dung chính rộng 90% và căn giữa. | Chromium DevTools, viewport 1280 px: `main` rộng 1152 px, lề trái 64 px; viewport 390 px: rộng 351 px, lề trái 19,5 px. |
| `font-family: 'Raleway', Arial, sans-serif` và màu chữ thân bài | Giữ | Đúng ý 1: chữ thường dùng Raleway; màu chữ thân bài giữ nguyên. | Kiểu tính toán trong Chromium: `font-family` bắt đầu bằng Raleway; màu chữ `rgb(47, 42, 34)`. |
| `font-size: 17px` trong `body` và các cỡ `px` ở `.site-name`, `h1`, `h2`, `h3`, `.badge`, `footer` | Sửa | Đơn vị `px` cố định khiến chữ chuyển sang `rem` và không đặt cỡ chữ gốc cố định bằng px. | Mô phỏng cỡ chữ gốc trình duyệt 24 px trong Chromium: CSS cũ vẫn cho body 17 px, h1 32 px, footer 14 px. CSS sửa cho body 24 px, h1 48 px, footer 21 px. |
| `width: 100%; padding: 1.5rem; border: 2px solid ...` trong `.product-card`| Sửa | Mô hình `content-box` cộng padding và border vào ngoài 100%, làm thẻ rộng hơn `main` và gây kéo ngang trên điện thoại. | Viewport 390 px với CSS cũ: `main` 351 px nhưng thẻ 403 px, `documentElement.scrollWidth` 423 px. Sau sửa `border-box`: thẻ 351 px và `scrollWidth` 390 px. |
| `.badge { z-index: 9999; }` | Loại bỏ | Giá trị quá cao không cần thiết có thể khiến nhãn nổi lên trên các lớp giao diện khác; nhãn vẫn được định vị ở góc phải nhờ `position: absolute`, `top` và `right`. | Kiểm tra kiểu tính toán sau sửa: `.badge` có `z-index: auto`; `header` có `z-index: 1000`, vì vậy lớp đầu trang được ưu tiên khi cuộn. |
| `header { position: sticky; top: 0; }` | Giữ và chỉnh | Giữ hành vi dính ở mép trên theo ý 5; tăng `z-index` từ 1 lên 1000 để header nằm trên nội dung khi cuộn. | Chromium sau cuộn 700 px: `header.getBoundingClientRect().top = 0`; kiểu tính toán `z-index: 1000`. |
| `.product-card { width: 100%; ... }` | Giữ và chỉnh | Giữ thẻ trắng, có viền, kín bề ngang `main`; quy tắc `box-sizing: border-box` mới bảo đảm padding và viền nằm trong 100% chiều rộng. | Viewport 1280 px: `main` và thẻ đều rộng 1152 px. Viewport 390 px: cả hai đều rộng 351 px, không tràn ngang. |
| `footer { font-size: 14px; }` | Sửa | Cỡ chữ chân trang cũng cần tăng theo cài đặt của người dùng, không được giữ cố định bằng px. | Mô phỏng cỡ chữ gốc 24 px: footer tăng từ 14 px ở CSS cũ lên 21 px ở CSS sửa (`0.875rem`). |

## Phạm vi và giới hạn kiểm chứng

- Đã chạy trang trong Chromium với viewport 390 px và 1280 px; đo `scrollWidth`, kích thước/vị trí `main`, thẻ sản phẩm và kiểu tính toán.
- Đã mô phỏng cỡ chữ mặc định lớn bằng cách đặt cỡ chữ gốc của tài liệu thành 24 px để kiểm tra các giá trị `rem`.
- Đã cuộn trang 700 px và kiểm tra `header` bằng `getBoundingClientRect()` cùng `z-index`.
- Đã phân tích cú pháp CSS bằng `tinycss2`: không phát hiện lỗi cú pháp ở các quy tắc hoặc khai báo CSS.
- Chưa gửi được HTML/CSS tới W3C Validator và chưa thao tác trực tiếp mục Cỡ chữ của Chrome trong giao diện người dùng ở phiên kiểm tra này.
- Không sửa `index.html`.