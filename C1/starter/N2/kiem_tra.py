"""Bài N2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BoGoc, BonPhia, DoDai
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N2")
k.bo_khung(tieu_de="Cơm hộp Nồi Đất - Thực đơn trưa")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07()
k.border_box_dau_tep()
k.nhom("Thẻ món đúng số đo của bản thiết kế")
k.kieu_thang_s08(".dish-card", {"width": DoDai("20rem")}, "Thẻ món rộng 20rem (320 px tính đến viền)", so=3)
k.be_rong_ngoai(".dish-card", 320, "Bề rộng tính đến viền đúng 320 px, không cộng thêm đệm và viền", so=3)
k.canh_hop(".dish-card", "margin", {"right": "auto", "bottom": "1.5rem", "left": "auto"}, "Thẻ nằm giữa, cách thẻ sau 1.5rem", so=3)
k.canh_hop(".dish-card", "padding", {"top": "1rem", "right": "1.25rem", "bottom": "1.5rem", "left": "1.25rem"},
           "Đệm trên 1rem, trái phải 1.25rem, dưới 1.5rem", so=3)
k.canh_hop(".dish-card", "border-width", {"top": "1px", "right": "1px", "bottom": "1px", "left": "6px"},
           "Viền trái dày 6px, ba cạnh còn lại 1px (tính cả thứ tự viết)", so=3)
k.kieu_thang_s08(".dish-card", {"border-radius": BoGoc("10px")}, "Thẻ bo góc 10px", so=3)
k.kieu_thang_s08(".dish-name", {"margin": BonPhia("0 0 0.5rem")}, "Tên món: lề trên 0, lề dưới 0.5rem", so=3)
k.kieu_thang_s08(".dish-price", {"margin": BonPhia("0")}, "Dòng giá: lề 0 (đệm dưới của thẻ là khoảng trống cuối)", so=3)
k.ket_luan()
