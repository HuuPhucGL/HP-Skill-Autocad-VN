# -*- coding: utf-8 -*-
"""Ban ve mau - nhom Canh quan, Ha tang, Thuy loi, Quy hoach - Dia chinh (so lieu GIA DINH). Ngay viet: 10/12/2026"""
import math
from dung_chung import *
GD = "GIẢ ĐỊNH"

def san_vuon(d):
    d.fig("MẶT BẰNG SÂN VƯỜN", 100, can=("dim", "hatch", "note"))
    d.pl([(0, 0), (8000, 0), (8000, 10000), (0, 10000)], True, "RANH"); d.hrect(0, 6000, 8000, 10000, "nhat"); d.txt(3000, 8000, "NHÀ", 3)
    d.hrect(500, 0, 3500, 6000, "luoi"); d.hrect(3500, 0, 4700, 6000, "da"); d.hrect(4700, 500, 7500, 5500, "co")
    d.circ(6100, 3000, 800, "CAT"); d.cao_do(2000, 3000, "+0.050"); d.cao_do(6100, 1200, "+0.150"); d.sym("phieu", 4100, 300)
    d.mui_t = mui_ten(d, 2000, 5000, 2000, 4000, "KYHIEU"); d.txt(2150, 4400, "i=1%", 2.5, "KYHIEU")
    d.dim((0, 0), (500, 0), (250, -900)); d.dim((500, 0), (3500, 0), (2000, -900)); d.dim((3500, 0), (4700, 0), (4100, -900)); d.dim((4700, 0), (8000, 0), (6350, -900)); d.dim((0, 0), (8000, 0), (4000, -1700))
    d.dim((0, 0), (0, 6000), (-900, 3000)); d.bac(9500, 9000); d.cat(-500, 3000, 8500, 3000, "1")
    d.note((2000, 1500), ["SÂN ĐỖ XE LÁT GẠCH 400x400"]); d.note((4100, 2000), ["LỐI ĐI ĐÁ TỰ NHIÊN"]); d.note((6800, 4800), ["THẢM CỎ"]); d.note((6100, 3800), ["BỒN CÂY TRÒN D1600"]); d.note((4100, 300), ["HỐ THU NƯỚC"])
    d.fig("MẶT CẮT 1-1 SÂN", 20, can=("dim", "hatch", "note"))
    lop_cat(d, 0, 0, 1500, [(50, "da", "GẠCH LÁT 50"), (30, "vua", "VỮA LÓT 30"), (100, "bt", "BÊ TÔNG LÓT 100"), (150, "cat", "CÁT ĐẦM CHẶT 150"), (200, "dat", "ĐẤT TỰ NHIÊN")])
    d.hrect(1500, -350, 1600, 150, "bt"); d.cao_do(400, 0, "+0.050")

def trong_cay(d):
    d.fig("MẶT BẰNG TRỒNG CÂY", 100, can=("dim", "note"))
    d.pl([(0, 0), (8000, 0), (8000, 10000), (0, 10000)], True, "RANH"); d.rect(0, 6000, 8000, 10000, "NEN")
    for x, y in ((1000, 1000), (1000, 5000), (7000, 1000)):
        d.circ(x, y, 900, "THAY"); d.circ(x, y, 100, "THIETBI")
        for a in range(0, 360, 45): d.line(x + 150 * math.cos(math.radians(a)), y + 150 * math.sin(math.radians(a)), x + 800 * math.cos(math.radians(a)), y + 800 * math.sin(math.radians(a)), "THAY")
    for x in range(2500, 6001, 700): d.circ(x, 5300, 300, "THAY")
    d.hrect(4700, 500, 7500, 4000, "co")
    d.dim((0, 1000), (1000, 1000), (500, -900)); d.dim((1000, 1000), (7000, 1000), (4000, -900)); d.dim((1000, 0), (1000, 5000), (-900, 2500)) if False else d.dim((0, 1000), (0, 5000), (-900, 3000))
    d.note((1000, 5000), ["C1 - CÂY BÓNG MÁT"]); d.note((4600, 5300), ["C2 - CÂY BỤI (HÀNG RÀO)"]); d.note((6000, 2000), ["THẢM CỎ"]); d.bac(9500, 9000)
    d.fig("BẢNG THỐNG KÊ CÂY XANH", 1, can=(), loai="bang")
    d.bang(0, 0, [("KÝ HIỆU", 18), ("TÊN CÂY", 40), ("QUY CÁCH", 72), ("ĐƠN VỊ", 16), ("SỐ LƯỢNG", 20)],
        [("C1", "CÂY BÓNG MÁT", "H=3-4M, D GỐC 10CM (" + GD + ")", "CÂY", "3"), ("C2", "CÂY BỤI", "H=0.6M", "CÂY", "6"), ("TC", "THẢM CỎ", "CỎ LÁ GỪNG", "M²", "9.80")])
    d.txt(0, -32, "SỐ LƯỢNG ĐẾM TỰ ĐỘNG TỪ BLOCK, DIỆN TÍCH THẢM TỪ HATCH (2 SỐ LẺ)", 2.5)

def ho_ca(d):
    d.fig("MẶT BẰNG HỒ CÁ", 50, can=("dim", "note"))
    d.rect(0, 0, 5000, 3000, "CAT"); d.rect(200, 200, 4800, 2800, "THAY"); d.hatch([(200, 200), (3600, 200), (3600, 2800), (200, 2800)], "nuoc", vien=False)
    for x in (3600, 4000, 4400): d.line(x, 200, x, 2800, "CAT")
    d.sym("bom", 4600, 500); d.sym("phieu", 1900, 1500); d.line(1900, 1500, 3800, 1500, "ONG")
    d.dim((0, 3000), (5000, 3000), (2500, 3600)); d.dim((3600, 3000), (4800, 3000), (4200, 3300)); d.dim((5000, 0), (5000, 3000), (5600, 1500))
    d.note((1900, 1500), ["ĐÁY THU (XẢ ĐÁY)"]); d.note((4200, 2000), ["LỌC 3 NGĂN (THEO NHÀ CUNG CẤP)"]); d.note((4600, 500), ["BƠM (CATALOGUE)"]); d.cat(-900, 1000, 6300, 1000, "1")
    d.fig("MẶT CẮT 1-1 HỒ CÁ", 25, can=("dim", "hatch", "note"))
    d.hrect(-200, -1400, 0, 200, "btct"); d.hrect(3600, -1400, 3800, 200, "btct"); d.hrect(-200, -1600, 3800, -1400, "btct"); d.hrect(-200, -1700, 3800, -1600, "bt")
    d.hrect(0, -1400, 3600, -1395, "chongtham"); d.hrect(0, -1395, 3600, -200, "nuoc", vien=False); d.hrect(-1000, -1800, -200, 200, "dat", vien=False)
    d.cao_do(4000, 200, "+0.200"); d.cao_do(4000, -200, "MNTK -0.200"); d.cao_do(4000, -1400, "-1.400")
    d.dim((3800, -1400), (3800, 200), (4600, -600)); d.dim((3800, -1600), (3800, -1400), (4300, -1500))
    d.note((1800, -1397), ["CHỐNG THẤM (THEO HỆ CHỌN)"]); d.note((-100, -500), ["THÀNH BTCT (KẾT CẤU CẤP)"]); d.note((1800, -1650), ["BÊ TÔNG LÓT"]); d.note((1800, -800), ["NƯỚC"])

def tuoi(d):
    d.fig("MẶT BẰNG HỆ TƯỚI", 100, can=("dim", "note"))
    d.pl([(0, 0), (8000, 0), (8000, 6000), (0, 6000)], True, "RANH"); d.hrect(500, 500, 7500, 5500, "co")
    d.line(0, 3000, 7500, 3000, "ONG"); d.sym("van_khu", 1500, 3000); d.sym("van_khu", 5000, 3000); d.sym("dong_ho", 300, 3000)
    for x in (1500, 3000, 4500, 6000, 7400):
        for y in (600, 5400): d.sym("bec", x, y); d.line(x, 3000, x, y, "ONG")
    d.dim((1500, 600), (3000, 600), (2250, -800)); d.dim((3000, 600), (4500, 600), (3750, -800)); d.dim((7400, 600), (7400, 5400), (8800, 3000))
    d.note((4000, 3000), ["ỐNG CHÍNH (ĐƯỜNG KÍNH THEO TÍNH TOÁN)"]); d.note((1500, 5400), ["BÉC TƯỚI (BÁN KÍNH THEO CATALOGUE)"]); d.note((300, 3000), ["NGUỒN NƯỚC + ĐỒNG HỒ"]); d.chu_giai(9500, 5500)
    d.fig("SƠ ĐỒ NGUYÊN LÝ TƯỚI", 50, can=("note",), loai="sodo")
    hop(d, 0, 0, 1200, 800, ["NGUỒN"]); hop(d, 2000, 0, 1200, 800, ["BƠM"]); hop(d, 4000, 0, 1200, 800, ["LỌC"]); hop(d, 6000, 900, 1200, 800, ["VAN KHU 1"]); hop(d, 6000, -900, 1200, 800, ["VAN KHU 2"])
    mui_ten(d, 1200, 400, 2000, 400); mui_ten(d, 3200, 400, 4000, 400); mui_ten(d, 5200, 400, 6000, 1300); mui_ten(d, 5200, 400, 6000, -500)
    hop(d, 2000, 1800, 1600, 700, ["BỘ ĐIỀU KHIỂN"]); d.line(3600, 2150, 6600, 2150, "DAY"); d.line(6600, 2150, 6600, 1700, "DAY")
    d.note((6600, 1300), ["KHU 1: THẢM CỎ"]); d.note((6600, -500), ["KHU 2: CÂY BỤI (NHỎ GIỌT)"])

def tuyen_duong(d):
    d.fig("BÌNH ĐỒ TUYẾN", 2000, can=("dim", "note"))
    pts = [(0, 0), (120000, 24000), (240000, 16000), (400000, 48000)]
    d.pl(pts, lop="TRUC")
    for (a, b) in zip(pts, pts[1:]):
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang) * 3500, math.cos(ang) * 3500
        d.line(a[0] + nx, a[1] + ny, b[0] + nx, b[1] + ny, "CAT"); d.line(a[0] - nx, a[1] - ny, b[0] - nx, b[1] - ny, "CAT")
    for i, x in enumerate(range(0, 400001, 100000)):
        y = 0 if x == 0 else (24000 * x / 120000 if x <= 120000 else (24000 - 8000 * (x - 120000) / 120000 if x <= 240000 else 16000 + 32000 * (x - 240000) / 160000))
        d.line(x, y - 6000, x, y + 6000, "KYHIEU"); d.txt(x - 4000, y + 8000, "Km0+%03d" % (x // 1000), 2.0, "KYHIEU")
    d.txt(120000, 48000, "Đ1", 3, "KYHIEU"); d.txt(240000, 40000, "Đ2", 3, "KYHIEU")
    d.dim((0, -20000), (400000, -20000), (200000, -30000), "L = 400 M"); d.bac(440000, 60000)
    d.note((60000, 12000), ["TIM TUYẾN (KỸ SƯ CẤP)"]); d.note((320000, 32000), ["MÉP ĐƯỜNG B=7M (" + GD + ")"])
    d.fig("BẢNG YẾU TỐ CONG", 1, can=(), loai="bang")
    d.bang(0, 0, [("ĐỈNH", 16), ("GÓC CHUYỂN", 26), ("R (M)", 18), ("T (M)", 18), ("K (M)", 18)], [("Đ1", "14°", "200", "24.56", "48.87"), ("Đ2", "18°", "150", "23.76", "47.12")])
    d.txt(0, -24, "SỐ LIỆU ĐƯỜNG CONG DO KỸ SƯ THIẾT KẾ CẤP (" + GD + ")", 2.5)
    d.fig("TRẮC DỌC TUYẾN (NGANG 1/2000, ĐỨNG 1/100)", 1000, can=("note",), loai="trac")
    trac_doc(d, ["C0", "C1", "C2", "C3", "C4", "C5"], [5.2, 5.8, 6.4, 5.9, 6.6, 7.1], [5.5, 5.9, 6.3, 6.4, 6.7, 7.0], [80] * 5, 500, 10000, 4.0)
    d.note((100000, 23000), ["ĐƯỜNG ĐỎ THIẾT KẾ"]); d.note((60000, 18000), ["ĐƯỜNG TỰ NHIÊN"])
    d.fig("TRẮC NGANG ĐIỂN HÌNH", 100, can=("dim", "hatch", "note"))
    d.hatch([(-5500, 0), (-3500, 0), (3500, 0), (5500, 0), (6500, -800), (-6500, -800)], "cat")
    d.hrect(-3500, 0, 3500, 300, "bt"); d.line(-8000, -500, 8000, -500, "THAY")
    for a, b in ((-5500, -3500), (-3500, 0), (0, 3500), (3500, 5500)): d.dim((a, 300), (b, 300), ((a + b) / 2, 1300))
    d.txt(-2500, 600, "i=2%", 2.5); d.txt(1500, 600, "i=2%", 2.5); d.line(0, -800, 0, 1000, "TRUC")
    d.note((0, 150), ["KẾT CẤU ÁO ĐƯỜNG (XEM CHI TIẾT)"]); d.note((5000, -400), ["NỀN ĐẮP ĐẦM CHẶT"]); d.note((-4500, 0), ["LỀ ĐƯỜNG"])

def ao_duong(d):
    d.fig("CHI TIẾT KẾT CẤU ÁO ĐƯỜNG", 10, can=("dim", "hatch", "note"))
    lop_cat(d, 0, 0, 1500, [(50, "dac", "BÊ TÔNG NHỰA HẠT MỊN 5CM"), (70, "bt", "BÊ TÔNG NHỰA HẠT TRUNG 7CM"), (150, "soi", "CẤP PHỐI ĐÁ DĂM LOẠI I 15CM"), (180, "soi", "CẤP PHỐI ĐÁ DĂM LOẠI II 18CM"), (300, "cat", "NỀN ĐẦM CHẶT")])
    d.txt(0, 100, "CÁC LỚP, ĐỘ DÀY: KỸ SƯ TÍNH (" + GD + ")", 2.5)
    d.fig("CHI TIẾT BÓ VỈA - ĐAN RÃNH", 10, can=("dim", "hatch", "note"))
    d.hatch([(0, 0), (180, 0), (180, 300), (150, 330), (0, 330)], "bt"); d.hrect(-400, 0, 0, 80, "bt"); d.hrect(-500, -150, 330, 0, "bt"); d.hrect(-600, -250, 400, -150, "cat")
    d.hrect(180, 230, 1200, 330, "da"); d.hrect(180, 130, 1200, 230, "vua")
    d.dim((0, 330), (180, 330), (90, 450)); d.dim((180, 0), (180, 330), (300, 165)) if False else d.dim((0, 0), (0, 330), (-150, 165)); d.dim((-400, 80), (0, 80), (-200, 200))
    d.note((90, 150), ["BÓ VỈA BT ĐÚC SẴN 180x330"]); d.note((-200, 40), ["ĐAN RÃNH 400"]); d.note((700, 280), ["GẠCH LÁT VỈA HÈ"]); d.note((-100, -75), ["BÊ TÔNG LÓT MÓNG"])

def thoat_nuoc_ht(d):
    d.fig("MẶT BẰNG TUYẾN CỐNG", 1000, can=("dim", "note"))
    d.line(0, 0, 160000, 0, "THAY"); d.line(0, 12000, 160000, 12000, "THAY"); d.line(0, 3000, 160000, 3000, "ONG")
    for i, x in enumerate(range(0, 160001, 40000)): d.sym("ho_ga", x, 3000); d.txt(x - 1500, 7500, "HG%d" % (i + 1), 2.2, "THIETBI")
    for x in (20000, 60000, 100000, 140000): mui_ten(d, x - 4000, 1500, x + 4000, 1500, "KYHIEU")
    d.dim((0, 3000), (40000, 3000), (20000, -8000), "40M"); d.dim((0, 0), (0, 12000), (-6000, 6000), "B=12M")
    d.note((80000, 3000), ["CỐNG TRÒN (D, i THEO TÍNH THỦY LỰC)"]); d.note((160000, 3000), ["CỬA XẢ"]); d.bac(175000, 10000)
    d.fig("TRẮC DỌC CỐNG (NGANG 1/1000, ĐỨNG 1/50)", 1000, can=("note",), loai="trac")
    trac_doc(d, ["HG1", "HG2", "HG3", "HG4", "HG5"], [6.0, 6.05, 6.1, 6.0, 5.95], [4.8, 4.68, 4.56, 4.44, 4.32], [40] * 4, 1000, 20000, 4.0, ("HỐ GA", "KHOẢNG CÁCH (m)", "CAO ĐỘ MẶT ĐẤT", "CAO ĐỘ ĐÁY CỐNG"))
    d.note((20000, 15000), ["ĐÁY CỐNG i=0.3% (" + GD + ")"]); d.note((50000, 41000), ["MẶT ĐẤT"])
    d.fig("CHI TIẾT HỐ GA", 20, can=("dim", "hatch", "note"))
    d.hrect(-220, -1500, 0, 0, "gach"); d.hrect(1000, -1500, 1220, 0, "gach"); d.hrect(-320, -1700, 1320, -1500, "btct"); d.hrect(-220, 0, 1220, 120, "btct")
    d.hrect(-420, -1800, 1420, -1700, "bt"); d.circ(500, -1200, 150, "CAT")
    d.dim((0, -1500), (1000, -1500), (500, -2100)); d.dim((1220, -1500), (1220, 0), (1500, -750)); d.dim((1320, -1700), (1320, -1500), (1700, -1600))
    d.note((-110, -700), ["THÀNH XÂY GẠCH 220"]); d.note((500, 60), ["NẮP ĐAN BTCT"]); d.note((500, -1600), ["ĐÁY BTCT"]); d.note((500, -1200), ["ỐNG CỐNG"])

def san_nen(d):
    d.fig("MẶT BẰNG SAN NỀN LƯỚI Ô VUÔNG", 200, can=("dim", "note"))
    z = [[5.2, 5.4, 5.7, 5.9], [5.1, 5.3, 5.6, 5.8], [4.9, 5.2, 5.4, 5.6]]; ztk = 5.40
    for i in range(4): d.line(i * 10000, 0, i * 10000, 20000, "THAY")
    for j in range(3): d.line(0, j * 10000, 30000, j * 10000, "THAY")
    for j in range(3):
        for i in range(4):
            h = ztk - z[j][i]; d.txt(i * 10000 + 300, j * 10000 + 2200, "%.2f" % z[j][i], 2.0); d.txt(i * 10000 + 300, j * 10000 + 600, ("+" if h >= 0 else "") + "%.2f" % h, 2.0, "KYHIEU")
    d.pl([(13300, 0), (15000, 10000), (16700, 20000)], lop="RANH")
    d.dim((0, 0), (10000, 0), (5000, -3000)); d.dim((0, 0), (30000, 0), (15000, -5500)); d.dim((0, 0), (0, 20000), (-4000, 10000))
    d.note((15000, 10000), ["ĐƯỜNG RANH ĐÀO ĐẮP (H=0)"]); d.note((20300, 12200), ["CAO ĐỘ TỰ NHIÊN"]); d.note((20300, 10600), ["CAO ĐỘ THI CÔNG (+ĐẮP/-ĐÀO)"])
    d.txt(0, 24000, "CAO ĐỘ THIẾT KẾ SAN NỀN +5.40 (" + GD + ")", 2.5)
    d.fig("BẢNG KHỐI LƯỢNG ĐÀO ĐẮP", 1, can=(), loai="bang")
    d.bang(0, 0, [("Ô", 12), ("DIỆN TÍCH (M²)", 28), ("H TB ĐẮP (M)", 26), ("H TB ĐÀO (M)", 26), ("ĐẮP (M³)", 22), ("ĐÀO (M³)", 22)],
        [("1", "100.00", "0.18", "0.00", "18.00", "0.00"), ("2", "100.00", "0.05", "0.05", "5.00", "5.00"), ("...", "", "", "", "", ""), ("TỔNG", "600.00", "", "", "=SUM", "=SUM")])
    d.txt(0, -42, "EXCEL CÓ CÔNG THỨC, LÀM TRÒN 2 SỐ LẺ; PHƯƠNG PHÁP: LƯỚI Ô VUÔNG", 2.5)

def cau_nho(d):
    d.fig("BỐ TRÍ CHUNG CỐNG HỘP - CHÍNH DIỆN", 50, can=("dim", "hatch", "note"))
    d.hrect(-300, -300, 2300, 0, "btct"); d.hrect(-300, 2000, 2300, 2300, "btct"); d.hrect(-300, 0, 0, 2000, "btct"); d.hrect(2000, 0, 2300, 2000, "btct")
    d.hrect(-400, -400, 2400, -300, "bt"); d.hrect(-3000, 2300, 5000, 2800, "cat"); d.hrect(-3000, -800, -400, 2300, "dat", vien=False)
    d.cao_do(2600, -0.0, "ĐÁY +0.000"); d.cao_do(2600, 2800, "MẶT ĐƯỜNG +2.800")
    d.dim((0, 0), (2000, 0), (1000, -900), "KHẨU ĐỘ 2000"); d.dim((2300, 0), (2300, 2000), (3900, 1000)); d.dim((-300, -300), (-300, 0), (-900, -150))
    d.note((1000, 2150), ["BẢN NẮP BTCT (KỸ SƯ CẦU TÍNH)"]); d.note((-150, 1000), ["TƯỜNG CỐNG BTCT"]); d.note((1000, -350), ["BÊ TÔNG LÓT"]); d.note((4000, 2550), ["ĐẤT ĐẮP"])
    d.fig("MẶT BẰNG CỐNG HỘP", 100, can=("dim", "note"))
    d.rect(0, 0, 2600, 12000, "CAT"); d.rect(300, 0, 2300, 12000, "KHUAT"); d.pl([(0, 0), (-1500, -1500)], lop="CAT"); d.pl([(2600, 0), (4100, -1500)], lop="CAT"); d.pl([(0, 12000), (-1500, 13500)], lop="CAT"); d.pl([(2600, 12000), (4100, 13500)], lop="CAT")
    d.dim((0, 12000), (2600, 12000), (1300, 14500)); d.dim((2600, 0), (2600, 12000), (5000, 6000), "L=12000"); d.note((-750, -750), ["TƯỜNG CÁNH"]); d.note((1300, 6000), ["DÒNG CHẢY"])

def kenh(d):
    d.fig("MẶT CẮT NGANG KÊNH ĐIỂN HÌNH", 50, can=("dim", "hatch", "note"))
    d.hatch([(-3000, 1500), (-1500, 1500), (-500, 0), (500, 0), (1500, 1500), (3000, 1500), (3000, 1800), (1300, 1800), (300, 300), (-300, 300), (-1300, 1800), (-3000, 1800)], "dat", vien=True)
    d.hatch([(-500, 0), (500, 0), (1500, 1500), (1430, 1500), (440, 80), (-440, 80), (-1430, 1500), (-1500, 1500)], "bt")
    d.hrect(-440, 80, 440, 1000, "nuoc", vien=False) if False else d.line(-1100, 1000, 1100, 1000, "ONG")
    d.cao_do(1800, 1000, "MNTK"); d.cao_do(-2500, 1800, "BỜ KÊNH")
    d.dim((-500, 0), (500, 0), (0, -600), "B=1000"); d.dim((1500, 0), (1500, 1500), (2800, 750)); d.txt(900, 600, "m=0.67", 2.5)
    d.note((-1000, 750), ["LÁT MÁI BÊ TÔNG 80 (" + GD + ")"]); d.note((2200, 1650), ["BỜ ĐẤT ĐẮP"]); 
    d.fig("TRẮC DỌC KÊNH (NGANG 1/2000, ĐỨNG 1/100)", 1000, can=("note",), loai="trac")
    trac_doc(d, ["K0", "K1", "K2", "K3"], [3.5, 3.4, 3.3, 3.25], [2.0, 1.95, 1.9, 1.85], [100] * 3, 500, 10000, 1.0, ("TÊN CỌC", "KHOẢNG CÁCH (m)", "CAO ĐỘ BỜ", "CAO ĐỘ ĐÁY KÊNH"))
    d.note((75000, 9500), ["ĐÁY KÊNH i=0.05%"]); mui_ten(d, 25000, 5000, 75000, 5000, "KYHIEU")

def tram_bom(d):
    d.fig("MẶT BẰNG TRẠM BƠM", 50, can=("dim", "hatch", "note"))
    tuong(d, 0, 0, 6000, 0); tuong(d, 0, 5000, 6000, 5000, ho=[(2500, 3700)]); tuong(d, 0, -110, 0, 5110); tuong(d, 6000, -110, 6000, 5110)
    d.hrect(-2500, 500, -110, 4500, "nuoc");
    for y in (1500, 3500): d.sym("bom", 2000, y); d.line(-1500, y, 1700, y, "ONG"); d.line(2300, y, 4500, y, "ONG"); d.sym("van", 3200, y); d.sym("van", 4000, y)
    d.line(4500, 1500, 4500, 3500, "ONG"); d.line(4500, 2500, 6500, 2500, "ONG"); d.sym("tu_dien", 5300, 4500)
    d.dim((0, 5110), (6000, 5110), (3000, 5700)); d.dim((6000, 0), (6000, 5000), (6600, 2500)); d.dim((2000, 1500), (2000, 3500), (1200, 2500))
    d.note((-1300, 1000), ["BỂ HÚT"]); d.note((2000, 1500), ["BƠM 1 (CHẠY) - CATALOGUE"]); d.note((2000, 3500), ["BƠM 2 (DỰ PHÒNG)"]); d.note((3200, 1500), ["VAN 1 CHIỀU + VAN CHẶN"]); d.note((5300, 4500), ["TỦ ĐIỆN"]); d.chu_giai(8500, 4800)
    d.fig("SƠ ĐỒ CÔNG NGHỆ TRẠM BƠM", 50, can=("note",), loai="sodo")
    hop(d, 0, 0, 1500, 1000, ["BỂ HÚT"]); hop(d, 2500, 1200, 1200, 700, ["BƠM 1"]); hop(d, 2500, -900, 1200, 700, ["BƠM 2"]); hop(d, 5000, 0, 1500, 1000, ["ỐNG ĐẨY CHUNG"])
    mui_ten(d, 1500, 500, 2500, 1550); mui_ten(d, 1500, 500, 2500, -550); mui_ten(d, 3700, 1550, 5000, 500); mui_ten(d, 3700, -550, 5000, 500)
    d.note((4300, 1050), ["VAN 1 CHIỀU + VAN CHẶN MỖI NHÁNH"])

def mang_cap_nuoc(d):
    d.fig("MẶT BẰNG MẠNG CẤP NƯỚC", 1000, can=("dim", "note"))
    d.line(0, 0, 120000, 0, "ONG"); d.line(0, 0, 0, 60000, "ONG"); d.line(60000, 0, 60000, 60000, "ONG"); d.line(120000, 0, 120000, 60000, "ONG")
    for x, y in ((0, 0), (60000, 0), (120000, 0)): d.sym("van", x, y)
    for x, y in ((0, 30000), (60000, 30000), (120000, 30000)): d.sym("tru_ch", x + 3000, y)
    d.sym("dong_ho", -6000, 0); d.line(-6000, 0, 0, 0, "ONG")
    d.dim((0, -5000), (60000, -5000), (30000, -12000), "60M"); d.dim((60000, -5000), (120000, -5000), (90000, -12000), "60M"); d.dim((130000, 0), (130000, 60000), (138000, 30000))
    d.note((30000, 0), ["ỐNG CHÍNH (D THEO TÍNH THỦY LỰC)"]); d.note((-6000, 0), ["ĐIỂM ĐẤU NỐI + ĐỒNG HỒ"]); d.note((63000, 30000), ["TRỤ CỨU HỎA (THEO THIẾT KẾ PCCC DUYỆT)"]); d.chu_giai(150000, 60000)
    d.fig("CHI TIẾT HỐ VAN", 20, can=("dim", "hatch", "note"))
    d.hrect(-220, -1200, 0, 0, "gach"); d.hrect(1200, -1200, 1420, 0, "gach"); d.hrect(-220, -1350, 1420, -1200, "btct"); d.hrect(-220, 0, 1420, 100, "btct")
    d.line(-1000, -800, 2200, -800, "ONG"); d.sym("van", 600, -800); d.rect(500, -1200, 700, -900, "THAY")
    d.dim((0, -1200), (1200, -1200), (600, -1800)); d.dim((1420, -1200), (1420, 0), (1700, -600)); d.dim((1420, -1200), (1420, -800), (1950, -1000))
    d.note((600, -800), ["VAN CHẶN"]); d.note((600, -1050), ["GỐI ĐỠ"]); d.note((600, 50), ["NẮP HỐ VAN"]); d.note((-110, -500), ["THÀNH GẠCH 220"])

def xu_ly(d):
    d.fig("SƠ ĐỒ CÔNG NGHỆ XỬ LÝ NƯỚC THẢI", 50, can=("note",), loai="sodo")
    for i, t in enumerate(["BỂ TÁCH MỠ", "BỂ ĐIỀU HÒA", "BỂ THIẾU KHÍ", "BỂ HIẾU KHÍ", "BỂ LẮNG", "BỂ KHỬ TRÙNG"]):
        hop(d, i * 2200, 0, 1700, 900, [t]);
        if i: mui_ten(d, i * 2200 - 500, 450, i * 2200, 450)
    mui_ten(d, 6 * 2200 - 500, 450, 6 * 2200 + 500, 450); d.txt(6 * 2200 + 600, 400, "XẢ RA", 2.5)
    hop(d, 6600, -1800, 1700, 800, ["MÁY THỔI KHÍ"]); d.line(7450, -1000, 7450, 0, "DAY")
    d.pl([(8800, 0), (8800, -600), (4400, -600), (4400, 0)], lop="KHUAT"); d.note((6600, -600), ["HỒI LƯU BÙN"])
    d.txt(0, 1800, "CÔNG NGHỆ, KÍCH THƯỚC BỂ THEO THUYẾT MINH ĐƯỢC DUYỆT (" + GD + ")", 2.5)
    d.fig("MẶT CẮT DỌC CHUỖI BỂ", 50, can=("dim", "hatch", "note"))
    x = 0
    for w, mn in ((1500, -300), (2000, -350), (2000, -400), (2500, -450)):
        d.hrect(x - 200, -3000, x, 300, "btct"); d.line(x, mn, x + w, mn, "ONG"); x += w
    d.hrect(x - 200, -3000, x, 300, "btct") if False else d.hrect(x, -3000, x + 200, 300, "btct"); d.hrect(-200, -3200, x + 200, -3000, "btct")
    d.cao_do(x + 500, 300, "+0.300"); d.cao_do(x + 500, -3000, "-3.000")
    d.dim((0, -3000), (1500, -3000), (750, -3700)); d.dim((1500, -3000), (3500, -3000), (2500, -3700)); d.dim((x + 200, -3000), (x + 200, 300), (x + 1700, -1350))
    d.note((750, -300), ["MỰC NƯỚC BỂ (TỰ CHẢY)"]); d.note((4000, -3100), ["ĐÁY BTCT (KẾT CẤU)"])

def phan_lo(d):
    d.fig("BẢN ĐỒ QUY HOẠCH PHÂN LÔ", 500, can=("dim", "note"))
    d.pl([(0, 0), (100000, 0), (100000, 60000), (0, 60000)], True, "RANH"); d.hrect(0, 26000, 100000, 39000, "nhat")
    d.line(0, 17000, 100000, 17000, "RANH"); d.line(0, 43000, 100000, 43000, "RANH")
    for i in range(20):
        x = i * 5000; d.rect(x, 0, x + 5000, 20000, "CAT"); d.rect(x, 40000, x + 5000, 60000, "CAT")
        d.txt(x + 1000, 10000, "L%02d" % (i + 1), 2.0); d.txt(x + 1000, 51000, "L%02d" % (i + 21), 2.0)
    d.dim((0, 0), (5000, 0), (2500, -6000)); d.dim((100000, 26000), (100000, 39000), (108000, 32500), "ĐƯỜNG 13M"); d.dim((100000, 0), (100000, 20000), (108000, 10000))
    d.note((50000, 17000), ["CHỈ GIỚI XÂY DỰNG (LÙI 3M - " + GD + ")"]); d.note((70000, 26000), ["CHỈ GIỚI ĐƯỜNG ĐỎ"]); d.note((30000, 23000), ["DẢI CÂY XANH 6M"]); d.bac(115000, 55000)
    d.fig("BẢNG CƠ CẤU SỬ DỤNG ĐẤT", 1, can=(), loai="bang")
    d.bang(0, 0, [("LOẠI ĐẤT", 50), ("DIỆN TÍCH (M²)", 30), ("TỶ LỆ (%)", 22)], [("ĐẤT Ở (40 LÔ)", "4000.00", "66.67"), ("ĐẤT GIAO THÔNG", "1300.00", "21.67"), ("ĐẤT CÂY XANH", "700.00", "11.67"), ("TỔNG", "6000.00", "100.00")])
    d.txt(0, -40, "DIỆN TÍCH TỰ TÍNH TỪ POLYLINE KÍN, KIỂM TRA TỔNG KHÉP", 2.5)

def dia_chinh(d):
    P = [(0, 0), (18500, 1200), (19300, 25400), (-800, 24100)]
    d.fig("SƠ ĐỒ THỬA ĐẤT SỐ 125, TỜ 12", 200, can=("dim", "note"))
    d.pl(P, True, "RANH")
    for i, (x, y) in enumerate(P): d.circ(x, y, 250, "KYHIEU"); d.txt(x + 400, y + 400, str(i + 1), 2.5, "KYHIEU")
    for i in range(4):
        a, b = P[i], P[(i + 1) % 4]; L = math.hypot(b[0] - a[0], b[1] - a[1]) / 1000; d.txt((a[0] + b[0]) / 2 + 600, (a[1] + b[1]) / 2 - 1500, "%.2f" % L, 2.2)
    d.txt(5000, 13000, "THỬA 125 - ODT", 3); d.txt(5000, 10500, "S = 466.10 M²", 2.5); d.bac(25000, 24000)
    d.note((19300, 25400), ["MỐC RANH (TỌA ĐỘ VN-2000)"])
    d.dim(P[0], P[1], (9000, -3000)) if False else d.dim((0, 0), (18500, 0), (9250, -4000))
    d.fig("BẢNG TỌA ĐỘ ĐỈNH THỬA", 1, can=(), loai="bang")
    d.bang(0, 0, [("ĐIỂM", 14), ("X (M)", 34), ("Y (M)", 34), ("CẠNH (M)", 22)], [("1", "1350000.00", "550000.00", "18.54"), ("2", "1350001.20", "550018.50", "24.21"), ("3", "1350025.40", "550019.30", "20.14"), ("4", "1350024.10", "549999.20", "24.11")])
    d.txt(0, -40, "HỆ VN-2000, KINH TUYẾN TRỤC: THEO ĐƠN VỊ ĐO (" + GD + "). TRỤC X TRẮC ĐỊA = Y AUTOCAD", 2.5)

def trich_do(d):
    P = [(0, 0), (12000, 0), (12500, 8000), (12200, 20000), (0, 20500), (-300, 9000)]
    d.fig("SƠ ĐỒ TRÍCH ĐO TÁCH THỬA", 200, can=("dim", "note"))
    d.pl(P, True, "RANH"); d.line(-300 + 0, 9000, 12500, 8000, "KHUAT")
    for i, (x, y) in enumerate(P): d.circ(x, y, 250, "KYHIEU"); d.txt(x + 400, y + 400, str(i + 1), 2.5, "KYHIEU")
    d.txt(3000, 4000, "THỬA 125A: S = 105.45 M²", 2.5); d.txt(3000, 14000, "THỬA 125B: S = 146.88 M²", 2.5)
    d.dim((0, 0), (12000, 0), (6000, -3000)); d.dim((12500, 8000), (12200, 20000), (16000, 14000))
    d.note((6100, 8500), ["ĐƯỜNG TÁCH THỬA"]); d.bac(17000, 20000)
    d.fig("BẢNG SO SÁNH DIỆN TÍCH", 1, can=(), loai="bang")
    d.bang(0, 0, [("HẠNG MỤC", 48), ("EXCEL GAUSS (M²)", 32), ("AUTOCAD (M²)", 28), ("CHÊNH (M²)", 22)], [("THỬA 125A", "105.45", "105.45", "0.00"), ("THỬA 125B", "146.88", "146.88", "0.00"), ("TỔNG / GCN", "252.33", "252.30 (GCN - GIẢ ĐỊNH)", "+0.03")])

SPECS = {
 "skill_san_vuon": ("Sân vườn", san_vuon), "skill_trong_cay": ("Trồng cây", trong_cay), "skill_ho_ca_tieu_canh": ("Hồ cá Koi", ho_ca),
 "skill_tuoi_cay": ("Hệ tưới tự động", tuoi), "skill_tuyen_duong": ("Tuyến đường", tuyen_duong), "skill_ket_cau_ao_duong": ("Kết cấu áo đường", ao_duong),
 "skill_thoat_nuoc_ha_tang": ("Thoát nước hạ tầng", thoat_nuoc_ht), "skill_san_nen": ("San nền", san_nen), "skill_cau_nho": ("Cống hộp chui", cau_nho),
 "skill_kenh_muong": ("Kênh mương", kenh), "skill_tram_bom": ("Trạm bơm", tram_bom), "skill_mang_cap_nuoc": ("Mạng cấp nước", mang_cap_nuoc),
 "skill_xu_ly_nuoc_thai": ("Trạm xử lý nước thải", xu_ly), "skill_quy_hoach_phan_lo": ("Quy hoạch phân lô", phan_lo),
 "skill_ban_do_dia_chinh": ("Bản đồ địa chính", dia_chinh), "skill_trich_do_thua_dat": ("Trích đo thửa đất", trich_do),
}
