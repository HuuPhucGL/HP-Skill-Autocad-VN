# -*- coding: utf-8 -*-
"""Ban ve mau - nhom Co khi, Ket cau (so lieu GIA DINH). Ngay viet: 10/12/2026"""
import math
from dung_chung import *
GD = "GIẢ ĐỊNH"

def han(d, x, y, kt, ben_kia=False):
    """Ky hieu han goc: mui ten + duong chuan + tam giac + kich thuoc."""
    s = d.cur["s"]; d.line(x, y, x + 8 * s, y + 8 * s, "KYHIEU"); d.line(x + 8 * s, y + 8 * s, x + 22 * s, y + 8 * s, "KYHIEU")
    yy = y + 8 * s + (0 if not ben_kia else 0); d.pl([(x + 12 * s, yy), (x + 12 * s, yy + (3 if not ben_kia else -3) * s), (x + 15 * s, yy)], True, "KYHIEU")
    d.txt(x + 16 * s, yy + 0.8 * s, kt, 2.2, "KYHIEU", own=True); d._vc(x + 8 * s, yy - 3 * s, x + 23 * s, yy + 3.5 * s, "ký hiệu hàn")

def co_khi_ct(d):
    d.fig("HÌNH CHIẾU ĐỨNG TRỤC BẬC", 1, can=("dim", "note"))
    pts = [(0, -15), (40, -15), (40, -20), (110, -20), (110, -12.5), (150, -12.5), (150, 12.5), (110, 12.5), (110, 20), (40, 20), (40, 15), (0, 15)]
    d.pl(pts, True, "CAT"); d.line(-8, 0, 158, 0, "TRUC"); d.line(40, -20, 40, 20, "CAT"); d.line(110, -20, 110, 20, "CAT")
    d.rect(60, 14, 90, 20, "CAT")
    d.dim((0, -15), (40, -15), (20, -32)); d.dim((40, -20), (110, -20), (75, -32)); d.dim((110, -12.5), (150, -12.5), (130, -32)); d.dim((0, -15), (150, -12.5), (75, -42), "150")
    d.dim((0, -15), (0, 15), (-12, 0), "Ø30"); d.dim((75, -20), (75, 20), (75, 30), "Ø40h7") if False else d.dim((40, 20), (40, -20), (30, 0), "Ø40h7"); d.dim((150, -12.5), (150, 12.5), (162, 0), "Ø25")
    d.dim((60, 20), (90, 20), (75, 30))
    d.note((75, 17), ["RÃNH THEN 8x30 (TRA BẢNG)"]); d.note((150, 6), ["VÁT MÉP 1x45°"]); d.cat(130, -50, 130, 40, "A")
    d.fig("MẶT CẮT A-A", 1, can=("dim", "hatch"))
    d.circ(0, 0, 20, "CAT"); d.hatch([(-20, 0), (-14.14, -14.14), (0, -20), (14.14, -14.14), (20, 0), (16, 12), (4, 15.6), (4, 20), (-4, 20), (-4, 15.6), (-16, 12)], "thep", vien=False)
    d.line(-25, 0, 25, 0, "TRUC"); d.line(0, -25, 0, 25, "TRUC"); d.dim((-4, 20), (4, 20), (0, 28), "8P9"); d.dim((20, 15.6), (20, -20), (30, -2), "35.6")
    d.fig("YÊU CẦU KỸ THUẬT", 1, can=(), loai="bang")
    d.bang(0, 0, [("MỤC", 34), ("YÊU CẦU", 96)], [("VẬT LIỆU", "THÉP C45 (" + GD + ")"), ("NHIỆT LUYỆN", "TÔI CẢI THIỆN (THEO THIẾT KẾ)"), ("ĐỘ NHÁM", "Ra 1.6 TẠI Ø40h7; CÒN LẠI Ra 6.3"), ("PHÉP CHIẾU", "GÓC THỨ NHẤT (TCVN)"), ("DUNG SAI", "TRA BẢNG DUNG SAI LẮP GHÉP")])

def co_khi_lr(d):
    d.fig("BẢN VẼ LẮP CỤM GỐI ĐỠ", 2, can=("dim", "hatch", "note"))
    d.hrect(-60, -40, 60, -20, "thep"); d.hrect(-40, -20, -25, 30, "thep2"); d.hrect(25, -20, 40, 30, "thep2"); d.hrect(-25, -10, 25, 30, "nhom")
    d.circ(0, 10, 15, "CAT"); d.line(-90, 10, 90, 10, "TRUC"); d.rect(-90, 3, 90, 17, "CAT")
    for x in (-50, 50): d.rect(x - 4, -40, x + 4, -20, "CAT")
    d.dim((-60, -40), (60, -40), (0, -60)); d.dim((60, -40), (60, 10), (75, -15)); d.dim((-50, -40), (50, -40), (0, -50))
    for i, (x, y) in enumerate(((0, -30), (-32, 5), (0, 22), (60, 10), (50, -30)), 1):
        d.circ(x + 0 * 1, y, 0.5 * 2, "KYHIEU")
    d.note((0, -30), "1"); d.note((-32, 5), "2"); d.note((0, 22), "3"); d.note((60, 10), "4"); d.note((50, -30), "5")
    d.fig("BẢNG KÊ (BOM)", 1, can=(), loai="bang")
    d.bang(0, 0, [("VT", 10), ("TÊN CHI TIẾT", 46), ("SL", 10), ("VẬT LIỆU", 30), ("GHI CHÚ", 34)],
        [("1", "ĐẾ GỐI", "1", "CT3", ""), ("2", "THÂN GỐI", "2", "CT3", ""), ("3", "Ổ LĂN", "1", "-", "MÃ THEO CATALOGUE"), ("4", "TRỤC", "1", "C45", "BẢN VẼ CHI TIẾT"), ("5", "BU LÔNG M8x40", "2", "8.8", "TIÊU CHUẨN")])

def thep_gia_cong(d):
    d.fig("MẶT ĐỨNG LAN CAN SẮT LC1", 20, can=("dim", "note"))
    d.rect(0, 0, 3000, 50, "CAT"); d.rect(0, 1050, 3000, 1100, "CAT"); d.rect(0, 0, 50, 1100, "CAT"); d.rect(2950, 0, 3000, 1100, "CAT")
    for x in range(150, 2950, 120): d.line(x, 50, x, 1050, "THAY")
    d.dim((0, 1100), (3000, 1100), (1500, 1400)); d.dim((3000, 0), (3000, 1100), (3350, 550)); d.dim((150, 50), (270, 50), (210, -250), "@120")
    d.note((25, 600), ["TRỤ HỘP 50x50x1.4 (" + GD + ")"]); d.note((1500, 1075), ["TAY VỊN HỘP 50x50"]); d.note((1500, 500), ["NAN HỘP 20x20 @120"]); d.cat(1000, -200, 1000, 1300, "1")
    d.fig("CHI TIẾT 1 - CHÂN TRỤ", 5, can=("dim", "hatch", "note"))
    d.hrect(-150, -100, 150, 0, "btct"); d.hrect(-60, 0, 60, 8, "thep"); d.hrect(-25, 8, 25, 300, "thep", vien=True)
    for x in (-40, 40): d.rect(x - 5, -80, x + 5, 8, "KHUAT")
    d.dim((-60, 8), (60, 8), (0, 330)); d.dim((60, 0), (60, 8), (110, 4)); d.dim((-40, -80), (40, -80), (0, -120))
    han(d, 25, 12, "4"); d.note((0, 4), ["BẢN MÃ 120x120x8"]); d.note((40, -40), ["2 BU LÔNG NỞ M10"])
    d.fig("BẢNG THỐNG KÊ THÉP", 1, can=(), loai="bang")
    d.bang(0, 0, [("MÃ", 12), ("TIẾT DIỆN", 32), ("DÀI (MM)", 20), ("SL", 10), ("KG/M", 16), ("TỔNG KG", 20)],
        [("T1", "HỘP 50x50x1.4", "1100", "2", "2.14", "=C*D*E/1000"), ("TV", "HỘP 50x50x1.4", "3000", "1", "2.14", "=C*D*E/1000"), ("N", "HỘP 20x20x1.0", "1000", "24", "0.60", "=C*D*E/1000"), ("", "KG/M THEO CATALOGUE (" + GD + ")", "", "", "", "")])

def trien_khai_ton(d):
    d.fig("HÌNH CHIẾU PHỄU CÔN", 5, can=("dim",))
    d.pl([(-300, 0), (300, 0), (100, 400), (-100, 400)], True, "CAT"); d.line(0, -50, 0, 450, "TRUC")
    d.dim((-300, 0), (300, 0), (0, -80), "Ø600"); d.dim((-100, 400), (100, 400), (0, 470), "Ø200"); d.dim((300, 0), (300, 400), (380, 200))
    d.fig("KHAI TRIỂN PHỄU CÔN (1:1 XUẤT DXF CẮT)", 10, can=("dim", "note"))
    H = 400; R1 = 300; R2 = 100; L = math.hypot(R1 - R2, H); Rb = L * R1 / (R1 - R2); Rs = Rb - L; th = 2 * math.pi * R1 / Rb
    n = 24; P = [(Rb * math.cos(-th / 2 + th * i / n), Rb * math.sin(-th / 2 + th * i / n)) for i in range(n + 1)] + [(Rs * math.cos(th / 2 - th * i / n), Rs * math.sin(th / 2 - th * i / n)) for i in range(n + 1)]
    d.pl([(x - Rs, y) for x, y in P], True, "CAT"); d.line(-Rs, 0, Rb - Rs + 50, 0, "TRUC")
    d.dim((0, 0), (Rb - Rs, 0), ((Rb - Rs) / 2, -120), "%.0f" % L); d.txt(-Rs, Rb + 150, "GÓC KHAI TRIỂN %.1f°" % math.degrees(th), 2.5)
    d.note((Rb * math.cos(th / 2) - Rs, Rb * math.sin(th / 2)), ["ĐƯỜNG CẮT - POLYLINE KÍN 1 LAYER"]); d.note((Rb * math.cos(-th / 2) - Rs, Rb * math.sin(-th / 2)), ["CHỪA MÉP NỐI THEO XƯỞNG"])
    d.txt(-Rs, -Rb - 250, "TÔN DÀY 2MM - CHƯA BÙ ĐƯỜNG TRUNG HÒA (QUY ĐỊNH XƯỞNG)", 2.5)

def ban_ma(d):
    d.fig("CHI TIẾT CHÂN CỘT THÉP H200", 5, can=("dim", "hatch", "note"))
    d.hrect(-250, -300, 250, 0, "btct"); d.hrect(-175, 0, 175, 20, "thep"); d.hrect(-100, 20, 100, 30, "thep"); d.hrect(-4, 30, 4, 500, "thep"); d.hrect(-100, 490, 100, 500, "thep") if False else None
    d.hrect(-100, 20, -92, 500, "thep"); d.hrect(92, 20, 100, 500, "thep")
    for x in (-125, 125): d.rect(x - 10, -250, x + 10, 60, "KHUAT"); d.rect(x - 20, 20, x + 20, 35, "CAT")
    d.dim((-175, 20), (175, 20), (0, 560)); d.dim((-125, 0), (125, 0), (0, -340), "250"); d.dim((175, 0), (175, 20), (230, 10))
    han(d, 100, 30, "8"); d.note((0, 10), ["BẢN ĐẾ 350x350x20"]); d.note((125, -100), ["4 BU LÔNG NEO M20 (CẤP BỀN THEO TK)"]); d.note((0, -150), ["MÓNG BTCT"])
    d.fig("MẶT BẰNG BẢN ĐẾ", 5, can=("dim",))
    d.rect(-175, -175, 175, 175, "CAT"); d.rect(-100, -4, 100, 4, "THAY"); d.rect(-100, -100, -92, 100, "THAY"); d.rect(92, -100, 100, 100, "THAY")
    for x in (-125, 125):
        for y in (-125, 125): d.circ(x, y, 11, "CAT"); d.line(x - 18, y, x + 18, y, "TRUC")
    d.dim((-175, -175), (175, -175), (0, -230)); d.dim((-125, 175), (125, 175), (0, 230), "4-Ø22"); d.dim((175, -125), (175, 125), (240, 0)); d.dim((175, 125), (175, 175), (240, 150))

def ket_cau_thep(d):
    d.fig("MẶT BẰNG BU LÔNG NEO", 200, can=("dim",))
    for i in range(9):
        x = i * 6000
        for y in (0, 24000): d.rect(x - 250, y - 250, x + 250, y + 250, "CAT")
        d.truc(x, -3000, str(i + 1))
    for y, n in ((0, "A"), (24000, "B")): d.truc(-3000, y, n, "trai")
    d.dim((0, -1500), (6000, -1500), (3000, -2200)) if False else d.dim((0, 0), (6000, 0), (3000, -1600)); d.dim((0, 0), (48000, 0), (24000, -9000)); d.dim((48000, 0), (48000, 24000), (50000, 12000))
    d.fig("KHUNG NGANG ĐIỂN HÌNH K1", 200, can=("dim", "note"))
    d.pl([(0, 0), (0, 7000), (12000, 9200), (24000, 7000), (24000, 0)], lop="CAT"); d.pl([(500, 6600), (12000, 8700), (23500, 6600)], lop="THAY")
    d.line(0, 0, 0, -500, "CAT"); d.cao_do(24800, 7000, "+7.000"); d.cao_do(12700, 9200, "+9.200"); d.cao_do(24800, 0, "±0.000")
    d.dim((0, 0), (12000, 0), (6000, -1500)); d.dim((12000, 0), (24000, 0), (18000, -1500)); d.dim((0, 0), (0, 7000), (-1500, 3500))
    d.note((0, 3500), ["CỘT C1 (TIẾT DIỆN THEO KẾT QUẢ TÍNH)"]); d.note((6000, 8100), ["KÈO K1 (THEO KẾT QUẢ TÍNH)"]); d.note((24000, 0), ["CHÂN CỘT (XEM CHI TIẾT)"])
    d.fig("BẢNG THỐNG KÊ THÉP KẾT CẤU", 1, can=(), loai="bang")
    d.bang(0, 0, [("CẤU KIỆN", 22), ("TIẾT DIỆN", 40), ("SL", 10), ("KG/CK", 20), ("TỔNG KG", 26)], [("C1", "THEO KẾT QUẢ TÍNH", "18", "", "=C*D"), ("K1", "THEO KẾT QUẢ TÍNH", "18", "", "=C*D"), ("XG", "XÀ GỒ (THEO TÍNH)", "", "", "=C*D"), ("TỔNG", "", "", "", "=SUM")])

def mong_coc(d):
    d.fig("MẶT BẰNG ĐỊNH VỊ CỌC - ĐÀI", 100, can=("dim",))
    for i, x in enumerate((0, 5000)):
        for j, y in enumerate((0, 4500, 9000)):
            d.rect(x - 600, y - 600, x + 600, y + 600, "CAT"); d.circ(x - 300, y, 150, "THIETBI"); d.circ(x + 300, y, 150, "THIETBI")
    d.line(0, 0, 0, 9000, "THAY"); d.line(5000, 0, 5000, 9000, "THAY")
    for x, n in ((0, "A"), (5000, "B")): d.truc(x, -2500, n)
    for y, n in ((0, "1"), (4500, "2"), (9000, "3")): d.truc(-2500, y, n, "trai")
    d.dim((-600, -600), (600, -600), (0, -1300)); d.dim((0, -600), (5000, -600), (2500, -1300)); d.dim((-600, 0), (-600, 4500), (-1300, 2250)); d.dim((-300, 0), (300, 0), (0, 900), "600")
    d.fig("CHI TIẾT ĐÀI M1 + THÉP", 20, can=("dim", "hatch", "note"))
    d.hrect(-600, -800, 600, 0, "btct"); d.hrect(-700, -900, 700, -800, "bt"); d.hrect(-450, -2500, -150, -800, "btct"); d.hrect(150, -2500, 450, -800, "btct")
    d.line(-540, -700, 540, -700, "CAT"); d.line(-540, -100, 540, -100, "CAT")
    d.circ(-540, -700, 16, "CAT"); d.circ(540, -700, 16, "CAT")
    d.dim((-600, 0), (600, 0), (0, 250)); d.dim((600, -800), (600, 0), (850, -400)); d.dim((600, -900), (600, -800), (850, -850))
    d.note((0, -700), ["① THÉP ĐÁY (THEO HỒ SƠ KẾT CẤU)"]); d.note((0, -100), ["② THÉP TRÊN"]); d.note((-300, -1800), ["CỌC BTCT 300x300 (" + GD + ")"]); d.note((0, -850), ["BÊ TÔNG LÓT"])
    d.fig("BẢNG THỐNG KÊ CỌC", 1, can=(), loai="bang")
    d.bang(0, 0, [("ĐÀI", 16), ("SỐ CỌC", 16), ("LOẠI CỌC", 40), ("CHIỀU DÀI", 22), ("TỔNG", 18)], [("M1", "2", "BTCT 300x300", "THEO TK", "6 ĐÀI"), ("TỔNG", "12", "", "", "12 CỌC")])

def san_dam(d):
    d.fig("TRẢI THÉP DẦM D1 (200x400)", 25, can=("dim", "hatch", "note"))
    d.hrect(-200, -400, 0, 400, "btct"); d.hrect(4500, -400, 4700, 400, "btct"); d.rect(0, 0, 4500, 400, "CAT")
    d.line(30, 40, 4470, 40, "CAT"); d.line(30, 360, 4470, 360, "CAT"); d.pl([(-170, 360), (30, 360)], lop="CAT")
    for x in range(100, 4450, 150): d.line(x, 40, x, 360, "THAY")
    d.dim((0, 400), (4500, 400), (2250, 700)); d.dim((4700, 0), (4700, 400), (5000, 200)); d.dim((100, 40), (250, 40), (175, -250), "Ø6a150")
    d.note((2250, 40), ["① 2Ø16 (THEO HỒ SƠ KẾT CẤU)"]); d.note((2250, 360), ["② 2Ø14"]); d.note((1000, 200), ["③ ĐAI Ø6a150"]); d.cat(2250, -700, 2250, 1100, "1")
    d.fig("MẶT CẮT 1-1 DẦM", 10, can=("dim", "note"))
    d.rect(0, 0, 200, 400, "CAT"); d.rect(25, 25, 175, 375, "THAY")
    for x in (40, 160): d.circ(x, 45, 8, "CAT"); d.circ(x, 355, 7, "CAT")
    d.dim((0, 0), (200, 0), (100, -60)); d.dim((200, 0), (200, 400), (270, 200))
    d.note((40, 45), ["①"]); d.note((160, 355), ["②"]); d.note((100, 375), ["③ ĐAI"])
    d.fig("BẢNG THỐNG KÊ CỐT THÉP DẦM D1", 1, can=(), loai="bang")
    d.bang(0, 0, [("SH", 10), ("HÌNH DẠNG", 30), ("Ø", 10), ("DÀI CẮT", 20), ("SỐ THANH", 18), ("TỔNG (M)", 18), ("KG", 18)],
        [("1", "THẲNG", "16", "4900", "2", "=D*E/1000", "=F*1.58"), ("2", "THẲNG", "14", "4900", "2", "=D*E/1000", "=F*1.21"), ("3", "ĐAI KÍN", "6", "1100", "30", "=D*E/1000", "=F*0.222"), ("", "TỔNG", "", "", "", "", "=SUM")])

def be_nuoc(d):
    d.fig("MẶT BẰNG BỂ NƯỚC NGẦM", 25, can=("dim", "hatch", "note"))
    d.hrect(-200, -200, 2200, 0, "btct"); d.hrect(-200, 1500, 2200, 1700, "btct"); d.hrect(-200, 0, 0, 1500, "btct"); d.hrect(2000, 0, 2200, 1500, "btct")
    d.rect(200, 400, 800, 1000, "KHUAT"); d.line(-600, 1200, 0, 1200, "ONG"); d.line(2000, 300, 2600, 300, "ONG")
    d.dim((0, 1700), (2000, 1700), (1000, 2000)); d.dim((2200, 0), (2200, 1500), (2550, 750)); d.dim((200, 400), (800, 400), (500, -450))
    d.note((500, 700), ["LỖ THĂM 600x600"]); d.note((-300, 1200), ["ỐNG CẤP VÀO"]); d.note((2300, 300), ["ỐNG TRÀN"]); d.note((1000, -100), ["THÀNH BTCT 200 (KẾT CẤU)"]); d.cat(1000, -900, 1000, 2600, "1")
    d.fig("MẶT CẮT 1-1 BỂ", 25, can=("dim", "hatch", "note"))
    d.hrect(-200, -1800, 0, 0, "btct"); d.hrect(2000, -1800, 2200, 0, "btct"); d.hrect(-200, -2000, 2200, -1800, "btct"); d.hrect(-200, 0, 2200, 150, "btct"); d.hrect(-300, -2100, 2300, -2000, "bt")
    d.hrect(0, -1800, 2000, -1790, "chongtham"); d.line(0, -300, 2000, -300, "ONG"); d.hrect(-1000, -2200, -200, 150, "dat", vien=False)
    d.cao_do(2900, 150, "+0.150"); d.cao_do(2900, -300, "MỰC NƯỚC MAX"); d.cao_do(2900, -1800, "-1.800")
    d.dim((2200, -1800), (2200, 0), (2700, -900)); d.dim((2200, -2000), (2200, -1800), (2600, -1900))
    d.note((1000, -1795), ["CHỐNG THẤM (THEO HỆ CHỌN)"]); d.note((1000, 75), ["NẮP BTCT"]); d.note((1000, -2050), ["BÊ TÔNG LÓT"]); d.note((-100, -1000), ["THÀNH BTCT (THÉP THEO KẾT CẤU)"])

SPECS = {
 "skill_co_khi_chi_tiet": ("Trục bậc - chi tiết cơ khí", co_khi_ct), "skill_co_khi_lap_rap": ("Cụm gối đỡ - bản vẽ lắp", co_khi_lr),
 "skill_ket_cau_thep_gia_cong": ("Lan can sắt LC1", thep_gia_cong), "skill_trien_khai_ton": ("Khai triển phễu côn", trien_khai_ton),
 "skill_ban_ma_bu_long": ("Chân cột thép", ban_ma), "skill_ket_cau_thep": ("Kết cấu thép nhà xưởng", ket_cau_thep),
 "skill_mong_coc": ("Móng cọc", mong_coc), "skill_san_dam_thep": ("Thép dầm D1", san_dam), "skill_be_nuoc_ham": ("Bể nước ngầm", be_nuoc),
}
