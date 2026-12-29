# Phiếu kết quả đo trang cũ

Họ tên: Đặng Quang Anh.
Lớp: Ks26-CNTT1.
Trình duyệt và phiên bản (chrome://version hoặc edge://version): Google Chrome 
| Việc đo (chế độ thiết bị, 390 px) | Kết quả bạn thấy |
|---|---|
| Trang cũ, chưa có thẻ viewport: thẻ Console gõ `innerWidth` (bề rộng trang dựng) | 980px |
| Sau khi thêm thẻ viewport, trước khi xóa Bố cục cũ: trang rộng bao nhiêu (gõ `document.documentElement.scrollWidth`); khối nào thò ra mép phải | 512px: các khối có kích thước/đệm ngang cố định không co kịp như (.page-layout) |
| Cùng lúc đó: chiều cao một liên kết menu và nút "Thêm vào giỏ" (rê chuột trong thẻ Elements) | Nút "Thêm vào giỏ" (.add-link): khoảng 25px; liên kết menu (.main-nav a): chữ 14px (0.875rem), dễ bị bẻ 2 dòng khi thiếu không gian |
| Sau khi làm xong bài: `innerWidth` và `document.documentElement.scrollWidth` ở 390 px | innerWidth: 390px; document.documentElement.scrollWidth: 390px |
