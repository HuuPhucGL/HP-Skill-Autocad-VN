# -*- coding: utf-8 -*-
"""Ban ve mau - nhom Co dien, PCCC, Cong nghiep, Nang luong (so lieu GIA DINH). Ngay viet: 10/12/2026"""
import math
from dung_chung import *
GD = "GIẢ ĐỊNH"

def mb_mep(d, ten, tyle=100):
    d.fig(ten, tyle, can=("dim", "note")); mb_nha(d, xam=True)

def dien_cs(d):
    d.fig("GHI CHÚ CHUNG", 1, can=(), loai="bang"); d.ghi_chu_chung(0, 0, ["SỐ LIỆU TRÊN BẢN VẼ LÀ GIẢ ĐỊNH ĐỂ LUYỆN TẬP.", "NỀN KIẾN TRÚC VẼ NÉT MẢNH, THIẾT BỊ VÀ DÂY VẼ ĐẬM.", "TIẾT DIỆN DÂY, CÔNG SUẤT ĐÈN THEO HỒ SƠ TÍNH TOÁN ĐƯỢC DUYỆT."])
    mb_mep(d, "MẶT BẰNG ĐIỆN CHIẾU SÁNG TẦNG 1")
    pts = [(1250, 1500), (3750, 1500), (1250, 3000), (3750, 3000), (1600, 6200), (4100, 7500)]
    for x, y in pts: d.sym("den", x, y)
    d.sym("cong_tac", 1350, 300); d.sym("cong_tac", 2900, 5100); d.sym("tu_dien", 4500, 300)
    d.pl([(4500, 300), (4500, 900), (3750, 1500)], lop="DAY"); d.pl([(3750, 1500), (1250, 1500), (1250, 3000), (3750, 3000)], lop="DAY"); d.pl([(1350, 300), (1250, 1500)], lop="DAY")
    d.pl([(3750, 3000), (3750, 4500), (2900, 5100), (1600, 6200)], lop="DAY"); d.pl([(2900, 5100), (4100, 7500)], lop="DAY")
    d.txt(2100, 1650, "L1", 2.2, "DAY"); d.txt(3000, 4500, "L2", 2.2, "DAY")
    d.note((4500, 300), ["TỦ ĐIỆN TẦNG TĐ-T1"]); d.note((2500, 1500), ["L1: 2x1.5MM² (TIẾT DIỆN THEO KỸ SƯ)"]); d.note((1600, 6200), ["ĐÈN ỐP TRẦN, CAO LẮP THEO TRẦN"]); d.chu_giai()
    d.fig("SƠ ĐỒ NGUYÊN LÝ TỦ TĐ-T1", 50, can=("note",), loai="sodo")
    d.line(0, 0, 0, 3000, "DAY"); hop(d, -600, 3000, 1200, 700, ["NGUỒN"])
    for i, t in enumerate(["L1 CHIẾU SÁNG KHÁCH", "L2 CHIẾU SÁNG NGỦ/WC", "L3 Ổ CẮM", "DỰ PHÒNG"]):
        y = 2400 - i * 700; d.line(0, y, 1500, y, "DAY"); d.rect(1500, y - 150, 1900, y + 150, "THIETBI"); d.line(1900, y, 3200, y, "DAY"); d.txt(3300, y - 100, t, 2.2)
    d.note((1700, 2400), ["MCB (DÒNG ĐỊNH MỨC THEO KỸ SƯ)"])

def dien_oc(d):
    mb_mep(d, "MẶT BẰNG Ổ CẮM - CẤP NGUỒN")
    for x, y in ((400, 400), (2700, 600), (4800, 2500), (500, 6100), (2900, 8600), (3500, 7200)): d.sym("o_cam", x, y)
    d.sym("tu_dien", 4500, 300); d.sym("binh_nong", 4500, 8600)
    d.pl([(4500, 300), (4800, 2500)], lop="DAY"); d.pl([(4500, 300), (2700, 600), (400, 400)], lop="DAY"); d.pl([(4800, 2500), (4800, 4500), (500, 6100), (2900, 8600)], lop="DAY"); d.pl([(4500, 8600), (3500, 7200)], lop="DAY")
    d.note((400, 400), ["Ổ CẮM ĐÔI CAO 300 (" + GD + ")"]); d.note((4500, 8600), ["CẤP NGUỒN BÌNH NÓNG LẠNH"]); d.note((3600, 450), ["L3: 2x2.5MM² (THEO KỸ SƯ)"]); d.chu_giai()
    d.fig("BẢNG PHỤ TẢI TĐ-T1", 1, can=(), loai="bang")
    d.bang(0, 0, [("LỘ", 12), ("TÊN PHỤ TẢI", 44), ("P (KW)", 16), ("KS", 12), ("PTT (KW)", 18), ("MCB", 18), ("DÂY", 24)],
        [("L1", "CHIẾU SÁNG KHÁCH", "0.20", "1.0", "=C*D", "THEO KS", "THEO KS"), ("L2", "CHIẾU SÁNG NGỦ/WC", "0.15", "1.0", "=C*D", "THEO KS", "THEO KS"), ("L3", "Ổ CẮM", "2.00", "0.6", "=C*D", "THEO KS", "THEO KS"), ("L4", "BÌNH NÓNG LẠNH", "2.50", "1.0", "=C*D", "THEO KS", "THEO KS"), ("", "TỔNG", "", "", "=SUM", "", "")])

def dien_nhe(d):
    mb_mep(d, "MẶT BẰNG ĐIỆN NHẸ")
    d.sym("tu_mang", 4500, 300); d.sym("wifi", 2500, 3000); d.sym("wifi", 1600, 7000); d.sym("camera", 300, 300); d.sym("camera", 4700, 4300); d.sym("o_mang", 2700, 600); d.sym("o_mang", 500, 6100); d.sym("chuong_hinh", 1100, 700)
    for a, b in (((4500, 300), (2700, 600)), ((4500, 300), (2500, 3000)), ((4500, 300), (300, 300)), ((4500, 300), (4700, 4300)), ((4700, 4300), (1600, 7000)), ((1600, 7000), (500, 6100))): d.pl([a, b], lop="DAY")
    d.pl([(300, 300), (900, 1100), (1500, 600)], lop="KHUAT")
    d.note((4500, 300), ["TỦ MẠNG RACK"]); d.note((300, 300), ["CAMERA - VÙNG QUAN SÁT THEO DATASHEET"]); d.note((2500, 3000), ["WIFI ỐP TRẦN"]); d.chu_giai()
    d.fig("SƠ ĐỒ NGUYÊN LÝ ĐIỆN NHẸ", 50, can=("note",), loai="sodo")
    hop(d, 0, 0, 1500, 800, ["MODEM ISP"]); hop(d, 2500, 0, 1500, 800, ["SWITCH POE"]); mui_ten(d, 1500, 400, 2500, 400, "DAY")
    for i, t in enumerate(["CAMERA x2", "WIFI x2", "Ổ MẠNG x2", "ĐẦU GHI"]): hop(d, 5000, 1500 - i * 1000, 1500, 700, [t]); d.pl([(4000, 400), (4500, 400), (4500, 1850 - i * 1000), (5000, 1850 - i * 1000)], lop="DAY")
    d.note((3250, 0), ["CÁP CAT6 (" + GD + ")"])

def ctn(d):
    d.fig("GHI CHÚ CHUNG", 1, can=(), loai="bang"); d.ghi_chu_chung(0, 0, ["SỐ LIỆU TRÊN BẢN VẼ LÀ GIẢ ĐỊNH ĐỂ LUYỆN TẬP.", "ĐƯỜNG KÍNH, VẬT LIỆU ỐNG THEO BẢNG ỐNG CỦA HỒ SƠ.", "ĐỘ DỐC ỐNG THOÁT THEO THIẾT KẾ ĐƯỢC DUYỆT (CẦN KIỂM TRA)."])
    mb_mep(d, "MẶT BẰNG CẤP THOÁT NƯỚC")
    d.sym("phieu", 4100, 7400); d.sym("phieu", 4600, 8600); d.sym("dong_ho", -2000, 2000); d.sym("binh_nong", 4650, 6900)
    d.pl([(-2000, 2000), (300, 2000), (300, 8400), (3600, 8400)], lop="ONG"); d.pl([(300, 3800), (2500, 3800)], lop="ONG")
    d.pl([(4100, 7400), (4800, 7400), (4800, -800)], lop="KHUAT"); d.pl([(4600, 8600), (4800, 8600), (4800, 7400)], lop="KHUAT")
    d.txt(500, 5500, "CẤP LẠNH", 2.2, "ONG"); d.txt(4850, 3000, "THOÁT", 2.2)
    d.note((-2000, 2000), ["ĐỒNG HỒ + VAN TỔNG"]); d.note((4800, 4000), ["ỐNG THOÁT (D, i THEO KỸ SƯ)"]); d.note((4100, 7400), ["PHỄU THU SÀN WC"]); d.note((300, 6000), ["ỐNG CẤP (D THEO KỸ SƯ)"]); d.chu_giai()
    d.fig("SƠ ĐỒ TRỤC ĐỨNG CẤP THOÁT NƯỚC", 50, can=("note",), loai="sodo")
    d.line(0, 0, 0, 7500, "ONG"); d.line(1500, -800, 1500, 7800, "KHUAT")
    for y, t in ((0, "TẦNG 1 ±0.000"), (3600, "TẦNG 2 +3.600"), (7200, "MÁI +7.200")): d.line(-800, y, 2600, y, "NEN"); d.txt(2700, y, t, 2.2)
    for y in (300, 3900): d.line(0, y + 500, 800, y + 500, "ONG"); d.line(1500, y, 800, y + 200, "KHUAT")
    hop(d, -1000, 7500, 1100, 700, ["BỒN MÁI"])
    d.note((0, 2000), ["ỐNG CẤP CHÍNH"]); d.note((1500, 5000), ["ỐNG THOÁT + THÔNG HƠI"]); d.note((1500, 7800), ["THÔNG HƠI VƯỢT MÁI"])

def dieu_hoa(d):
    mb_mep(d, "MẶT BẰNG ĐIỀU HÒA - THÔNG GIÓ")
    d.sym("dan_lanh", 3800, 4200); d.sym("dan_lanh", 1600, 8700); d.sym("dan_nong", 6200, 1500); d.sym("quat", 4100, 8700)
    d.pl([(3800, 4200), (3800, 1500), (5900, 1500)], lop="ONG"); d.pl([(1600, 8700), (5300, 8700), (5300, 1700), (5900, 1700)], lop="ONG")
    d.pl([(4100, 8700), (4100, 9500)], lop="DAY"); d.txt(2600, 2300, "ỐNG GAS + NƯỚC NGƯNG i≥1%", 2.0)
    d.note((3800, 4200), ["DÀN LẠNH TREO TƯỜNG (CÔNG SUẤT THEO KỸ SƯ)"]); d.note((6200, 1500), ["DÀN NÓNG - KHOẢNG BẢO TRÌ THEO CATALOGUE"]); d.note((4100, 8700), ["QUẠT HÚT WC"]); d.chu_giai()

def chong_set(d):
    d.fig("MẶT BẰNG MÁI - CHỐNG SÉT", 100, can=("dim", "note"))
    d.rect(0, 0, 5000, 9000, "NEN"); d.rect(150, 150, 4850, 8850, "DAY")
    d.sym("kim_thu", 2500, 4500); d.sym("hop_kt", 300, -600); d.sym("hop_kt", 4700, -600)
    d.pl([(150, 150), (150, -600), (300, -600)], lop="DAY"); d.pl([(4850, 150), (4850, -600), (4700, -600)], lop="DAY")
    d.dim((0, 0), (5000, 0), (2500, -1500)); d.dim((0, 0), (0, 9000), (-900, 4500))
    d.note((2500, 4500), ["KIM THU SÉT (GIẢI PHÁP THEO KỸ SƯ)"]); d.note((4850, 4500), ["ĐAI THU SÉT QUANH MÁI"]); d.note((4700, -600), ["HỘP KIỂM TRA + DÂY XUỐNG"]); d.chu_giai()
    d.fig("MẶT BẰNG TIẾP ĐỊA", 50, can=("dim", "note"))
    for x in (0, 3000, 6000): d.sym("coc_dia", x, 0)
    d.line(0, 0, 6000, 0, "DAY"); d.line(0, 0, 0, 1500, "DAY")
    d.dim((0, -500), (3000, -500), (1500, -1000)); d.dim((3000, -500), (6000, -500), (4500, -1000))
    d.note((3000, 0), ["CỌC TIẾP ĐỊA (SỐ CỌC, ĐIỆN TRỞ THEO KỸ SƯ)"]); d.note((1500, 0), ["DÂY NỐI ĐẤT CHÔN SÂU THEO THIẾT KẾ"]); d.note((0, 1500), ["LÊN HỘP KIỂM TRA"]); d.chu_giai()

def pccc_bao(d):
    d.fig("GHI CHÚ CHUNG", 1, can=(), loai="bang"); d.ghi_chu_chung(0, 0, ["SỐ LIỆU TRÊN BẢN VẼ LÀ GIẢ ĐỊNH ĐỂ LUYỆN TẬP.", "VẼ VÒNG PHẠM VI BẢO VỆ ĐẦU BÁO THEO BÁN KÍNH CỦA THIẾT BỊ CHỌN.", "KHOẢNG CÁCH BỐ TRÍ THEO TIÊU CHUẨN HIỆN HÀNH (CẦN KIỂM TRA)."])
    mb_mep(d, "MẶT BẰNG BÁO CHÁY TỰ ĐỘNG")
    for x, y in ((1250, 2000), (3750, 2000), (1600, 6800), (4300, 5200)): d.sym("dau_khoi", x, y)
    for x, y in ((1250, 2000), (3750, 2000), (1600, 6800), (4300, 5200)): d.circ(x, y, 1800, "THAY")  # vong pham vi bao ve kieu bo mau; ban kinh GIA DINH
    d.note((1250 + 1273, 2000 + 1273), ["VÒNG PHẠM VI BẢO VỆ ĐẦU BÁO (BÁN KÍNH GIẢ ĐỊNH)"])
    d.sym("dau_nhiet", 3800, 3600); d.sym("nut_an", 500, 300); d.sym("chuong", 4600, 600); d.sym("trung_tam", 6300, 1000)
    d.hatch([(0, 0), (5000, 0), (5000, 4500), (0, 4500)], "nhat", vien=False)
    d.pl([(6300, 1000), (5300, 300), (500, 300), (1250, 2000), (3750, 2000), (3800, 3600), (4300, 5200), (1600, 6800)], lop="DAY"); d.pl([(6300, 1000), (4600, 600)], lop="DAY")
    d.txt(3000, 4100, "ZONE 1", 2.5, "KYHIEU")
    d.note((6300, 1000), ["TỦ TRUNG TÂM (THEO PHƯƠNG ÁN PCCC DUYỆT)"]); d.note((3800, 3600), ["ĐẦU BÁO NHIỆT KHU BẾP"]); d.note((1250, 2000), ["VỊ TRÍ, KHOẢNG CÁCH DO KỸ SƯ PCCC XÁC ĐỊNH"]); d.chu_giai()
    d.fig("SƠ ĐỒ NGUYÊN LÝ BÁO CHÁY", 50, can=("note",), loai="sodo")
    hop(d, 0, 0, 1800, 1000, ["TỦ TRUNG TÂM", "1 ZONE"]); d.line(1800, 500, 5500, 500, "DAY"); d.line(1800, 300, 5500, 300, "DAY")
    for i, k in enumerate(("dau_khoi", "dau_nhiet", "nut_an", "chuong")): d.sym(k, 2500 + i * 900, 900)
    d.note((3200, 400), ["DÂY TÍN HIỆU ZONE 1 (THEO KỸ SƯ)"]); d.chu_giai()

def pccc_chua(d):
    mb_mep(d, "MẶT BẰNG CHỮA CHÁY")
    for x in (1000, 2500, 4000):
        for y in (1200, 3000): d.sym("sprinkler", x, y)
    d.sym("hong_nuoc", 400, 2900); d.sym("binh", 4600, 400); d.sym("binh", 2900, 5100)
    d.line(500, 2250, 4500, 2250, "ONG")
    for x in (1000, 2500, 4000): d.line(x, 1200, x, 3000, "ONG")
    d.pl([(500, 2250), (-800, 2250)], lop="ONG")
    d.note((-800, 2250), ["ỐNG CHÍNH TỪ TRỤC (D THEO KỸ SƯ PCCC)"]); d.note((400, 2900), ["HỌNG NƯỚC VÁCH TƯỜNG"]); d.note((4600, 400), ["BÌNH CHỮA CHÁY"]); d.note((2500, 3000), ["ĐẦU PHUN - BỐ TRÍ THEO PHƯƠNG ÁN DUYỆT"]); d.chu_giai()
    d.fig("SƠ ĐỒ TRỤC CHỮA CHÁY", 50, can=("note",), loai="sodo")
    hop(d, 0, 0, 1800, 900, ["TRẠM BƠM PCCC"]); d.line(900, 900, 900, 7500, "ONG")
    for y, t in ((1800, "TẦNG 1"), (5400, "TẦNG 2")): d.line(900, y, 3000, y, "ONG"); d.sym("van", 1500, y); d.txt(3100, y - 100, t, 2.2)
    d.note((900, 7000), ["ỐNG ĐỨNG (D THEO KỸ SƯ)"]); d.note((1500, 1800), ["VAN CHẶN + CÔNG TẮC DÒNG CHẢY"]); d.chu_giai()

def pccc_thoat(d):
    mb_mep(d, "MẶT BẰNG THOÁT NẠN")
    d.sym("exit", 2400, 300); d.sym("su_co", 2500, 3000); d.sym("su_co", 4300, 5000); d.sym("exit", 2800, 4700)
    mui_ten(d, 1600, 7000, 3600, 5000, "KYHIEU"); mui_ten(d, 3600, 5000, 3800, 4200, "KYHIEU"); mui_ten(d, 3800, 4200, 2600, 800, "KYHIEU"); mui_ten(d, 2600, 800, 2400, -600, "KYHIEU")
    d.note((2400, -600), ["LỐI RA THOÁT NẠN"]); d.note((2400, 300), ["ĐÈN EXIT TRÊN CỬA THOÁT"]); d.note((2500, 3000), ["ĐÈN CHIẾU SÁNG SỰ CỐ"]); d.note((1900, 6500), ["HƯỚNG THOÁT NẠN (THEO PHƯƠNG ÁN DUYỆT)"]); d.chu_giai()

def day_chuyen(d):
    d.fig("MẶT BẰNG BỐ TRÍ DÂY CHUYỀN", 250, can=("dim", "note"))
    d.rect(0, 0, 60000, 24000, "CAT")
    for i in range(11): d.truc(i * 6000, -10000, str(i + 1))
    for i, x in enumerate(range(6000, 54001, 6000)): d.sym("may", x, 12000); d.txt(x - 1000, 14500, "M%d" % (i + 1), 2.2, "THIETBI")
    d.rect(0, 0, 6000, 24000, "KHUAT"); d.rect(54000, 0, 60000, 24000, "KHUAT")
    d.line(3000, 8000, 57000, 8000, "KYHIEU"); mui_ten(d, 50000, 8000, 57000, 8000, "KYHIEU")
    d.dim((0, 0), (6000, 0), (3000, -1500)); d.dim((0, 0), (60000, 0), (30000, -6000)); d.dim((60000, 0), (60000, 24000), (63000, 12000)); d.dim((0, 5000), (0, 8000), (-2000, 6500), "LỐI ĐI 3000")
    d.note((3000, 20000), ["KHO NGUYÊN LIỆU"]); d.note((57000, 20000), ["KHO THÀNH PHẨM"]); d.note((30000, 8000), ["LUỒNG VẬT LIỆU"]); d.note((12000, 12000), ["MÁY (KÍCH THƯỚC THEO CATALOGUE)"])
    d.fig("DANH MỤC THIẾT BỊ", 1, can=(), loai="bang")
    d.bang(0, 0, [("SỐ", 12), ("THIẾT BỊ", 40), ("KÍCH THƯỚC", 30), ("ĐIỆN (KW)", 20), ("KHÍ NÉN", 18)], [("M1-M9", "MÁY CÔNG ĐOẠN 1-9", "THEO CATALOGUE", "THEO CATALOGUE", "CÓ/KHÔNG")])

def pid(d):
    d.fig("SƠ ĐỒ P&ID HỆ CẤP HÓA CHẤT", 50, can=("note",), loai="sodo")
    d.circ(0, 1500, 900, "THIETBI"); d.txt(-500, 1400, "T-101", 2.5)
    d.pl([(900, 1500), (2000, 1500), (2000, 500), (3000, 500)], lop="ONG"); d.sym("van", 1500, 1500)
    for y, t in ((500, "P-101A"), (-1200, "P-101B")): d.circ(3400, y, 400, "THIETBI"); d.txt(3000, y - 650, t, 2.2)
    d.pl([(2000, 500), (2000, -1200), (3000, -1200)], lop="ONG"); d.pl([(3800, 500), (5000, 500), (5000, -1200), (3800, -1200)], lop="ONG")
    d.pl([(5000, -300), (7000, -300)], lop="ONG"); d.rect(7000, -700, 7800, 100, "THIETBI"); d.txt(7050, -350, "F-101", 2.2); mui_ten(d, 7800, -300, 9500, -300)
    d.circ(5600, 400, 300, "KYHIEU"); d.txt(5400, 330, "PI", 2.0, "KYHIEU", own=True); d.line(5600, 100, 5600, -300, "KYHIEU")
    d.txt(5800, -650, '1"-CH-101-A1', 2.0)
    d.txt(1300, 1750, "V-101", 2.0); d.note((5600, 400), ["ĐỒNG HỒ ÁP SUẤT PI-101"]); d.note((9000, -300), ["ĐI TIÊU THỤ"])

def khi_nen(d):
    d.fig("SƠ ĐỒ HỆ KHÍ NÉN", 50, can=("note",), loai="sodo")
    hop(d, 0, 0, 1500, 900, ["MÁY NÉN"]); hop(d, 2500, 0, 1300, 900, ["BÌNH TÍCH"]); hop(d, 4800, 0, 1300, 900, ["MÁY SẤY"]); mui_ten(d, 1500, 450, 2500, 450); mui_ten(d, 3800, 450, 4800, 450)
    d.pl([(6100, 450), (10500, 450)], lop="ONG")
    for x in (6800, 7800, 8800, 9800): d.pl([(x, 450), (x, 900), (x + 300, 900), (x + 300, -800)], lop="ONG"); d.sym("van", x + 300, -300); d.sym("diem_khi", x + 300, -1200)
    d.note((8300, 450), ["ỐNG CHÍNH DỐC 1% VỀ ĐIỂM XẢ (D THEO KỸ SƯ)"]); d.note((6800, 900), ["NHÁNH LẤY TỪ ĐỈNH ỐNG CHÍNH"]); d.note((10100, -1200), ["ĐIỂM LẤY KHÍ + VAN"]); d.chu_giai()

def kho_lanh(d):
    d.fig("MẶT BẰNG KHO LẠNH", 100, can=("dim", "note"))
    d.hrect(0, 0, 6000, 100, "cachnhiet"); d.hrect(0, 7900, 6000, 8000, "cachnhiet"); d.hrect(0, 100, 100, 7900, "cachnhiet"); d.hrect(5900, 100, 6000, 7900, "cachnhiet", vien=True)
    for x in range(1100, 6000, 1100): d.line(x, 0, x, 100, "THAY")
    d.rect(2500, -150, 3700, 0, "THIETBI"); d.sym("dan_lanh", 3000, 7500); d.sym("dan_nong", 3000, 9500); d.pl([(3000, 7500), (3000, 9500)], lop="ONG"); d.sym("phieu", 3800, 7500)
    d.dim((0, 8000), (6000, 8000), (3000, 10800)); d.dim((6000, 0), (6000, 8000), (6600, 4000)); d.dim((0, 0), (1100, 0), (550, -700), "1100 (KHỔ PANEL)")
    d.note((50, 4000), ["PANEL CÁCH NHIỆT DÀY 100 (NHÀ CUNG CẤP)"]); d.note((3100, -75), ["CỬA KHO LẠNH 1200"]); d.note((3800, 7500), ["THOÁT NƯỚC XẢ ĐÁ"]); d.note((3000, 9500), ["CỤM MÁY NÉN (KỸ SƯ NHIỆT CHỌN)"]); d.chu_giai()
    d.fig("CHI TIẾT CHÂN PANEL - NỀN", 5, can=("dim", "hatch", "note"))
    d.hrect(0, 0, 100, 600, "cachnhiet"); d.hrect(-300, -150, 800, 0, "btct"); d.hrect(100, -100, 800, 0, "cachnhiet"); d.hrect(100, 0, 800, 100, "btct")
    d.pl([(-50, 0), (-50, 150), (0, 150)], lop="CAT")
    d.dim((0, 600), (100, 600), (50, 680)); d.dim((800, -100), (800, 0), (880, -50)); d.dim((800, 0), (800, 100), (880, 50))
    d.note((50, 400), ["PANEL TƯỜNG"]); d.note((450, -50), ["CÁCH NHIỆT NỀN"]); d.note((450, 50), ["SÀN BTCT HOÀN THIỆN"]); d.note((-50, 100), ["THANH U CHÂN PANEL + KEO"])

def mat_troi(d):
    d.fig("MẶT BẰNG BỐ TRÍ TẤM PIN", 200, can=("dim", "note"))
    d.rect(0, 0, 20000, 10000, "NEN")
    for r in range(4):
        for c in range(9):
            x = 700 + c * 2100; y = 700 + r * 2200; d.rect(x, y, x + 2000, y + 1100, "THIETBI")
            if c == 0: d.txt(x - 600, y + 300, "S%d" % (r + 1), 2.2)
    d.sym("tu_dien", 21500, 1000)
    d.dim((700, 700), (2700, 700), (1700, -900), "2000 (DATASHEET)"); d.dim((0, 0), (20000, 0), (10000, -2000)); d.dim((20000, 0), (20000, 10000), (22800, 5000))
    d.note((1700, 9500), ["LỐI BẢO TRÌ"]); d.note((10000, 2900), ["TẤM PIN (KÍCH THƯỚC THEO DATASHEET)"]); d.note((21500, 1000), ["INVERTER + TỦ AC/DC"]); d.chu_giai()
    d.fig("SƠ ĐỒ MỘT SỢI ĐIỆN MẶT TRỜI", 50, can=("note",), loai="sodo")
    for i in range(4): d.rect(0, i * 900, 1200, i * 900 + 600, "THIETBI"); d.txt(100, i * 900 + 150, "S%d" % (i + 1), 2.2); d.line(1200, i * 900 + 300, 2500, i * 900 + 300, "DAY")
    hop(d, 2500, 0, 1400, 3300, ["TỦ DC"]); mui_ten(d, 3900, 1650, 5000, 1650, "DAY"); hop(d, 5000, 1100, 1600, 1100, ["INVERTER"]); mui_ten(d, 6600, 1650, 7700, 1650, "DAY"); hop(d, 7700, 1100, 1400, 1100, ["TỦ AC"]); mui_ten(d, 9100, 1650, 10500, 1650, "DAY")
    d.note((10000, 1650), ["ĐẤU NỐI LƯỚI (THEO ĐIỆN LỰC)"]); d.note((1900, 1200), ["SỐ TẤM/CHUỖI DO KỸ SƯ TÍNH"])

def tba(d):
    d.fig("SƠ ĐỒ MỘT SỢI TRẠM BIẾN ÁP", 50, can=("note",), loai="sodo")
    d.line(0, 6000, 0, 4800, "DAY"); d.sym("van", 0, 4500); d.line(0, 4200, 0, 3700, "DAY")
    d.circ(0, 3300, 400, "THIETBI"); d.circ(0, 2700, 400, "THIETBI"); d.line(0, 2300, 0, 1800, "DAY"); d.rect(-200, 1400, 200, 1800, "THIETBI")
    d.line(-3000, 1200, 3000, 1200, "DAY")
    for x in (-2000, 0, 2000): d.line(x, 1200, x, 300, "DAY"); d.rect(x - 150, 300, x + 150, 600, "THIETBI")
    d.note((0, 5500), ["LƯỚI TRUNG THẾ"]); d.note((0, 4500), ["DAO CẮT / CẦU CHÌ (THEO MẪU ĐIỆN LỰC)"]); d.note((400, 3000), ["MÁY BIẾN ÁP (CÔNG SUẤT THEO THIẾT KẾ DUYỆT)"]); d.note((200, 1600), ["MCCB TỔNG HẠ THẾ"]); d.note((2000, 450), ["CÁC LỘ RA"])
    d.fig("MẶT BẰNG TIẾP ĐỊA TRẠM", 50, can=("dim", "note"))
    d.rect(0, 0, 3000, 2000, "NEN")
    for x, y in ((0, 0), (3000, 0), (0, 2000), (3000, 2000)): d.sym("coc_dia", x, y)
    d.rect(0, 0, 3000, 2000, "DAY"); d.dim((0, -400), (3000, -400), (1500, -900)); d.dim((3400, 0), (3400, 2000), (3900, 1000))
    d.note((1500, 2000), ["MẠCH VÒNG TIẾP ĐỊA (THEO MẪU ĐIỆN LỰC)"]); d.chu_giai()

def tu_dien_cn(d):
    d.fig("SƠ ĐỒ ĐỘNG LỰC - KHỞI ĐỘNG SAO/TAM GIÁC", 20, can=("note",), loai="sodo")
    for i, x in enumerate((0, 300, 600)): d.line(x, 3000, x, 400, "DAY"); d.txt(x - 60, 3100, "L%d" % (i + 1), 2.2)
    d.rect(-150, 2400, 750, 2700, "THIETBI"); d.txt(800, 2500, "Q1", 2.2)
    for y, t in ((1900, "K1"), (1300, "K2"), (700, "K3")): d.rect(-150, y, 750, y + 300, "THIETBI"); d.txt(800, y + 100, t, 2.2)
    d.circ(300, 100, 300, "THIETBI"); d.txt(250, 50, "M", 2.5)
    d.note((300, 2550), ["APTOMAT (MÃ HÃNG THEO DANH MỤC)"]); d.note((300, 1450), ["CONTACTOR (THEO KỸ SƯ)"]); d.note((300, 100), ["ĐỘNG CƠ M1"])
    d.fig("BỐ TRÍ THIẾT BỊ TRONG TỦ", 5, can=("dim", "note"))
    d.rect(0, 0, 600, 800, "CAT")
    for i, y in enumerate((650, 500, 350)): d.rect(50, y, 550, y + 100, "THAY"); d.txt(60, y + 40, ["Q1", "K1 K2 K3", "RN + ĐỒNG HỒ"][i], 2.0)
    d.rect(50, 100, 550, 180, "THAY")
    d.dim((0, 800), (600, 800), (300, 880)); d.dim((600, 0), (600, 800), (680, 400)); d.note((300, 140), ["HÀNG KẸP X1"]); d.note((550, 700), ["THANH RAY DIN"])

def cs_ngoai(d):
    d.fig("MẶT BẰNG CHIẾU SÁNG ĐƯỜNG NỘI BỘ", 1000, can=("dim", "note"))
    d.line(0, 0, 150000, 0, "THAY"); d.line(0, 7000, 150000, 7000, "THAY")
    for i, x in enumerate(range(5000, 150000, 30000)): d.sym("den_duong", x, 8500); d.txt(x - 1500, 13500, "C%d" % (i + 1), 2.2, "THIETBI")
    d.line(0, 9500, 150000, 9500, "DAY"); d.sym("tu_dien", -3000, 9500)
    d.dim((5000, 8500), (35000, 8500), (20000, 19000), "30000 (THEO TÍNH TOÁN ĐỘ RỌI)"); d.dim((0, 0), (0, 7000), (-6000, 3500))
    d.note((80000, 9500), ["CÁP NGẦM (TIẾT DIỆN THEO KỸ SƯ)"]); d.note((-3000, 9500), ["TỦ CHIẾU SÁNG"]); d.chu_giai()
    d.fig("CHI TIẾT MÓNG CỘT ĐÈN", 20, can=("dim", "hatch", "note"))
    d.hrect(-400, -1000, 400, 0, "bt"); d.hrect(-1000, -1200, 1000, 0, "dat", vien=False); d.hrect(-100, 0, 100, 2000, "thep")
    for x in (-250, 250): d.rect(x - 12, -800, x + 12, 100, "KHUAT")
    d.dim((-400, -1000), (400, -1000), (0, -1400)); d.dim((400, -1000), (400, 0), (700, -500)); d.dim((-250, 100), (250, 100), (0, 250))
    d.note((0, -500), ["MÓNG BÊ TÔNG (MẪU ĐỊNH HÌNH)"]); d.note((250, -300), ["BU LÔNG NEO"]); d.note((0, 1200), ["CỘT ĐÈN (DATASHEET)"])

SPECS = {
 "skill_dien_chieu_sang": ("Điện chiếu sáng", dien_cs), "skill_dien_o_cam_tu_dien": ("Ổ cắm, tủ điện, phụ tải", dien_oc), "skill_dien_nhe": ("Điện nhẹ", dien_nhe),
 "skill_cap_thoat_nuoc": ("Cấp thoát nước trong nhà", ctn), "skill_dieu_hoa": ("Điều hòa - thông gió", dieu_hoa), "skill_chong_set_tiep_dia": ("Chống sét - tiếp địa", chong_set),
 "skill_pccc_bao_chay": ("Báo cháy tự động", pccc_bao), "skill_pccc_chua_chay": ("Chữa cháy", pccc_chua), "skill_pccc_thoat_nan": ("Thoát nạn", pccc_thoat),
 "skill_bo_tri_day_chuyen": ("Bố trí dây chuyền", day_chuyen), "skill_duong_ong_cong_nghe": ("P&ID cấp hóa chất", pid), "skill_khi_nen_hoi": ("Hệ khí nén", khi_nen),
 "skill_kho_lanh": ("Kho lạnh", kho_lanh), "skill_dien_mat_troi": ("Điện mặt trời áp mái", mat_troi), "skill_tram_bien_ap": ("Trạm biến áp", tba),
 "skill_tu_dien_cong_nghiep": ("Tủ điện công nghiệp", tu_dien_cn), "skill_chieu_sang_ngoai_troi": ("Chiếu sáng ngoài trời", cs_ngoai),
}
