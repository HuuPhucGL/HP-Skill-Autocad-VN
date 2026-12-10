# -*- coding: utf-8 -*-
"""THU VIEN VE BAN VE KY THUAT CHAY NGAM (accoreconsole) - dung chung cho cac skill nganh.
- Moi hinh (fig) ve o vung Model rieng, co ty le rieng, tu dat chu thich, tieu de, tu dan trang A3 va in PDF.
- Tu soat: hinh vua kho giay, chu khong chong nhau, du hatch/kich thuoc/chu thich theo yeu cau.
Cach dung: xem chay_thu.py. Ngay viet: 10/12/2026"""
import math

LAYERS = {  # ten: (mau, kieu net, net in mm)
 "CAT": (1, "CONTINUOUS", 0.5), "THAY": (8, "CONTINUOUS", 0.18), "KHUAT": (8, "HIDDEN", 0.18),
 "TRUC": (1, "CENTER", 0.13), "HATCH": (8, "CONTINUOUS", 0.09), "DIM": (3, "CONTINUOUS", 0.13),
 "TEXT": (2, "CONTINUOUS", 0.18), "KYHIEU": (4, "CONTINUOUS", 0.25), "THIETBI": (5, "CONTINUOUS", 0.35),
 "ONG": (6, "CONTINUOUS", 0.4), "DAY": (30, "CONTINUOUS", 0.25), "NEN": (9, "CONTINUOUS", 0.13),
 "RANH": (1, "PHANTOM", 0.35), "VP": (7, "CONTINUOUS", 0.09), "KHUNG": (7, "CONTINUOUS", 0.35),
}
VL = {  # vat lieu -> [(mau hatch, he so ty le x mau so ty le)]
 "btct": [("ANSI31", 0.38), ("AR-CONC", 0.025)], "bt": [("AR-CONC", 0.025)], "gach": [("ANSI31", 0.6)],
 "vua": [("AR-SAND", 0.025)], "cat": [("AR-SAND", 0.04)], "dat": [("EARTH", 0.5)], "da": [("ANSI37", 0.2)],
 "go": [("ANSI36", 0.25)], "thep": [("ANSI31", 0.18)], "thep2": [("ANSI32", 0.18)], "nhom": [("ANSI38", 0.18)],
 "co": [("GRASS", 0.06)], "soi": [("GRAVEL", 0.06)], "nuoc": [("ANSI33", 0.5)], "cachnhiet": [("INSUL", 0.12)],
 "chongtham": [("SOLID", 0)], "dac": [("SOLID", 0)], "luoi": [("NET", 0.5)], "nhat": [("DOTS", 0.3)],
}
GLYPH = {  # ky hieu thiet bi: ten hien thi
 "den": "ĐÈN", "den_hat": "ĐÈN HẮT / LED DÂY", "cong_tac": "CÔNG TẮC", "o_cam": "Ổ CẮM", "tu_dien": "TỦ ĐIỆN",
 "dau_khoi": "ĐẦU BÁO KHÓI", "dau_nhiet": "ĐẦU BÁO NHIỆT", "nut_an": "NÚT ẤN BÁO CHÁY", "chuong": "CHUÔNG BÁO CHÁY",
 "trung_tam": "TỦ TRUNG TÂM BÁO CHÁY", "sprinkler": "ĐẦU PHUN SPRINKLER", "hong_nuoc": "HỌNG NƯỚC VÁCH TƯỜNG",
 "binh": "BÌNH CHỮA CHÁY", "exit": "ĐÈN EXIT", "su_co": "ĐÈN CHIẾU SÁNG SỰ CỐ", "camera": "CAMERA",
 "wifi": "BỘ PHÁT WIFI", "o_mang": "Ổ MẠNG", "tu_mang": "TỦ MẠNG", "chuong_hinh": "CHUÔNG HÌNH",
 "van": "VAN", "bom": "BƠM", "dong_ho": "ĐỒNG HỒ NƯỚC", "phieu": "PHỄU THU / HỐ THU", "dan_lanh": "DÀN LẠNH",
 "dan_nong": "DÀN NÓNG", "quat": "QUẠT HÚT", "kim_thu": "KIM THU SÉT", "coc_dia": "CỌC TIẾP ĐỊA",
 "hop_kt": "HỘP KIỂM TRA TIẾP ĐỊA", "den_duong": "CỘT ĐÈN", "bec": "BÉC TƯỚI", "van_khu": "VAN KHU TƯỚI",
 "tru_ch": "TRỤ CỨU HỎA", "ho_ga": "HỐ GA", "may": "THIẾT BỊ / MÁY", "diem_khi": "ĐIỂM LẤY KHÍ",
 "binh_nong": "BÌNH NƯỚC NÓNG", "may_nen": "MÁY NÉN KHÍ", "bon": "BỒN / BỂ",
}

def u(s):
    return "".join(c if ord(c) < 128 else "\\U+%04X" % ord(c) for c in str(s)).replace('"', '\\"')

class Doc:
    def __init__(self, tieu_de):
        self.tieu_de = tieu_de; self.out = []; self.figs = []; self.cur = None; self.lop = None
        self.out.append('(setvar "CMDECHO" 0)(setvar "OSMODE" 0)(setvar "FILEDIA" 0)(setvar "EXPERT" 5)(setvar "HPASSOC" 0)(setvar "PSLTSCALE" 1)(setvar "LTSCALE" 1)(setvar "MSLTSCALE" 1)')
        self.out.append('(entmake (list (cons 0 "STYLE") (cons 100 "AcDbSymbolTableRecord") (cons 100 "AcDbTextStyleTableRecord") (cons 2 "HP-ARIAL") (cons 70 0) (cons 40 0.0) (cons 41 1.0) (cons 3 "arial.ttf")))')
        self.out.append('(command "_.-LINETYPE" "_L" "CENTER,HIDDEN,PHANTOM,DASHED" "acadiso.lin" "")')
        for n, (c, lt, lw) in LAYERS.items():
            self.out.append('(command "_.-LAYER" "_N" "%s" "_C" "%d" "%s" "_L" "%s" "%s" "_LW" "%s" "%s" "")' % (n, c, n, lt, n, lw, n))
        self.out.append('(command "_.-LAYER" "_P" "_N" "VP" "")')
        self.out.append('(setvar "DIMTXSTY" "HP-ARIAL")(setvar "DIMTXT" 2.5)(setvar "DIMASZ" 1.8)(setvar "DIMEXO" 1.0)(setvar "DIMEXE" 1.5)(setvar "DIMDEC" 0)(setvar "DIMTIH" 0)(setvar "DIMTOH" 0)(setvar "DIMTAD" 1)(setvar "DIMGAP" 0.8)(setvar "DIMBLK" "_ARCHTICK")(setvar "DIMCLRD" 3)(setvar "DIMCLRE" 3)')
    # ---------- hinh ----------
    def fig(self, ten, tyle, can=("dim",), loai="hinh"):
        i = len(self.figs)
        ox = (self.figs[-1]["b"][2] + 3000 * max(tyle, self.figs[-1]["s"])) if self.figs else 0
        self.cur = dict(ten=ten, s=tyle, ox=ox, oy=0, b=[1e18, 1e18, -1e18, -1e18], texts=[], notes=[],
                        nh=0, nd=0, can=set(can), loai=loai, sym=set(), vc=[], dl=[])
        self.figs.append(self.cur)
        self.out.append('(setq hpm%da (entlast))' % i)  # moc: thuc the cua hinh i bat dau sau day (dung cho dan to trong Model)
        self.out.append('(setvar "DIMSCALE" %s)(setvar "DIMLFAC" 1.0)' % tyle)
        return self
    def _p(self, x, y):
        c = self.cur; X, Y = x + c["ox"], y + c["oy"]
        b = c["b"]; b[0] = min(b[0], X); b[1] = min(b[1], Y); b[2] = max(b[2], X); b[3] = max(b[3], Y)
        return X, Y
    def _ps(self, x, y): X, Y = self._p(x, y); return '"%s,%s"' % (round(X, 3), round(Y, 3))
    def L(self, n):
        if n != self.lop: self.out.append('(setvar "CLAYER" "%s")' % n); self.lop = n
        return self
    def mm(self, v): return v * self.cur["s"]
    def _vc(self, x1, y1, x2, y2, ten):
        c = self.cur; self.cur["vc"].append((x1 + c["ox"], y1 + c["oy"], x2 + c["ox"], y2 + c["oy"], ten))
    def pl(self, pts, dong=False, lop=None):
        if lop: self.L(lop)
        self.out.append('(command "_.PLINE" %s %s)' % (" ".join(self._ps(*p) for p in pts), '"_C"' if dong else '""'))
    def line(self, x1, y1, x2, y2, lop=None): self.pl([(x1, y1), (x2, y2)], lop=lop)
    def rect(self, x1, y1, x2, y2, lop=None): self.pl([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], True, lop)
    def circ(self, x, y, r, lop=None):
        if lop: self.L(lop)
        self._p(x - r, y - r); self._p(x + r, y + r)
        self.out.append('(command "_.CIRCLE" %s %s)' % (self._ps(x, y), round(r, 3)))
    def arc(self, x, y, r, a1, a2, lop=None):
        if lop: self.L(lop)
        self._p(x - r, y - r); self._p(x + r, y + r)
        self.out.append('(command "_.ARC" "_C" %s %s %s)' % (self._ps(x, y), self._ps(x + r * math.cos(math.radians(a1)), y + r * math.sin(math.radians(a1))), self._ps(x + r * math.cos(math.radians(a2)), y + r * math.sin(math.radians(a2)))))
    def hatch(self, pts, vl, vien=True, goc=0):
        self.pl(pts, True, "CAT" if vien else "HATCH"); self.out.append('(setq e (entlast))')
        self.L("HATCH")
        for pat, k in VL[vl]:
            if pat == "SOLID": self.out.append('(command "_.-HATCH" "_P" "SOLID" "_S" e "" "")')
            else: self.out.append('(command "_.-HATCH" "_P" "%s" %s %s "_S" e "" "")' % (pat, round(k * self.cur["s"], 4), goc))
        self.cur["nh"] += 1
    def hrect(self, x1, y1, x2, y2, vl, vien=True): self.hatch([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], vl, vien)
    def txt(self, x, y, s, h=2.5, lop="TEXT", goc=0, own=False):
        if str(s).strip() == "": return
        self.L(lop); H = self.mm(h); X, Y = self._p(x, y); self._p(x + len(str(s)) * H * 0.85, y + H)
        if goc == 0 and not own: self.cur["texts"].append((X, Y, X + len(str(s)) * H * 0.85, Y + H, str(s)))
        self.out.append('(entmake (list (cons 0 "TEXT") (cons 8 "%s") (cons 7 "HP-ARIAL") (cons 10 (list %s %s 0)) (cons 40 %s) (cons 50 %s) (cons 1 "%s")))' % (lop, round(X, 3), round(Y, 3), round(H, 3), math.radians(goc), u(s)))
    def dim(self, p1, p2, loc, ovr=None, lop="DIM"):
        self.L(lop); self.cur["nd"] += 1; self._p(*loc); sc = self.cur["s"]
        doc = (p1[0] == p2[0]) or (p1[1] != p2[1] and not (min(p1[0], p2[0]) <= loc[0] <= max(p1[0], p2[0])))
        nt = len(ovr) if ovr else len("%g" % round(abs((p2[1] - p1[1]) if doc else (p2[0] - p1[0]))))
        if doc:
            ya, yb = sorted((p1[1], p2[1])); m = (ya + yb) / 2; w = nt * 2.5 * 0.85 * sc
            self.cur["dl"].append((loc[0] - 0.5 * sc + self.cur["ox"], ya + self.cur["oy"], loc[0] + 0.5 * sc + self.cur["ox"], yb + self.cur["oy"], "đường kích thước"))
            self.cur["dl"].append((loc[0] - 3.6 * sc + self.cur["ox"], m - w / 2 + self.cur["oy"], loc[0] + self.cur["ox"], m + w / 2 + self.cur["oy"], "số kích thước"))
        else:
            xa, xb = sorted((p1[0], p2[0])); m = (xa + xb) / 2; w = nt * 2.5 * 0.85 * sc
            self.cur["dl"].append((xa + self.cur["ox"], loc[1] - 0.5 * sc + self.cur["oy"], xb + self.cur["ox"], loc[1] + 0.5 * sc + self.cur["oy"], "đường kích thước"))
            self.cur["dl"].append((m - w / 2 + self.cur["ox"], loc[1] + self.cur["oy"], m + w / 2 + self.cur["ox"], loc[1] + 3.6 * sc + self.cur["oy"], "số kích thước"))
        self.out.append('(command "_.DIMLINEAR" %s %s %s%s)' % (self._ps(*p1), self._ps(*p2), ('"_T" "%s" ' % u(ovr)) if ovr else "", self._ps(*loc)))
    def dimc(self, pts, doc, off, ovr=None):  # chuoi kich thuoc: doc=True (dung) / False (ngang); off = toa do duong dim
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            if doc: self.dim((off - self.mm(3) if False else a[0], a[1]), (b[0], b[1]), (off, (a[1] + b[1]) / 2), (ovr or {}).get(i))
            else: self.dim((a[0], a[1]), (b[0], b[1]), ((a[0] + b[0]) / 2, off), (ovr or {}).get(i))
    def cao_do(self, x, y, nhan):
        s = self.cur["s"]; self.L("KYHIEU")
        self.pl([(x, y), (x - 1.6 * s, y + 2.6 * s), (x + 1.6 * s, y + 2.6 * s)], True)
        self.line(x, y + 2.6 * s, x + 14 * s, y + 2.6 * s); self._vc(x - 1.6 * s, y, x + max(14, len(nhan) * 1.9) * s, y + 5.5 * s, "cao độ " + nhan); self.txt(x + 2 * s, y + 3.2 * s, nhan, 2.2, "KYHIEU", own=True)
    def truc(self, x, y, nhan, huong="duoi"):
        s = self.cur["s"]; r = 4 * s
        dx, dy = {"duoi": (0, -r), "tren": (0, r), "trai": (-r, 0), "phai": (r, 0)}[huong]
        self.circ(x + dx, y + dy, r, "KYHIEU"); self._vc(x + dx - r, y + dy - r, x + dx + r, y + dy + r, "trục " + nhan); self.txt(x + dx - 1.2 * s * len(nhan), y + dy - 1.5 * s, nhan, 3, "KYHIEU", own=True)
    def cat(self, x1, y1, x2, y2, nhan):  # ky hieu mat cat tren mat bang
        s = self.cur["s"]; self.L("KYHIEU"); ang = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(ang), math.cos(ang)
        for (x, y) in ((x1, y1), (x2, y2)):
            self.pl([(x - math.cos(ang) * 6 * s, y - math.sin(ang) * 6 * s), (x, y)])
            self.pl([(x, y), (x + nx * 6 * s, y + ny * 6 * s)])
            self.pl([(x + nx * 4.5 * s - math.cos(ang) * 1.2 * s, y + ny * 4.5 * s - math.sin(ang) * 1.2 * s), (x + nx * 6 * s, y + ny * 6 * s), (x + nx * 4.5 * s + math.cos(ang) * 1.2 * s, y + ny * 4.5 * s + math.sin(ang) * 1.2 * s)])
            self.txt(x + nx * 7.5 * s - 1.2 * s, y + ny * 7.5 * s - 1.5 * s, nhan, 3.5, "KYHIEU", own=True)
    def bac(self, x, y, goc=90):  # mui ten huong Bac
        s = self.cur["s"]; self.circ(x, y, 6 * s, "KYHIEU"); self.pl([(x, y + 6 * s), (x - 2 * s, y - 4 * s), (x, y - 2 * s), (x + 2 * s, y - 4 * s)], True, "KYHIEU"); self.txt(x - 1 * s, y + 7 * s, "B", 3, "KYHIEU", own=True)
    def note(self, pt, dong):
        self.cur["notes"].append((pt, dong if isinstance(dong, list) else [dong]))
    def sym(self, loai, x, y):
        s = self.cur["s"]; r = 2.2 * s; self.L("THIETBI"); c = self.cur; c["sym"].add(loai)
        if not getattr(self, "_trong_chu_giai", False): self._vc(x - r * 1.2, y - r, x + r * 1.2, y + r * 1.6, "ký hiệu " + loai)
        if loai in ("den",): self.circ(x, y, r); self.line(x - r * .7, y - r * .7, x + r * .7, y + r * .7); self.line(x - r * .7, y + r * .7, x + r * .7, y - r * .7)
        elif loai == "cong_tac": self.circ(x, y, r * .45); self.line(x, y, x + r * 1.2, y + r * 1.2)
        elif loai == "o_cam": self.arc(x, y, r, 0, 180); self.line(x - r, y, x + r, y); self.line(x - r * .4, y + r, x - r * .4, y + r * 1.6); self.line(x + r * .4, y + r, x + r * .4, y + r * 1.6)
        elif loai in ("dau_khoi", "dau_nhiet", "dong_ho", "bom", "quat", "camera", "wifi", "may_nen", "coc_dia", "kim_thu", "den_duong"):
            self.circ(x, y, r); self.txt(x - r * .45, y - r * .5, {"dau_khoi": "S", "dau_nhiet": "H", "dong_ho": "M", "bom": "B", "quat": "Q", "camera": "C", "wifi": "W", "may_nen": "MN", "coc_dia": "E", "kim_thu": "K", "den_duong": "Đ"}[loai], 2.0, "THIETBI", own=True)
        elif loai in ("nut_an", "chuong", "trung_tam", "tu_dien", "hong_nuoc", "exit", "su_co", "o_mang", "tu_mang", "chuong_hinh", "phieu", "dan_lanh", "dan_nong", "hop_kt", "ho_ga", "may", "diem_khi", "binh_nong", "bon", "van_khu", "tru_ch"):
            w = r * (2.4 if loai in ("dan_lanh", "dan_nong", "trung_tam", "tu_dien", "exit", "tu_mang", "may", "bon") else 1.4)
            self.rect(x - w / 2, y - r * .7, x + w / 2, y + r * .7)
            self.txt(x - w / 2 + r * .15, y - r * .45, {"nut_an": "N", "chuong": "CB", "trung_tam": "FACP", "tu_dien": "TĐ", "hong_nuoc": "HN", "exit": "EXIT", "su_co": "SC", "o_mang": "LAN", "tu_mang": "RACK", "chuong_hinh": "CH", "phieu": "PT", "dan_lanh": "DL", "dan_nong": "DN", "hop_kt": "KT", "ho_ga": "HG", "may": "M", "diem_khi": "K", "binh_nong": "BN", "bon": "BỒN", "van_khu": "VK", "tru_ch": "TCH"}[loai], 1.8, "THIETBI", own=True)
        elif loai == "sprinkler": self.circ(x, y, r * .6); [self.line(x + r * .6 * math.cos(a), y + r * .6 * math.sin(a), x + r * math.cos(a), y + r * math.sin(a)) for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2)]
        elif loai == "binh": self.pl([(x - r, y - r * .8), (x + r, y - r * .8), (x, y + r)], True)
        elif loai == "van": self.pl([(x - r, y - r * .6), (x + r, y + r * .6), (x + r, y - r * .6), (x - r, y + r * .6)], True)
        elif loai == "bec": self.circ(x, y, r * .5); self.arc(x, y, r * 1.2, 20, 160)
        elif loai == "den_hat": self.line(x - r * 2, y, x + r * 2, y); self.circ(x - r * 2, y, r * .3); self.circ(x + r * 2, y, r * .3)
        else: self.circ(x, y, r)
    def chu_giai(self, x=None, y=None):  # bang ky hieu: ve o mep phai sau ghi chu
        self.cur["chu_giai"] = True
    def _ve_chu_giai(self, x, y):
        s = self.cur["s"]; ds = sorted(self.cur["sym"]); y0 = y; self._trong_chu_giai = True
        self.txt(x, y0, "BẢNG KÝ HIỆU", 3); y0 -= 8 * s
        for k in ds:
            self.sym(k, x + 4 * s, y0 + 1.2 * s); self.txt(x + 12 * s, y0, GLYPH.get(k, k), 2.2); y0 -= 7 * s
        self._trong_chu_giai = False
    def bang(self, x, y, cot, hang, hh=6.5):  # cot: [(tieu de, rong mm)]; x,y goc tren trai
        cot = [(t, max(w, (max([len(str(t))] + [len(str(r[j])) for r in hang]) * 2.2 * 0.85) + 3)) for j, (t, w) in enumerate(cot)]
        s = self.cur["s"]; W = sum(w for _, w in cot) * s; n = len(hang) + 1; self.L("KHUNG")
        self.rect(x, y - n * hh * s, x + W, y)
        for i in range(1, n): self.line(x, y - i * hh * s, x + W, y - i * hh * s, "THAY")
        xx = x
        for j, (t, w) in enumerate(cot):
            if j: self.line(xx, y, xx, y - n * hh * s, "THAY")
            self.txt(xx + 1.2 * s, y - hh * s + 2 * s, t, 2.2)
            for i, r in enumerate(hang): self.txt(xx + 1.2 * s, y - (i + 2) * hh * s + 2 * s, r[j], 2.2)
            xx += w * s
        return y - n * hh * s
    def bang_thep(self, x, y, ds):
        """Bang thong ke thep kieu bo ho so KC: ds = [(so_hieu, cau_kien, phi_mm, dai_1_thanh_mm, so_thanh_1_ck, so_ck)].
        Tong dai va khoi luong TINH bang cong thuc (kg/m = pi*d^2/4 * 7850e-6), khong go so tay. Tra ve (y_day_bang, tong_kg)."""
        hang = []; tong = 0.0
        for sh, ck, d, L, n1, nck in ds:
            nt = n1 * nck; dai = nt * L / 1000.0; kg = dai * math.pi * d * d / 4 * 7.85e-3; tong += kg
            hang.append([str(sh), ck, "Ø%g" % d, "%g" % L, str(n1), str(nck), str(nt), "%.2f" % dai, "%.2f" % kg])
        hang.append(["", "TỔNG", "", "", "", "", "", "", "%.2f" % tong])
        yb = self.bang(x, y, [("SH", 8), ("CẤU KIỆN", 20), ("Ø", 9), ("DÀI 1 THANH (mm)", 22), ("SỐ THANH/CK", 19), ("SỐ CK", 10), ("TỔNG THANH", 18), ("TỔNG DÀI (m)", 16), ("K.LƯỢNG (kg)", 16)], hang)
        return yb, round(tong, 2)
    def ghi_chu_chung(self, x, y, dong, ky_hieu=None):
        """Khoi GHI CHU CHUNG + BANG KY HIEU (dau bo mon Nuoc, Dien, PCCC theo bo mau). ky_hieu = [(ma_ky_hieu, dien_giai)]."""
        s = self.cur["s"]  # tieu de "GHI CHU CHUNG" la ten hinh (fig), khong ghi lap
        for i, t in enumerate(dong, 1): self.txt(x, y, "%d. %s" % (i, t), 2.5); y -= 5 * s
        if ky_hieu:
            y -= 4 * s; self.txt(x, y, "BẢNG KÝ HIỆU", 3.5); y -= 3 * s
            y = self.bang(x, y, [("KÝ HIỆU", 18), ("DIỄN GIẢI", 60)], [list(k) for k in ky_hieu])
        return y
    def ngat(self, x1, y1, x2, y2):  # net ngat zig-zag
        s = self.cur["s"]; mx, my = (x1 + x2) / 2, (y1 + y2) / 2; ang = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(ang), math.cos(ang); d = 2 * s
        self.pl([(x1, y1), (mx - math.cos(ang) * d, my - math.sin(ang) * d), (mx + nx * d * 1.5, my + ny * d * 1.5), (mx - nx * d * 1.5, my - ny * d * 1.5), (mx + math.cos(ang) * d, my + math.sin(ang) * d), (x2, y2)], lop="THAY")
    # ---------- ket thuc hinh: chu thich + tieu de ----------
    def _ket(self):
        c = self.cur; s = c["s"]
        if c["notes"]:
            g = list(c["b"]); cx = (g[0] + g[2]) / 2 - c["ox"]
            for ben in ("phai", "trai"):
                ds = sorted([n for n in c["notes"] if (n[0][0] >= cx) == (ben == "phai")], key=lambda n: -n[0][1])
                if not ds: continue
                y = g[3] - c["oy"]
                for pt, dong in ds:
                    w = max(len(t) for t in dong) * 2.5 * s * 0.85
                    x0 = (g[2] - c["ox"]) + 10 * s if ben == "phai" else (g[0] - c["ox"]) - 10 * s - w
                    y = min(y, pt[1] + 3 * s)
                    for k, t in enumerate(dong): self.txt(x0, y - k * 4 * s, t, 2.5)
                    yb = y - (len(dong) - 1) * 4 * s - 1 * s
                    self.line(x0 - 1 * s, yb, x0 + w, yb, "TEXT")
                    self.line(pt[0], pt[1], (x0 - 1 * s) if ben == "phai" else (x0 + w), yb, "TEXT"); self.circ(pt[0], pt[1], 0.5 * s, "TEXT")
                    y = yb - 5 * s
        if c.get("chu_giai"): self._ve_chu_giai(c["b"][2] - c["ox"] + 10 * s, c["b"][3] - c["oy"])
        # Ten hinh theo bo mau TKTC: chu hoa, canh giua duoi hinh, gach chan, dong duoi ghi TL
        b = c["b"]; ten = c["ten"].upper(); tl = {"bang": "", "trac": "", "sodo": "KHÔNG TỶ LỆ"}.get(c["loai"], "TL: 1/%g" % s)
        xm = (b[0] + b[2]) / 2 - c["ox"]; w1 = len(ten) * 0.8 * 3.5 * s; yt = b[1] - c["oy"] - 8 * s
        self.txt(xm - w1 / 2, yt, ten, 3.5); self.line(xm - w1 / 2, yt - 1.2 * s, xm + w1 / 2, yt - 1.2 * s, "TEXT")
        if tl: self.txt(xm - len(tl) * 0.8 * 2.5 * s / 2, yt - 5 * s, tl, 2.5)
    # ---------- dan trang + in ----------
    def ket_thuc(self, thu_muc, ten_file, che_do="layout"):
        """che_do="layout": moi to la 1 Layout A3 + viewport (mac dinh theo quy chuan anh Phuc).
        che_do="model": kieu bo ho so TKTC mau - moi to la khung A3 phong theo ty le dat trong Model, hinh cung ty le gom chung to, in theo Window."""
        loi = []
        for i, c in enumerate(self.figs):
            self.out.append('(setq hpm%db (entlast))' % i); self.cur = c; self._ket(); self.out.append('(setq hpm%dc (entlast))' % i)
        for c in self.figs:
            w = (c["b"][2] - c["b"][0]) / c["s"] + 8; h = (c["b"][3] - c["b"][1]) / c["s"] + 8; c["w"], c["h"] = w, h
            if w > 390 or h > 246: loi.append("Hình '%s' %.0fx%.0f mm vượt khổ A3 → giảm tỷ lệ/tách" % (c["ten"], w, h))
            if "dim" in c["can"] and c["nd"] == 0: loi.append("Hình '%s' thiếu kích thước" % c["ten"])
            if "hatch" in c["can"] and c["nh"] == 0: loi.append("Hình '%s' thiếu hatch vật liệu" % c["ten"])
            if "note" in c["can"] and not c["notes"]: loi.append("Hình '%s' thiếu chú thích" % c["ten"])
            t = c["texts"]
            for i in range(len(t)):
                for j in range(i + 1, len(t)):
                    a, b2 = t[i], t[j]
                    if a[0] < b2[2] and b2[0] < a[2] and a[1] < b2[3] and b2[1] < a[3]:
                        loi.append("Hình '%s': chữ chồng nhau '%s' / '%s'" % (c["ten"], a[4][:25], b2[4][:25]))
            v = c["vc"]
            for a in t:
                for o in v:
                    if a[0] < o[2] and o[0] < a[2] and a[1] < o[3] and o[1] < a[3]: loi.append("Hình '%s': chữ '%s' đè %s" % (c["ten"], a[4][:25], o[4]))
            for o in c["dl"]:
                for a in t:
                    if a[0] < o[2] and o[0] < a[2] and a[1] < o[3] and o[1] < a[3]: loi.append("Hình '%s': chữ '%s' đè %s" % (c["ten"], a[4][:25], o[4]))
                for a in v:
                    if a[0] < o[2] and o[0] < a[2] and a[1] < o[3] and o[1] < a[3]: loi.append("Hình '%s': %s đè %s" % (c["ten"], a[4], o[4]))
            for i in range(len(v)):
                for j in range(i + 1, len(v)):
                    a, o = v[i], v[j]
                    if a[0] < o[2] and o[0] < a[2] and a[1] < o[3] and o[1] < a[3]: loi.append("Hình '%s': %s đè %s" % (c["ten"], a[4], o[4]))
        # xep hinh: first-fit tren cac ke (shelf) cua moi to A3, vung 15..405 x 22..268
        to = []  # moi to: dict(ke=[[y_tren, cao, x_tiep]], y_con=...)
        for c in sorted(self.figs, key=lambda c: (c["s"], -c["h"]) if che_do == "model" else (0, -c["h"])):
            dat = False
            for t in to:
                if che_do == "model" and t["ds"][0]["s"] != c["s"]: continue  # Model: 1 to chi 1 ty le
                for k in t["ke"]:
                    if c["h"] <= k[1] + 0.01 and k[2] + c["w"] <= 405:
                        c["vp"] = (k[2], k[0] - c["h"], k[2] + c["w"], k[0]); k[2] += c["w"] + 3; t["ds"].append(c); dat = True; break
                if dat: break
                if t["y"] - c["h"] >= 22:
                    t["ke"].append([t["y"], c["h"], 15 + c["w"] + 3]); c["vp"] = (15, t["y"] - c["h"], 15 + c["w"], t["y"]); t["y"] -= c["h"] + 3; t["ds"].append(c); dat = True; break
            if not dat:
                t = dict(ke=[[268, c["h"], 15 + c["w"] + 3]], y=268 - c["h"] - 3, ds=[c]); c["vp"] = (15, 268 - c["h"], 15 + c["w"], 268); to.append(t)
        to = [t["ds"] for t in to]
        if che_do == "model": return self._dan_model(to, thu_muc, ten_file, loi)
        n = len(to); pdfs = []
        for i, ds in enumerate(to, 1):
            lo = "T%02d" % i
            self.out.append('(command "_.LAYOUT" "_N" "%s")(setvar "CTAB" "%s")(command "_.PSPACE")(setvar "CLAYER" "KHUNG")' % (lo, lo))
            self.out.append('(command "_.RECTANG" "10,10" "410,287")(command "_.ZOOM" "_W" "0,0" "420,297")')
            self.out.append('(entmake (list (cons 0 "TEXT") (cons 8 "TEXT") (cons 7 "HP-ARIAL") (cons 10 (list 15 276 0)) (cons 40 4.0) (cons 1 "%s")))' % u("%s - TỜ %02d/%02d (BẢN VẼ THỬ - SỐ LIỆU GIẢ ĐỊNH)" % (self.tieu_de.upper(), i, n)))
            self.out.append('(setvar "CLAYER" "VP")')
            for c in ds:
                x1, y1, x2, y2 = c["vp"]; cx = (c["b"][0] + c["b"][2]) / 2; cy = (c["b"][1] + c["b"][3]) / 2
                self.out.append('(command "_.MVIEW" "%s,%s" "%s,%s")' % (round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2)))
                self.out.append('(command "_.MSPACE")(setvar "CVPORT" (cdr (assoc 69 (entget (entlast)))))(command "_.ZOOM" "_C" "%s,%s" "1/%gxp")(command "_.PSPACE")' % (round(cx, 2), round(cy, 2), c["s"]))
            pdfs.append("%s/%s_%s.pdf" % (thu_muc, ten_file, lo))
        self.out.append('(command "_.SAVEAS" "2018" "%s/%s.dwg")' % (thu_muc, ten_file))
        self.out.append('(setvar "CMDECHO" 1)(setvar "BACKGROUNDPLOT" 0)')
        for i, p in enumerate(pdfs, 1):
            self.out += ["-PLOT", "Y", "T%02d" % i, "DWG To PDF.pc3", "ISO_full_bleed_A3_(420.00_x_297.00_MM)", "M", "L", "N", "L", "1:1", "0,0", "Y", "monochrome.ctb", "Y", "N", "N", "N", "\"%s\"" % p, "Y", "Y"]
        self.out.append('(command "_.QSAVE")')
        return "\n".join(self.out) + "\n", pdfs, loi

    def _dan_model(self, to, thu_muc, ten_file, loi):
        """Dan to trong Model: chep (COPY) thuc the tung hinh vao khung A3 x ty le, dat duoi vung ve; in Window 1:S."""
        n = len(to); pdfs = []; ymin = min(c["b"][1] for c in self.figs); yo = ymin - 20000
        self.out.append("(defun hp-gom (m1 m2 ss / e) (setq e (if m1 (entnext m1) (entnext))) (while (and e (not (eq e (entnext m2))) ) (ssadd e ss) (setq e (entnext e))) ss)")
        nf = len(self.figs); cuoi = []
        for i, ds in enumerate(to, 1):
            S = ds[0]["s"]; yo -= 297 * S + 5000; xo = 0
            self.out.append('(setvar "CLAYER" "KHUNG")(command "_.RECTANG" "%g,%g" "%g,%g")' % (xo + 10 * S, yo + 10 * S, xo + 410 * S, yo + 287 * S))
            self.out.append('(entmake (list (cons 0 "TEXT") (cons 8 "TEXT") (cons 7 "HP-ARIAL") (cons 10 (list %g %g 0)) (cons 40 %g) (cons 1 "%s")))' % (xo + 15 * S, yo + 276 * S, 4.0 * S, u("%s - TỜ %02d/%02d (BẢN VẼ THỬ - SỐ LIỆU GIẢ ĐỊNH)" % (self.tieu_de.upper(), i, n))))
            for c in ds:
                k = self.figs.index(c); x1, y1, x2, y2 = c["vp"]
                sx = (c["b"][0] + c["b"][2]) / 2; sy = (c["b"][1] + c["b"][3]) / 2; dx = xo + (x1 + x2) / 2 * S; dy = yo + (y1 + y2) / 2 * S
                ket1 = ("hpm%da" % (k + 1)) if k + 1 < nf else "hpm0b"
                self.out.append('(setq ss (ssadd))(hp-gom hpm%da %s ss)(hp-gom hpm%db hpm%dc ss)' % (k, ket1, k, k))
                self.out.append('(if (> (sslength ss) 0) (command "_.COPY" ss "" "%g,%g" "%g,%g"))' % (sx, sy, dx, dy))
            p = "%s/%s_M%02d.pdf" % (thu_muc, ten_file, i); pdfs.append(p); cuoi.append((p, S, xo, yo))
        self.out.append('(command "_.SAVEAS" "2018" "%s/%s.dwg")' % (thu_muc, ten_file))
        self.out.append('(setvar "CMDECHO" 1)(setvar "BACKGROUNDPLOT" 0)(setvar "CTAB" "Model")')
        for p, S, xo, yo in cuoi:
            self.out += ["-PLOT", "Y", "Model", "DWG To PDF.pc3", "ISO_full_bleed_A3_(420.00_x_297.00_MM)", "M", "L", "N", "W", "%g,%g" % (xo, yo), "%g,%g" % (xo + 420 * S, yo + 297 * S), "1:%g" % S, "0,0", "Y", "monochrome.ctb", "Y", "A", "\"%s\"" % p, "N", "Y"]
        self.out.append('(command "_.QSAVE")')
        return "\n".join(self.out) + "\n", pdfs, loi
