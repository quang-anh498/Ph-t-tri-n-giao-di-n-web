"""Bài N1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong, MauGan, MoTa, ti_le_tuong_phan
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

NEN = "#faf8f0"
k = BaiKiemCss(__file__, "N1")
k.bo_khung(tieu_de="Nhóm yoga Sen Sớm")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.nhom("Chuyển CSS ra tệp ngoài")
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css()
k.mau_hex()
k.nhom("Hiển thị giữ như trang cũ")
k.quy_tac("body", {"font-family": DanhSachPhong("Verdana", "sans-serif", can_co_san=False), "line-height": "1.6",
                   "color": "#333333", "background-color": NEN}, "Thân trang giữ phông, chiều cao dòng, màu chữ, màu nền cũ")
k.quy_tac("h1", {"color": "#1b5e20"}, "Tiêu đề trang giữ màu cũ")
k.quy_tac("h2", {"color": MauGan("rgb(39, 104, 71)", 1)},
          "Tiêu đề mục giữ màu trình duyệt tính từ hsl(150, 45%, 28%) (mã HEX lệch 1 đơn vị mỗi kênh vẫn được)")
k.quy_tac("strong", {"color": "#8b0000"}, "Giờ tập (strong) giữ màu cũ")
k.quy_tac("blockquote", {"font-style": "italic", "background-color": "rgba(27, 94, 32, 0.08)"},
          "Câu trích giữ chữ nghiêng và nền trong suốt cũ")
k.nhom("Chân trang dễ đọc hơn")
dat_tuong_phan = MoTa(lambda g: (ti_le_tuong_phan(g, NEN) or 0) >= 4.5,
                      f"một màu đạt tỷ lệ tương phản từ 4,5 : 1 trên nền {NEN} (gray chỉ đạt 3,71 : 1)")
k.quy_tac("footer", {"color": dat_tuong_phan, "text-align": "center"}, "Chân trang: căn giữa, màu chữ đạt tương phản từ 4,5 : 1")
k.ket_luan()
