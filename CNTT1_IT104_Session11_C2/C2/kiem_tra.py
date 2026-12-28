"""Bài C2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
Script đọc mã như đã viết. Bố cục thật (số phần tử mỗi dòng, bề rộng, cuộn ngang) xem bằng chế độ thiết bị của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C2")
k.bo_khung(tieu_de="Trạm xe đạp thuê Bánh Gió")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s11()
k.nhom("Bố cục chất lỏng")
k.kieu_thang_s10(".page", {"width": ("92%", "92vw")}, "Khung trang rộng 92% bề rộng màn hình, không còn bề rộng px cố định")
k.kieu_thang_s10(".route-card", {"box-sizing": "border-box"}, "Thẻ cung đường tính bề rộng gồm cả vùng đệm và viền (box-sizing: border-box)", so=3)
k.kieu_thang_s10(".route-card", {"width": ("100%", "auto")}, "Thẻ cung đường rộng bằng khung trang (100% hoặc để tự động)", so=3)
k.kieu_thang_s10(".side-note", {"width": "50%"}, "Khối giá thuê rộng một nửa khung trang (50%)")
k.ket_luan()
