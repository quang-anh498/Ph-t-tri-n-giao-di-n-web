"""Bài C3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BoGoc, BonPhia, DungDonVi, Vien
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C3")
k.bo_khung(tieu_de="Phiếu hẹn sửa xe Vòng Bi")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07()
k.border_box_dau_tep()
k.nhom("Mô hình hộp của phiếu hẹn")
k.quy_tac(".ticket", {"width": DungDonVi("90%"), "margin": BonPhia("1.5rem auto")},
          "Phiếu rộng 90% phần tử cha, cách trên dưới 1.5rem, nằm giữa (lề trái phải auto)")
k.quy_tac(".ticket", {"padding": BonPhia("1rem 1.5rem"), "border": Vien("2px dashed #5b6770"), "border-radius": BoGoc("12px")},
          "Phiếu: đệm trên dưới 1rem, trái phải 1.5rem; viền 2px nét đứt #5b6770; bo góc 12px")
k.quy_tac(".ticket-code", {"padding": BonPhia("0.25rem 0.75rem"), "border": Vien("1px solid #1d5f8a"), "border-radius": BoGoc("4px")},
          "Mã phiếu: đệm 0.25rem 0.75rem; viền 1px liền #1d5f8a; bo góc 4px")
k.quy_tac(".note", {"width": DungDonVi("90%"), "margin": BonPhia("0 auto")}, "Lưu ý rộng bằng phiếu, nằm giữa")
k.quy_tac(".note", {"padding": BonPhia("0.75rem 1rem 0.75rem 1.25rem"), "border-left": Vien("4px solid #b35c00")},
          "Lưu ý: đệm trên 0.75rem, phải 1rem, dưới 0.75rem, trái 1.25rem; viền trái 4px liền #b35c00")
k.ket_luan()
