# Trả lời bài tập S07-N2 — Thẻ món đúng số đo của bản thiết kế

## 1. Bảng số đo thẻ "Cơm cá kho tộ"

| Đo trên thẻ "Cơm cá kho tộ" | Số đo |
| --- | --- |
| Bề rộng tính đến viền | 320 px |
| Bề rộng vùng nội dung | `[Cần điền sau khi đo Computed]` |
| Lề trái, lề phải | `[Cần điền sau khi đo Computed]` |
| Chiều cao tính đến viền | `[Cần điền sau khi đo Computed]` |
| Bề rộng thẻ tính đến viền khi Cỡ chữ Lớn  | `[Cần điền sau khi đo Computed]` |

> Lưu ý: Mở DevTools (F12) → chọn thẻ `.dish-card` → tab **Computed** ở chế độ 390 px để lấy số đo thực tế từ trình duyệt.

## 2. Câu hỏi giải thích

### Câu 1: Nếu bỏ quy tắc `box-sizing: border-box`, thẻ rộng bao nhiêu và vì sao?
- Khi bỏ quy tắc `* { box-sizing: border-box; }`, trình duyệt quay về giá trị mặc định `content-box`.
- Khi đó `width: 20rem` còn `padding` và `border` sẽ được **cộng thêm** vào tổng chiều rộng tính đến viền.
  - Với `padding: 1rem 1.25rem 1.5rem`
    `320 px + 40 px + 7 px = 367 px`.

### Câu 2: Vì sao ở Cỡ chữ Lớn thẻ rộng hơn khung 390 px?
- Thẻ `.dish-card` dùng bề rộng cố định theo `rem`.
- Ở Cỡ chữ Trung bình mặc định, `1rem = 16 px` nên `20rem = 320 px`.
- Khi đổi Cỡ chữ của Chrome sang **Lớn** và tải lại trang, `20rem` tăng thành `20 × 20 px = 400 px`, vượt quá bề rộng khung `390 px` của điện thoại.
