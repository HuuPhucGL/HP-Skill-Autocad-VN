# -*- coding: utf-8 -*-
"""Ban ve mau - nhom Thi cong, Ho so, Day hoc (so lieu GIA DINH). Ngay viet: 10/12/2026"""
import math
from dung_chung import *
GD = "GIẢ ĐỊNH"

def bien_phap(d):
    d.fig("TỔNG MẶT BẰNG THI CÔNG", 200, can=("dim", "note"))
    d.pl([(0, 0), (20000, 0), (20000, 30000), (0, 30000)], True, "RANH"); d.hrect(5000, 8000, 15000, 24000, "nhat")
    d.line(-3000, 0, 23000, 0, "THAY"); d.line(-3000, -6000, 23000, -6000, "THAY"); d.txt(5000, -3500, "ĐƯỜNG HIỆN HỮU", 2.5)
    d.rect(8000, 0, 12000, 400, "KYHIEU"); d.hrect(1000, 2000, 4500, 6000, "soi"); d.rect(15500, 2000, 19500, 6000, "CAT"); d.rect(15500, 25000, 19500, 29000, "CAT")
    d.circ(3000, 16000, 600, "THIETBI"); d.circ(3000, 16000, 9000, "KHUAT")
    d.dim((3000, 16000), (12000, 16000), (7500, 17500), "R=9000 (THEO THÔNG SỐ CẨU)"); d.dim((0, 0), (20000, 0), (10000, -8500)); d.dim((20000, 0), (20000, 30000), (23500, 15000))
    d.note((10000, 200), ["CỔNG RA VÀO + BIỂN BÁO"]); d.note((2750, 4000), ["BÃI VẬT LIỆU"]); d.note((17500, 4000), ["LÁN TRẠI - KHO"]); d.note((17500, 27000), ["NHÀ VỆ SINH TẠM"]); d.note((3000, 16000), ["CẨU THÁP (NHÀ THẦU CHỌN)"]); d.note((10000, 16000), ["CÔNG TRÌNH"]); d.bac(-6000, 28000)

def coppha(d):
    d.fig("MẶT BẰNG BỐ TRÍ CHỐNG SÀN", 50, can=("dim", "note"))
    d.rect(0, 0, 5000, 4500, "CAT")
    for x in range(500, 5000, 1000):
        d.line(x, 0, x, 4500, "THAY")
        for y in range(500, 4500, 1000): d.circ(x, y, 60, "THIETBI")
    d.dim((500, 0), (1500, 0), (1000, -600), "@1000 (THEO TÍNH TOÁN)"); d.dim((0, 0), (5000, 0), (2500, -1300)); d.dim((5000, 500), (5000, 1500), (5600, 1000), "@1000"); d.cat(-500, 2000, 5500, 2000, "1")
    d.note((1500, 1500), ["CÂY CHỐNG (CATALOGUE HỆ CỐP PHA)"]); d.note((2500, 4000), ["XÀ GỒ CHÍNH"])
    d.fig("MẶT CẮT 1-1 HỆ CHỐNG", 25, can=("dim", "hatch", "note"))
    d.hrect(-200, 3000, 4700, 3120, "btct"); d.rect(-200, 2990, 4700, 3000, "THAY"); d.hrect(-500, -150, 5000, 0, "btct")
    for x in range(300, 4700, 1000):
        d.rect(x - 40, 0, x + 40, 2850, "CAT"); d.rect(x - 50, 2850, x + 50, 2990, "THAY")
    d.line(300, 1500, 4300, 1500, "THAY")
    d.dim((300, 0), (1300, 0), (800, -500), "1000"); d.dim((4700, 0), (4700, 3000), (5200, 1500)); d.cao_do(5400, 3120, "+3.120")
    d.note((2000, 3060), ["SÀN BTCT ĐỔ TẠI CHỖ"]); d.note((800, 1400), ["CÂY CHỐNG + GIẰNG NGANG"]); d.note((1300, 2920), ["XÀ GỒ + VÁN KHUÔN"])

def hoan_cong(d):
    d.fig("MẶT BẰNG TẦNG 1 - HOÀN CÔNG", 100, can=("dim", "note")); mb_nha(d)
    for x, y, n in ((2400, 0, "1"), (1600, 4500, "2")):
        R = 450; pts = [(x + R * math.cos(math.radians(a)) * (1.25 if a % 60 else 1), y + R * math.sin(math.radians(a)) * (1.25 if a % 60 else 1)) for a in range(0, 360, 30)]
        d.pl(pts, True, "KYHIEU"); d.pl([(x + 700, y + 400), (x + 1100, y + 400), (x + 900, y + 750)], True, "KYHIEU"); d.txt(x + 830, y + 450, n, 2.2, "KYHIEU", own=True); d._vc(x + 680, y + 380, x + 1120, y + 770, "tam giác sửa đổi " + n)
    d.note((2400, 300), ["CỬA CHÍNH THỰC TẾ 1850 (THIẾT KẾ 1800)"]); d.note((1600, 4500), ["DỊCH TƯỜNG TRỤC 2 +50 THEO THỰC TẾ"])
    d.txt(-2000, 10500, "HOÀN CÔNG", 6, "KYHIEU")
    d.fig("BẢNG SỬA ĐỔI", 1, can=(), loai="bang")
    d.bang(0, 0, [("SỐ", 12), ("NỘI DUNG", 70), ("NGÀY", 24), ("CĂN CỨ", 40)], [("1", "CỬA CHÍNH RỘNG 1850", "10/12/2026", "BIÊN BẢN HIỆN TRƯỜNG (" + GD + ")"), ("2", "DỊCH TƯỜNG TRỤC 2 +50", "10/12/2026", "BIÊN BẢN HIỆN TRƯỜNG")])

def do_boc(d):
    d.fig("MẶT BẰNG ĐÁNH DẤU VÙNG BÓC TƯỜNG", 100, can=("dim", "note")); mb_nha(d)
    d.rect(1500, -400, 3300, 400, "KYHIEU"); d.note((2400, -300), ["PHẦN TRỪ CỬA Đ1 1.80x2.40"]); d.note((0, 6000), ["TƯỜNG 220 TRỤC A ĐÃ BÓC"])
    d.fig("BẢNG KHỐI LƯỢNG TƯỜNG XÂY", 1, can=(), loai="bang")
    d.bang(0, 0, [("STT", 10), ("HẠNG MỤC", 50), ("DIỄN GIẢI", 90), ("ĐV", 12), ("KL", 18)],
        [("1", "TƯỜNG 220 TRỤC A", "=9.00 x 3.60 x 0.22", "M³", "7.13"), ("2", "TƯỜNG 220 TRỤC 1", "=5.00 x 3.60 x 0.22", "M³", "3.96"), ("", "TRỪ CỬA Đ1", "=-1.80 x 2.40 x 0.22", "M³", "-0.95"), ("", "TỔNG", "=SUM", "M³", "10.14")])
    d.txt(0, -40, "ĐỊNH MỨC ÁP DỤNG: HỎI ANH TRƯỚC KHI TÍNH. KHỐI LƯỢNG 2 SỐ LẺ, CÓ CÔNG THỨC (" + GD + ")", 2.5)

def shop_chung(d):
    d.fig("QUY TRÌNH SHOP DRAWING - SƠ ĐỒ", 50, can=("note",), loai="sodo")
    for i, t in enumerate(["1. KHẢO SÁT MẪU", "2. TÁCH BLOCK", "3. KIỂM DIMLFAC", "4. ĐỌC ĐIỂM CĂN", "5. GHÉP HÌNH", "6. DÀN TRANG + IN THỬ"]):
        hop(d, (i % 3) * 3000, -(i // 3) * 1800, 2400, 900, [t])
        if i % 3: mui_ten(d, (i % 3) * 3000 - 600, -(i // 3) * 1800 + 450, (i % 3) * 3000, -(i // 3) * 1800 + 450)
    d.pl([(7200, -0), (7200, -450), (1200, -450), (1200, -900)], lop="ONG")
    d.note((1200, 450), ["CHẠY ACCORECONSOLE TRÊN BẢN SAO"]); d.note((7200, -1350), ["KIỂM CHỨNG BẰNG PDF + PNG"])
    d.fig("VÍ DỤ CHI TIẾT GHÉP PROFILE", 5, can=("dim", "hatch", "note"))
    d.hrect(-300, 0, 0, 400, "gach"); d.hrect(5, 50, 71, 350, "nhom"); d.hrect(76, 100, 163, 300, "nhom"); d.hrect(116, 300, 124, 500, "dac")
    d.dim((5, 350), (71, 350), (38, 430)); d.dim((76, 100), (163, 100), (120, 30)); d.dim((0, 0), (5, 0), (2, -60))
    d.note((38, 200), ["KHUNG BAO (BLOCK MẪU)"]); d.note((120, 200), ["CÁNH (BLOCK MẪU)"]); d.note((120, 450), ["KÍNH"]); d.note((-150, 200), ["TƯỜNG"])

def phoi_hop(d):
    d.fig("CHỒNG BỘ MÔN KT - KC - MEP", 100, can=("dim", "note")); mb_nha(d, xam=True)
    d.rect(-110, 4390, 5110, 4610, "CAT"); d.line(-500, 4500, 5500, 4500, "ONG"); d.sym("den", 2500, 4500)
    R = 450; pts = [(2500 + R * math.cos(math.radians(a)) * (1.25 if a % 60 else 1), 4500 + R * math.sin(math.radians(a)) * (1.25 if a % 60 else 1)) for a in range(0, 360, 30)]
    d.pl(pts, True, "KYHIEU")
    d.note((1200, 4500), ["VĐ1: ỐNG THOÁT XUYÊN DẦM D2"]); d.note((2900, 4800), ["VĐ2: ĐÈN TRÙNG DẦM"])
    d.fig("DANH SÁCH VẤN ĐỀ PHỐI HỢP", 1, can=(), loai="bang")
    d.bang(0, 0, [("SỐ", 12), ("VỊ TRÍ", 30), ("NỘI DUNG", 70), ("BỘ MÔN", 20), ("ĐỀ XUẤT", 50)], [("VĐ1", "TRỤC 2/A-B", "ỐNG THOÁT XUYÊN DẦM D2", "KC-N", "ĐỔI TUYẾN / CHỪA LỖ"), ("VĐ2", "TRỤC 2", "ĐÈN TRÙNG DẦM", "KT-Đ", "DỊCH ĐÈN 300")])

def bai_tap(d):
    d.fig("ĐỀ BÀI MẪU - CẦU THANG CHỮ U", 1, can=(), loai="bang")
    d.bang(0, 0, [("MỤC", 40), ("NỘI DUNG", 120)], [("SKILL", "skill_cau_thang"), ("SỐ LIỆU", "CAO TẦNG 3600, VẾ 1000, RỘNG BẬC 260 (" + GD + ")"), ("YÊU CẦU", "MẶT BẰNG 1/25, MẶT CẮT 1/25, CHI TIẾT BẬC 1/5"), ("NỘP", "FILE DWG + PDF A3")])
    d.fig("PHIẾU NHẬN XÉT BÀI VẼ", 1, can=(), loai="bang")
    d.bang(0, 0, [("TIÊU CHÍ (CHECKLIST)", 80), ("ĐIỂM", 18), ("NHẬN XÉT", 80)],
        [("SỐ BẬC x CAO BẬC = CAO TẦNG", "2/2", "ĐÚNG 24x150"), ("NÉT CẮT / NÉT THẤY", "1/2", "NÉT CẮT CHƯA ĐẬM"), ("HATCH VẬT LIỆU", "1/2", "THIẾU HATCH BẢN THANG"), ("KÝ HIỆU MẶT CẮT, CAO ĐỘ", "2/2", ""), ("CHÚ THÍCH, KÍCH THƯỚC", "1/2", "CHỮ ĐÈ KÍCH THƯỚC"), ("TỔNG", "7/10", "SỬA 3 LỖI RỒI NỘP LẠI")])

SPECS = {
 "skill_bien_phap_thi_cong": ("Tổng mặt bằng thi công", bien_phap), "skill_coppha_gian_giao": ("Biện pháp cốp pha - chống", coppha),
 "skill_hoan_cong": ("Bản vẽ hoàn công", hoan_cong), "skill_do_boc_khoi_luong_tu_cad": ("Đo bóc khối lượng từ CAD", do_boc),
 "skill_shop_drawing_chung": ("Quy trình shop drawing", shop_chung), "skill_phoi_hop_bo_mon": ("Phối hợp bộ môn", phoi_hop),
 "skill_bai_tap_hoc_vien": ("Đề bài - phiếu chấm học viên", bai_tap),
}
