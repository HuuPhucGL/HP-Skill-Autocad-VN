# -*- coding: utf-8 -*-
"""Ban ve mau - nhom Kien truc, noi that, chuyen nganh nho (so lieu GIA DINH). Ngay viet: 10/12/2026"""
from dung_chung import *
GD = "SỐ LIỆU GIẢ ĐỊNH - CHỜ XÁC NHẬN"

def noi_that(d):
    d.fig("MẶT BẰNG BỐ TRÍ NỘI THẤT", 50, can=("dim", "hatch", "note")); mb_nha(d)
    d.rect(200, 1200, 1100, 3400, "THAY"); d.txt(300, 2200, "SOFA", 2.0)
    d.rect(2900, 3700, 4800, 4300, "THAY"); d.txt(3000, 3900, "TỦ BẾP 2700x600", 2.0)
    d.rect(600, 6200, 2400, 8200, "THAY"); d.txt(800, 7000, "GIƯỜNG 1800x2000", 2.0)
    d.note((650, 1600), ["SOFA 2200x900 (THEO HÀNG THẬT)"]); d.cat(-1500, 2000, 6500, 2000, "A")
    d.fig("MẶT BẰNG TRẦN", 100, can=("dim", "note")); mb_nha(d, kich_thuoc=False)
    for x, y in ((1250, 2250), (3750, 2250), (1600, 6700)): d.sym("den", x, y)
    d.rect(500, 500, 4500, 4000, "KHUAT"); d.sym("den_hat", 3500, 500)
    d.cao_do(1800, 1200, "TRẦN +3.000"); d.cao_do(1600, 7200, "TRẦN +2.900"); d.note((500, 2000), ["GIẬT CẤP TRẦN THẠCH CAO"])
    d.dim((500, 500), (4500, 500), (2500, -900)); d.chu_giai(6500, 8000)
    d.fig("MẶT BẰNG ĐIỆN NỘI THẤT", 100, can=("dim", "note")); mb_nha(d, kich_thuoc=False)
    for x, y in ((400, 400), (2700, 600), (4800, 3000), (500, 6100), (2900, 8600)): d.sym("o_cam", x, y)
    for x, y in ((1300, 300), (3000, 5100), (3500, 6800)): d.sym("cong_tac", x, y)
    d.note((400, 400), ["Ổ CẮM ĐÔI CAO 300 (" + GD + ")"]); d.dim((0, 400), (400, 400), (200, -700)); d.chu_giai(6500, 8000)

def tu_bep(d):
    d.fig("MẶT ĐỨNG TỦ BẾP", 20, can=("dim", "note"))
    d.rect(0, 0, 2700, 100, "THAY"); d.rect(0, 100, 2700, 820, "CAT"); d.rect(0, 820, 2700, 850, "CAT")
    for x in (0, 600, 1200, 2100, 2700): d.line(x, 100, x, 820, "CAT")
    d.rect(0, 1450, 2700, 2150, "CAT")
    for x in (600, 1200, 2100): d.line(x, 1450, x, 2150, "CAT")
    for x in (300, 900, 1650, 2400): d.line(x - 60, 700, x + 60, 700, "THAY"); d.line(x - 60, 1550, x + 60, 1550, "THAY")
    for x1, x2 in ((0, 600), (2100, 2700)): d.line(x1, 100, (x1 + x2) / 2, 820, "KHUAT"); d.line((x1 + x2) / 2, 820, x2, 100, "KHUAT")
    d.dimc_list = None
    for a, b in ((0, 600), (600, 1200), (1200, 2100), (2100, 2700)): d.dim((a, 2150), (b, 2150), ((a + b) / 2, 2350))
    d.dim((0, 2150), (2700, 2150), (1350, 2550))
    for a, b in ((0, 100), (100, 850), (850, 1450), (1450, 2150)): d.dim((2700, a), (2700, b), (2900, (a + b) / 2))
    d.note((300, 450), ["MDF CHỐNG ẨM PHỦ MELAMINE", "(" + GD + ")"]); d.note((1350, 835), ["MẶT ĐÁ BẾP"]); d.note((1650, 1800), ["TỦ TRÊN"])
    d.fig("MẶT CẮT TỦ BẾP", 20, can=("dim", "hatch", "note"))
    d.hrect(0, 100, 17, 820, "go"); d.hrect(17, 100, 583, 117, "go"); d.hrect(583, 100, 600, 820, "go"); d.hrect(0, 820, 620, 850, "da")
    d.hrect(-200, -100, 0, 2300, "gach"); d.hrect(0, 1450, 17, 2150, "go"); d.hrect(17, 1450, 333, 1467, "go"); d.hrect(333, 1450, 350, 2150, "go")
    d.rect(50, 0, 550, 100, "THAY")
    d.dim((0, 850), (620, 850), (310, 1000)); d.dim((0, 1450), (350, 1450), (175, 1350)); d.dim((620, 0), (620, 850), (750, 425)); d.dim((620, 850), (620, 1450), (750, 1150))
    d.note((300, 835), ["ĐÁ GRANITE DÀY 30"]); d.note((8, 400), ["VÁN 17 (" + GD + ")"]); d.note((-100, 1800), ["TƯỜNG GẠCH 220"])
    d.fig("BẢNG CẮT VÁN", 1, can=(), loai="bang")
    d.bang(0, 0, [("MÃ", 14), ("TÊN TẤM", 40), ("DÀI", 16), ("RỘNG", 16), ("DÀY", 12), ("SL", 10), ("DÁN CẠNH", 26)],
           [("T1", "HÔNG TỦ DƯỚI", "703", "583", "17", "8", "1 CẠNH"), ("T2", "ĐÁY TỦ DƯỚI", "566", "566", "17", "4", "1 CẠNH"), ("T3", "HÔNG TỦ TRÊN", "700", "333", "17", "8", "1 CẠNH"), ("T4", "CÁNH TỦ DƯỚI", "716", "596", "17", "6", "4 CẠNH")])
    d.txt(0, -45, "GHI CHÚ: KÍCH THƯỚC CẮT TRỪ CHỈ THEO QUY ĐỊNH XƯỞNG (" + GD + ")", 2.5)

def khai_trien(d):
    d.fig("MẶT BẰNG PHÒNG KHÁCH - HƯỚNG NHÌN", 100, can=("dim",))
    tuong(d, 0, 0, 4500, 0); tuong(d, 0, 6000, 4500, 6000); tuong(d, 0, -110, 0, 6110); tuong(d, 4500, -110, 4500, 6110)
    d.dim((0, 6110), (4500, 6110), (2250, 6700)); d.dim((4500, 0), (4500, 6000), (5100, 3000))
    for (x, y, n) in ((2250, 5000, "A"), (3500, 3000, "B"), (2250, 1000, "C"), (1000, 3000, "D")): d.circ(x, y, 250, "KYHIEU"); d.txt(x - 80, y - 100, n, 3, "KYHIEU")
    d.fig("KHAI TRIỂN VÁCH A", 25, can=("dim", "hatch", "note"))
    d.rect(0, 0, 4500, 3000, "CAT"); d.hatch([(1000, 0), (3500, 0), (3500, 2700), (1000, 2700)], "go", vien=True)
    d.rect(1700, 900, 2800, 1520, "THAY"); d.line(0, 2900, 4500, 2900, "THAY"); d.line(0, 100, 4500, 100, "THAY")
    for x in (1500, 2000, 2500, 3000): d.line(x, 0, x, 2700, "THAY")
    d.sym("o_cam", 2250, 500); d.cao_do(4600, 3000, "TRẦN +3.000"); d.cao_do(4600, 0, "±0.000")
    for a, b in ((0, 1000), (1000, 3500), (3500, 4500)): d.dim((a, 3000), (b, 3000), ((a + b) / 2, 3300))
    for a, b in ((0, 100), (100, 2700), (2700, 2900), (2900, 3000)): d.dim((0, a), (0, b), (-350, (a + b) / 2))
    d.note((1200, 1500), ["ỐP GỖ CÔNG NGHIỆP CHIA TẤM 500", "(" + GD + ")"]); d.note((400, 2900), ["PHÀO TRẦN"]); d.note((400, 100), ["PHÀO CHÂN TƯỜNG"]); d.note((2250, 1200), ["VỊ TRÍ TIVI"])

def bang_vl(d):
    d.fig("BẢNG VẬT LIỆU HOÀN THIỆN", 1, can=(), loai="bang")
    y = d.bang(0, 0, [("MÃ", 18), ("VẬT LIỆU", 60), ("QUY CÁCH", 40), ("MÀU", 24), ("VỊ TRÍ", 40)],
        [("SÀN-01", "GẠCH PORCELAIN", "600x600", "XÁM NHẠT", "P.KHÁCH, BẾP"), ("SÀN-02", "SÀN GỖ CÔNG NGHIỆP", "808x130x12", "SỒI", "P.NGỦ"),
         ("SÀN-03", "GẠCH CHỐNG TRƠN", "300x300", "XÁM", "WC"), ("TƯỜNG-01", "SƠN NƯỚC", "2 LÓT + 2 PHỦ", "TRẮNG", "TOÀN NHÀ"),
         ("TƯỜNG-02", "GẠCH ỐP", "300x600", "TRẮNG", "WC CAO 2700"), ("TRẦN-01", "THẠCH CAO KHUNG CHÌM", "TẤM 9MM", "TRẮNG", "TOÀN NHÀ")])
    d.txt(0, y - 8, "GHI CHÚ: MÃ, QUY CÁCH LÀ " + GD + ". MÃ NHÀ CUNG CẤP BỔ SUNG KHI CHỐT.", 2.5)
    d.fig("BẢNG HOÀN THIỆN PHÒNG", 1, can=(), loai="bang")
    d.bang(0, 0, [("PHÒNG", 40), ("SÀN", 26), ("TƯỜNG", 26), ("TRẦN", 26), ("PHÀO", 30)],
        [("P.KHÁCH + BẾP", "SÀN-01", "TƯỜNG-01", "TRẦN-01", "PHÀO 80"), ("P.NGỦ", "SÀN-02", "TƯỜNG-01", "TRẦN-01", "PHÀO 80"), ("WC", "SÀN-03", "TƯỜNG-02", "TRẦN-01", "-")])
    d.fig("MẶT BẰNG GẮN MÃ VẬT LIỆU SÀN", 100, can=("dim",)); mb_nha(d, ten_phong=False)
    for t, x, y in (("SÀN-01", 2200, 2200), ("SÀN-02", 1300, 6800), ("SÀN-03", 3800, 7800)): d.rect(x - 100, y - 150, x + 900, y + 350, "KYHIEU"); d.txt(x, y, t, 2.5, "KYHIEU")

def wc(d):
    d.fig("MẶT BẰNG WC", 25, can=("dim", "hatch", "note"))
    tuong(d, 0, 0, 1800, 0, ho=[(1000, 1700)]); tuong(d, 0, 2400, 1800, 2400); tuong(d, 0, -110, 0, 2510); tuong(d, 1800, -110, 1800, 2510)
    d.rect(200, 1700, 600, 2290, "THAY"); d.circ(400, 1800, 180, "THAY"); d.rect(1200, 1900, 1690, 2290, "THAY"); d.circ(1445, 2100, 120, "THAY")
    d.rect(110, 110, 900, 1000, "KHUAT"); d.sym("phieu", 500, 550); d.sym("phieu", 1400, 600)
    for (x, y) in ((900, 1200), (1500, 1200)): pass
    d.mui = [d.line(900, 1200, 600, 700, "KYHIEU"), d.line(1500, 1300, 1400, 750, "KYHIEU")]
    d.dimc_x = [d.dim((0, 2510), (1800, 2510), (900, 2800)), d.dim((1800, 0), (1800, 2400), (2100, 1200)), d.dim((0, 0), (1000, 0), (500, -350)), d.dim((1000, 0), (1700, 0), (1350, -350))]
    d.note((400, 2000), ["BÀN CẦU (THEO CATALOGUE)"]); d.note((1445, 2100), ["LAVABO"]); d.note((500, 550), ["PHỄU THU - DỐC 1% VỀ PHỄU"]); d.note((500, 300), ["KHU TẮM"])
    d.fig("KHAI TRIỂN VÁCH WC", 25, can=("dim", "note"))
    d.rect(0, 0, 2400, 3000, "CAT")
    for x in range(0, 2401, 300): d.line(x, 0, x, 2700, "THAY")
    for y in range(0, 2701, 600): d.line(0, y, 2400, y, "THAY")
    d.line(0, 2700, 2400, 2700, "CAT"); d.rect(1300, 800, 1800, 1300, "THAY"); d.sym("o_cam", 1550, 1450)
    d.dim((0, 3000), (2400, 3000), (1200, 3300), "8x300=2400"); d.dim((0, 0), (0, 2700), (-350, 1350), "4x600+300=2700"); d.dim((0, 2700), (0, 3000), (-350, 2850))
    d.cao_do(2500, 2700, "+2.700 HẾT ỐP"); d.note((300, 1500), ["GẠCH ỐP 300x600 (" + GD + ")"]); d.note((1550, 1050), ["GƯƠNG"])
    d.fig("CHI TIẾT CHỐNG THẤM CHÂN TƯỜNG WC", 10, can=("dim", "hatch", "note"))
    d.hrect(-220, -150, 0, 700, "gach"); d.hrect(0, -150, 800, 0, "btct"); d.hrect(0, 0, 800, 3, "chongtham"); d.hrect(-3, 0, 0, 300, "chongtham")
    d.hrect(0, 3, 800, 40, "vua"); d.hrect(0, 40, 800, 50, "da"); d.hrect(-20, 50, 0, 700, "da")
    d.dim((800, 0), (800, 40), (900, 20)); d.dim((800, 40), (800, 50), (980, 45)); d.dim((-220, 0), (-220, 300), (-330, 150))
    d.note((400, 1), ["CHỐNG THẤM QUÉT 2 LỚP", "LẬT LÊN TƯỜNG 300"]); d.note((400, 20), ["VỮA TẠO DỐC"]); d.note((400, 45), ["GẠCH LÁT"]); d.note((400, -80), ["SÀN BTCT"])

def tran(d):
    d.fig("MẶT BẰNG TRẦN THẠCH CAO", 100, can=("dim", "note")); mb_nha(d, kich_thuoc=False)
    d.rect(500, 500, 4500, 4000, "THAY"); d.rect(700, 700, 4300, 3800, "KHUAT")
    for x, y in ((1500, 1500), (3500, 1500), (1500, 3000), (3500, 3000)): d.sym("den", x, y)
    d.rect(4300, 7500, 4700, 7900, "KYHIEU"); d.cao_do(2200, 1900, "+3.000"); d.cao_do(2900, 3850, "+2.850")
    d.dim((500, 500), (4500, 500), (2500, -800)); d.dim((500, 500), (500, 4000), (-800, 2250)); d.cat(-500, 2250, 5500, 2250, "1")
    d.note((4500, 7700), ["CỬA THĂM TRẦN 400x400"]); d.note((700, 3800), ["KHE HẮT ĐÈN LED"]); d.chu_giai(6500, 8000)
    d.fig("MẶT CẮT 1-1 GIẬT CẤP TRẦN", 10, can=("dim", "hatch", "note"))
    d.hrect(-200, 3300, 1500, 3420, "btct"); d.hrect(0, 2990, 400, 3000, "dac"); d.hrect(400, 2840, 1500, 2850, "dac")
    d.line(400, 2850, 400, 3000, "CAT"); d.line(200, 3000, 200, 3300, "THAY"); d.line(900, 2850, 900, 3300, "THAY")
    d.rect(410, 2860, 470, 2900, "THAY")
    d.cao_do(1550, 3000, "+3.000"); d.cao_do(1550, 2850, "+2.850")
    d.dim((1500, 2850), (1500, 3000), (1950, 2925)); d.dim((1500, 3000), (1500, 3300), (1950, 3150)); d.dim((0, 3000), (400, 3000), (200, 3120))
    d.note((200, 3150), ["TY TREO + KHUNG XƯƠNG", "(BƯỚC THEO CATALOGUE HỆ TRẦN)"]); d.note((900, 2845), ["TẤM THẠCH CAO 9MM"]); d.note((440, 2880), ["ĐÈN LED HẮT"]); d.note((700, 3380), ["SÀN BTCT"])

def cua_go(d):
    d.fig("MẶT ĐỨNG CỬA GỖ CG1", 25, can=("dim", "note"))
    d.rect(0, 0, 900, 2200, "CAT"); d.rect(50, 0, 850, 2150, "CAT"); d.rect(150, 150, 750, 1000, "THAY"); d.rect(150, 1200, 750, 2000, "THAY")
    d.line(800, 1000, 800, 1100, "THAY"); d.line(50, 0, 850, 1075, "KHUAT"); d.line(850, 1075, 50, 2150, "KHUAT")
    d.dim((0, 2200), (900, 2200), (450, 2500)); d.dim((0, 2200), (50, 2200), (25, 2350)); d.dim((0, 0), (0, 2200), (-350, 1100)); d.dim((900, 0), (900, 1050), (1150, 525))
    d.note((450, 600), ["PANO GỖ (CATALOGUE NHÀ CUNG CẤP)"]); d.note((800, 1050), ["TAY NẮM + KHÓA"]); d.note((25, 1800), ["KHUÔN GỖ 50x110"]); d.cat(-300, 1500, 1200, 1500, "1")
    d.fig("MẶT CẮT 1-1 KHUÔN CÁNH", 5, can=("dim", "hatch", "note"))
    d.hrect(-500, 0, 0, 220, "gach"); d.hrect(0, 55, 50, 165, "go"); d.hrect(50, 90, 500, 130, "go"); d.hrect(50, 130, 65, 165, "go")
    d.ngat(500, 60, 500, 160)
    d.dim((50, 55), (50, 165), (-80, 110)); d.dim((0, 165), (50, 165), (25, 260)); d.dim((500, 90), (500, 130), (580, 110))
    d.note((25, 110), ["KHUÔN GỖ 50x110 (" + GD + ")"]); d.note((300, 110), ["CÁNH GỖ DÀY 40"]); d.note((57, 150), ["NẸP CHẶN"]); d.note((-250, 110), ["TƯỜNG GẠCH 220"])

def thong_ke_cua(d):
    d.fig("MẶT BẰNG KÝ HIỆU CỬA", 100, can=("dim",)); mb_nha(d)
    for t, x, y in (("Đ1", 2400, 700), ("Đ2", 2650, 5400), ("Đ3", 4150, 6850), ("S1", 1600, 9500)): d.rect(x - 250, y - 200, x + 250, y + 200, "KYHIEU"); d.txt(x - 150, y - 100, t, 2.5, "KYHIEU")
    d.fig("BẢNG THỐNG KÊ CỬA", 1, can=(), loai="bang")
    d.bang(0, 0, [("KÝ HIỆU", 20), ("LOẠI", 40), ("RỘNG", 16), ("CAO", 16), ("VẬT LIỆU", 40), ("SL", 10), ("VỊ TRÍ", 30)],
        [("Đ1", "CỬA ĐI 2 CÁNH", "1800", "2400", "NHÔM KÍNH", "1", "MẶT TIỀN"), ("Đ2", "CỬA ĐI 1 CÁNH", "800", "2200", "GỖ", "1", "P.NGỦ"), ("Đ3", "CỬA ĐI 1 CÁNH", "700", "2100", "NHỰA", "1", "WC"), ("S1", "CỬA SỔ 2 CÁNH", "1600", "1400", "NHÔM KÍNH", "1", "P.NGỦ")])

def xin_phep(d):
    d.fig("TỔNG MẶT BẰNG - VỊ TRÍ", 200, can=("dim", "note"))
    d.pl([(-1000, -3000), (6000, -3000), (6000, 12000), (-1000, 12000)], True, "RANH"); d.hrect(0, 0, 5000, 9000, "nhat")
    d.line(-6000, -3000, 11000, -3000, "THAY"); d.line(-6000, -7000, 11000, -7000, "THAY"); d.txt(-500, -5300, "ĐƯỜNG QUY HOẠCH LỘ GIỚI 13M (" + GD + ")", 2.5)
    d.line(-1000, -1000, 6000, -1000, "RANH"); d.dim((7000, -3000), (7000, 0), (8500, -1500)); d.dim((-1000, 12000), (6000, 12000), (2500, 13500)); d.dim((6000, -3000), (6000, 12000), (9500, 4500))
    d.note((2500, -1000), ["CHỈ GIỚI XÂY DỰNG (" + GD + ")"]); d.note((6000, 6000), ["RANH ĐẤT"]); d.bac(-4000, 11000)
    d.fig("MẶT BẰNG TẦNG 1", 100, can=("dim", "hatch")); mb_nha(d)
    d.fig("MẶT ĐỨNG CHÍNH", 100, can=("dim", "note"))
    d.rect(0, 0, 5000, 10800, "CAT"); [d.line(0, y, 5000, y, "THAY") for y in (3600, 7200)]
    d.rect(1500, 0, 3300, 2400, "THAY"); d.rect(800, 4300, 4200, 6000, "THAY"); d.rect(800, 7900, 4200, 9600, "THAY")
    for y, t in ((0, "±0.000"), (3600, "+3.600"), (7200, "+7.200"), (10800, "+10.800")): d.cao_do(5300, y, t)
    d.dim((0, 0), (0, 3600), (-800, 1800)); d.dim((0, 3600), (0, 7200), (-800, 5400)); d.dim((0, 7200), (0, 10800), (-800, 9000)); d.dim((0, 0), (0, 10800), (-1600, 5400)); d.dim((0, 0), (5000, 0), (2500, -1000))
    d.note((2500, 5100), ["CỬA SỔ NHÔM KÍNH"]); d.note((2500, 10000), ["MÁI BTCT"])
    d.fig("BẢNG THỐNG KÊ DIỆN TÍCH", 1, can=(), loai="bang")
    d.bang(0, 0, [("HẠNG MỤC", 50), ("DIỆN TÍCH (m²)", 34), ("GHI CHÚ", 50)], [("DIỆN TÍCH ĐẤT", "105.00", GD), ("DIỆN TÍCH XÂY DỰNG", "45.00", "MẬT ĐỘ 42.86%"), ("TẦNG 1 / 2 / 3", "45.00 x 3", ""), ("TỔNG DIỆN TÍCH SÀN", "135.00", "")])

def quang_cao(d):
    d.fig("MẶT ĐỨNG BIỂN QUẢNG CÁO", 25, can=("dim", "note"))
    d.rect(0, 0, 5000, 1200, "CAT"); [d.line(x, 0, x, 1200, "THAY") for x in (1220, 2440, 3660)]
    d.txt(700, 400, "TÊN CỬA HÀNG", 14, "THIETBI")
    d.dim((0, 1200), (5000, 1200), (2500, 1600)); d.dim((0, 1200), (1220, 1200), (610, 1400)); d.dim((0, 0), (0, 1200), (-400, 600)); d.dim((700, 400), (700, 750), (500, 575))
    d.note((1800, 600), ["CHỮ NỔI MICA CAO 350 (FILE LOGO KHÁCH)"]); d.note((4300, 1000), ["ỐP ALU, CHIA TẤM 1220"]); d.cat(4800, -500, 4800, 2100, "1")
    d.fig("MẶT CẮT 1-1 BIỂN", 10, can=("dim", "hatch", "note"))
    d.hrect(-220, -300, 0, 1500, "gach"); d.hrect(0, 0, 40, 1200, "thep"); d.hrect(300, 0, 304, 1200, "nhom"); d.line(40, 600, 300, 600, "CAT")
    d.hrect(304, 400, 334, 750, "dac"); d.rect(150, 200, 250, 260, "THAY")
    d.dim((0, 1200), (304, 1200), (150, 1350)); d.dim((304, 0), (304, 1200), (450, 600)); d.dim((304, 400), (334, 400), (320, 300))
    d.note((20, 900), ["KHUNG THÉP HỘP (XƯỞNG CHỌN TIẾT DIỆN)"]); d.note((302, 1000), ["ALU 4MM"]); d.note((320, 600), ["CHỮ NỔI MICA DÀY 30"]); d.note((200, 230), ["LED + NGUỒN"]); d.note((-110, 1300), ["TƯỜNG + BU LÔNG NỞ"])

def mai(d):
    d.fig("MẶT BẰNG MÁI", 200, can=("dim", "note"))
    d.rect(0, 0, 12000, 30000, "CAT"); d.line(6000, 0, 6000, 30000, "CAT")
    for x in (0, 12000): d.rect(x - 150, 0, x + 150, 30000, "THAY")
    for x, y in ((0, 5000), (0, 25000), (12000, 5000), (12000, 25000)): d.circ(x, y, 120, "THIETBI")
    for x in (3000, 9000): from_ = 6000; d.line(x + (400 if x < 6000 else -400), 15000, x - (400 if x < 6000 else -400), 15000, "KYHIEU")
    d.txt(2000, 15500, "i=15%", 3, "KYHIEU"); d.txt(8000, 15500, "i=15%", 3, "KYHIEU")
    d.dim((0, 0), (6000, 0), (3000, -1500)); d.dim((6000, 0), (12000, 0), (9000, -1500)); d.dim((0, 0), (12000, 0), (6000, -2800)); d.dim((12000, 0), (12000, 30000), (14000, 15000))
    d.note((6000, 20000), ["ÚP NÓC"]); d.note((12000, 5000), ["ỐNG XỐI (THEO TÍNH THOÁT NƯỚC MÁI)"]); d.note((12000, 10000), ["MÁNG XỐI"]); d.cat(-3000, 15000, 17000, 15000, "1")
    d.fig("MẶT CẮT 1-1 MÁI", 50, can=("dim", "hatch", "note"))
    d.pl([(0, 0), (6000, 900), (12000, 0)], lop="CAT"); d.line(0, -50, 12000, -50, "THAY")
    for x in range(0, 12001, 1200):
        yy = x * 0.15 if x <= 6000 else (12000 - x) * 0.15; d.hrect(x - 50, yy - 150, x + 50, yy - 50, "thep")
    d.hrect(-300, -600, 300, 0, "btct"); d.hrect(11700, -600, 12300, 0, "btct")
    d.dim((0, -600), (6000, -600), (3000, -1100)); d.dim((6000, -600), (12000, -600), (9000, -1100)); d.dim((12300, 0), (12300, 900), (12800, 450))
    d.note((3000, 450), ["TÔN DÀY 0.45 (" + GD + ")"]); d.note((1200, 80), ["XÀ GỒ (BƯỚC THEO KỸ SƯ/CATALOGUE)"]); d.note((0, -300), ["DẦM ĐỠ"])

def thang_may(d):
    d.fig("MẶT BẰNG HỐ THANG MÁY", 25, can=("dim", "hatch", "note"))
    d.hrect(-200, -200, 1800, 0, "btct"); d.hrect(-200, 1600, 1800, 1800, "btct"); d.hrect(-200, 0, 0, 1600, "btct"); d.hrect(1600, 0, 1800, 1600, "btct")
    d.rect(150, 150, 1250, 1350, "THAY"); d.line(200, -200, 1000, -200, "THAY"); d.rect(1300, 300, 1550, 1300, "THAY")
    d.dim((0, 1800), (1600, 1800), (800, 2100), "1600 (THEO HÃNG)"); d.dim((1800, 0), (1800, 1600), (2100, 800), "1600 (THEO HÃNG)"); d.dim((200, 0), (1000, 0), (600, -450), "CỬA 800")
    d.note((700, 750), ["CABIN (THEO BẢN VẼ HÃNG)"]); d.note((1425, 800), ["ĐỐI TRỌNG"]); d.note((900, 1700), ["VÁCH BTCT 200 (KẾT CẤU)"])
    d.fig("MẶT CẮT GIẾNG THANG", 100, can=("dim", "hatch", "note"))
    d.hrect(-200, -1400, 1800, -1200, "btct"); d.hrect(-200, -1200, 0, 12000, "btct"); d.hrect(1600, -1200, 1800, 12000, "btct"); d.hrect(-200, 12000, 1800, 12200, "btct")
    for y in (0, 3600, 7200): d.line(0, y, 1600, y, "THAY"); d.cao_do(-1900, y, "%+.3f" % (y / 1000) if y else "±0.000")
    d.circ(800, 11800, 80, "THIETBI")
    d.dim((1800, -1200), (1800, 0), (2600, -600), "PIT"); d.dim((1800, 7200), (1800, 12000), (2600, 9600), "OH")
    d.note((800, 11800), ["MÓC TREO (THEO HÃNG)"]); d.note((800, -1300), ["ĐÁY HỐ PIT BTCT - PIT, OH THEO BẢN VẼ HÃNG"])

def ho_boi(d):
    d.fig("MẶT BẰNG HỒ BƠI", 50, can=("dim", "note"))
    d.rect(0, 0, 4000, 10000, "CAT"); d.rect(200, 200, 3800, 9800, "THAY"); d.hatch([(200, 200), (3800, 200), (3800, 9800), (200, 9800)], "nuoc", vien=False)
    for y in (2500, 5000, 7500): d.sym("phieu", 4000, y)
    d.sym("bom", 6000, 1000); d.rect(5000, 0, 7000, 2000, "CAT"); d.line(2000, 200, 2000, 9800, "KHUAT")
    d.txt(1200, 2000, "SÂU 1.2M", 2.5); d.txt(1200, 8000, "SÂU 1.6M", 2.5)
    d.dim((0, 10000), (4000, 10000), (2000, 10600)); d.dim((4000, 0), (4000, 10000), (4600, 5000)) if False else d.dim((0, 0), (0, 10000), (-600, 5000))
    d.note((4000, 5000), ["SKIMMER"]); d.note((6000, 1000), ["PHÒNG MÁY LỌC"]); d.note((2000, 5000), ["ỐNG XẢ ĐÁY"]); d.cat(-800, 6000, 4800, 6000, "1")
    d.fig("MẶT CẮT 1-1 HỒ BƠI", 25, can=("dim", "hatch", "note"))
    d.hrect(-300, -1800, 0, 0, "btct"); d.hrect(4000, -1800, 4300, 0, "btct"); d.hrect(-300, -2000, 4300, -1800, "btct"); d.hrect(-300, -2100, 4300, -2000, "bt")
    d.hrect(0, -1800, 4000, -1790, "chongtham"); d.hrect(0, -1790, 4000, -1770, "da"); d.hrect(0, -1770, 4000, -150, "nuoc", vien=False)
    d.hrect(-1000, -2400, -300, 0, "dat", vien=False); d.cao_do(4500, 0, "±0.000"); d.cao_do(4500, -150, "MNTK -0.150"); d.cao_do(4500, -1770, "-1.770")
    d.dim((4300, -1800), (4300, -2000), (4600, -1900)); d.dim((0, -150), (0, -1770), (-600, -960)) if False else d.dim((300, -150), (300, -1770), (600, -960))
    d.note((2000, -1795), ["CHỐNG THẤM (THEO HỆ CHỌN)"]); d.note((2000, -1780), ["GẠCH ỐP LÁT HỒ"]); d.note((-150, -900), ["THÀNH BTCT 300 (KẾT CẤU)"]); d.note((2000, -2050), ["BÊ TÔNG LÓT"])

def gian_hang(d):
    d.fig("MẶT BẰNG GIAN HÀNG", 50, can=("dim", "note"))
    d.rect(0, 0, 6000, 3000, "RANH"); d.hrect(0, 2900, 6000, 3000, "go"); d.hrect(0, 0, 100, 2900, "go")
    d.rect(2000, 800, 3800, 1400, "THAY"); d.rect(4500, 2300, 5800, 2800, "THAY")
    d.dim((0, 3000), (6000, 3000), (3000, 3500)); d.dim((6000, 0), (6000, 3000), (6500, 1500)); d.dim((2000, 0), (3800, 0), (2900, -500))
    d.note((2900, 1100), ["QUẦY TIẾP KHÁCH"]); d.note((5150, 2550), ["KỆ TRƯNG BÀY"]); d.note((3000, 2950), ["VÁCH GỖ DÀY 100"]); d.cat(-500, 2000, 6500, 2000, "A")
    d.fig("MẶT ĐỨNG VÁCH SAU", 50, can=("dim", "note"))
    d.rect(0, 0, 6000, 3500, "CAT"); d.rect(1000, 1200, 5000, 3000, "THAY"); d.txt(1400, 2000, "LOGO THƯƠNG HIỆU", 4, "THIETBI")
    d.dim((0, 0), (0, 3500), (-500, 1750), "3500 (≤ CAO TỐI ĐA BTC)"); d.dim((1000, 3500), (5000, 3500), (3000, 3900))
    d.note((3000, 1300), ["TRANH IN BẠT 4000x1800"]); d.note((500, 300), ["CHÂN VÁCH"])

SPECS = {
 "skill_noi_that_mat_bang": ("Mặt bằng nội thất", noi_that), "skill_tu_bep_tu_ao": ("Tủ bếp", tu_bep),
 "skill_khai_trien_tuong": ("Khai triển tường", khai_trien), "skill_bang_vat_lieu": ("Bảng vật liệu hoàn thiện", bang_vl),
 "skill_wc_khai_trien": ("Chi tiết WC", wc), "skill_tran_thach_cao": ("Trần thạch cao", tran),
 "skill_cua_go_cua_thep": ("Cửa gỗ CG1", cua_go), "skill_thong_ke_cua": ("Thống kê cửa", thong_ke_cua),
 "skill_ho_so_xin_phep": ("Hồ sơ xin phép xây dựng", xin_phep), "skill_bien_quang_cao": ("Biển quảng cáo", quang_cao),
 "skill_mai_ton_mai_ngoi": ("Mái tôn nhà xưởng", mai), "skill_ho_thang_may": ("Hố thang máy", thang_may),
 "skill_ho_boi": ("Hồ bơi", ho_boi), "skill_gian_hang": ("Gian hàng triển lãm", gian_hang),
}
