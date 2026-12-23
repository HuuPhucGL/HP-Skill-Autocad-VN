# -*- coding: utf-8 -*-
"""KHUNG_VE.PY - loi ve ngam ban ve ket cau BTCT bang accoreconsole (khong mo giao dien AutoCAD).
Cong dung : sinh file .scr, ve 1:1 trong Model tu file mau HP (.dwt), chu va kich thuoc Annotative,
            dan Layout A3 + viewport khoa ty le, in PDF. KHONG ve khung ten, KHONG dung block GH.A3.
Cach dung : xem hinh_ket_cau.py va ve_thu.py. Goi tu PowerShell (Bash lam hong tham so /i /s).
In model  : moi to co them VUNG IN trong Model (khung khong in, layer DefPoints, xdata HP_TO), hinh nam dung vi tri
            nhu tren giay. In tu Model ra cung ket qua voi in tu Layout; to co nhieu ty le thi moi ty le 1 vung in,
            xuat() tu chong cac lop thanh 1 trang PDF. Sua hinh trong Model thi Layout doi theo (chi co 1 hinh goc).
Ngay viet : 17/12/2026. Sua: 23/12/2026 (trinh bay ca Model va Layout)"""
import math, os, shutil, subprocess
from PIL import ImageFont

ACC = r"C:\Program Files\Autodesk\AutoCAD 2023\accoreconsole.exe"
DWT = os.environ.get("HP_DWT") or r"D:\ONLINE BUSINESS\DỰ ÁN TOOLS AUTOCAD\LISP CAD PHỤC VỤ SKILL KIẾN TRÚC\11-Chuan-HP\261208 - Mau HP A3 150.dwt"   # may khac: dat bien moi truong HP_DWT = duong dan file mau .dwt
# vai tro -> layer chuan HP (tuong ung layer trong ban mau: xem references/quy_cach_mau.md muc 3)
LOP = {"thep": "1 - Thep chu HP", "dai": "1 - Thep dai HP", "btong": "1 - Net thay HP", "manh": "1 - Net manh HP",
       "khuat": "1 - Net khuat HP", "truc": "2 - Truc HP", "dim": "1 - Dim HP", "chu": "2 - Text-ghichu HP",
       "tieude": "2 - Text-tieude HP", "kyhieu": "2 - Kyhieu HP", "hatch": "1 - Hatch HP", "vp": "DefPoints"}
STYLE = {2.0: "KC-20", 2.5: "KC-25", 3.5: "KC-35", 5.0: "KC-50"}   # cao chu tren giay (mm), Annotative, Arial
VUNG = (20, 15, 350, 285)          # vung ve tren A3 (mm); dai phai 350-420 de trong cho khung ten


def u(s):
    return "".join(c if ord(c) < 128 else "\\U+%04X" % ord(c) for c in str(s)).replace('"', '\\"')


_F = {}
def rong(s, h, dam=False):         # be rong thuc cua chu Arial (mm giay), do bang file font cua Windows
    if dam not in _F: _F[dam] = ImageFont.truetype(r"C:\Windows\Fonts\%s" % ("arialbd.ttf" if dam else "arial.ttf"), 1000)
    return _F[dam].getlength(str(s)) / 716 * h      # 716/1000 = chieu cao chu hoa cua Arial


class BanVe:
    """1 file .dwg gom nhieu to; moi to nhieu hinh, moi hinh 1 ty le rieng; hinh cung to cung ty le nam chung 1 vung in trong Model."""
    def __init__(self):
        self.o = []; self.to_ = []; self.h = None; self.x_ke = 0.0
        o = self.o.append
        o('(setvar "CMDECHO" 0)(setvar "OSMODE" 0)(setvar "FILEDIA" 0)(setvar "EXPERT" 5)(setvar "HPASSOC" 0)(setvar "ATTREQ" 0)(setvar "MIRRTEXT" 0)')
        o('(setq hp:ds nil)(foreach x (dictsearch (namedobjdict) "ACAD_LAYOUT") (if (and (= (car x) 3) (/= (strcase (cdr x)) "MODEL")) (setq hp:ds (cons (cdr x) hp:ds))))')
        o('(setvar "CTAB" "Model")(foreach l hp:ds (command "_.-LAYOUT" "_D" l))')
        o('(if (setq ss (ssget "_X")) (command "_.ERASE" ss ""))')
        o('(repeat 4 (command "_.-PURGE" "_B" "*" "_N"))')
        o('(setvar "PSLTSCALE" 1)(setvar "MSLTSCALE" 1)(setvar "LTSCALE" 1)(setvar "CELTSCALE" 0.4)(setvar "ANNOAUTOSCALE" 0)(setvar "HPLAYER" ".")')
        for h, n in STYLE.items():
            o('(command "_.-STYLE" "%s" "%s" "_A" "_Y" "_N" %s 1 0 "_N" "_N")' % (n, "arialbd.ttf" if h == 5.0 else "arial.ttf", h))
        o('(command "_.-DIMSTYLE" "_R" "KT-Annotative")')
        o('(setvar "DIMTXSTY" "KC-20")(setvar "DIMASZ" 1.2)(setvar "DIMBLK" "_ARCHTICK")(setvar "DIMDEC" 0)(setvar "DIMTAD" 1)(setvar "DIMTIH" 0)(setvar "DIMTOH" 0)(setvar "DIMEXO" 1)(setvar "DIMEXE" 1)(setvar "DIMDLE" 1)(setvar "DIMGAP" 0.7)(setvar "DIMTMOVE" 2)')
        o('(command "_.-DIMSTYLE" "_S" "KC-Annotative")')
        o('(defun hp:tl (n / d co) (setq d (dictsearch (namedobjdict) "ACAD_SCALELIST")) (foreach x d (if (= (car x) 350) (if (= (cdr (assoc 300 (entget (cdr x)))) n) (setq co T)))) (if (not co) (command "_.-SCALELISTEDIT" "_A" n n "_E")) (setvar "CANNOSCALE" n))')

    # ---- to va hinh ----
    def to(self, so, ten):         # so = "KC-05"; ten = ten ban ve (ghi goc duoi phai vung ve, nhu ban mau)
        self.to_.append(dict(so=so, ten=ten, hinh=[], vung={})); return self

    def hinh(self, ten, tl, giay, goc=(0, 0)):
        """ten: ten hinh (None = khong ghi). tl: mau so ty le. giay=(x1,y1,x2,y2) mm tren A3. goc: diem Model cua hinh nam o TAM khung nhin."""
        x1, y1, x2, y2 = giay; w, c = (x2 - x1) * tl, (y2 - y1) * tl
        t = self.to_[-1]
        if tl not in t["vung"]:                      # vung in A3 cua to nay o ty le nay, xep hang ngang theo thu tu to
            t["vung"][tl] = self.x_ke; self.x_ke += 420 * tl + max(4000, 40 * tl); self._vung(t, tl)
        ox, oy = t["vung"][tl] + (x1 + x2) / 2 * tl, (y1 + y2) / 2 * tl
        self.h = dict(ten=ten, s=tl, giay=giay, dx=ox - goc[0], dy=oy - goc[1], tam=(ox, oy), goc=goc, w=w, c=c, chu=[], n=0)
        self.to_[-1]["hinh"].append(self.h)
        self.o.append('(hp:tl "1:%d")' % tl)
        if ten:
            yt = goc[1] - c / 2 + 8 * tl; b = rong(ten, 3.5) * tl / 2
            self.chu(goc[0], yt, ten, 3.5, "G", lop="tieude")
            self.net([(goc[0] - b, yt - 3 * tl), (goc[0] + b, yt - 3 * tl)], "tieude")
            if tl > 1: self.chu(goc[0], yt - 5.5 * tl, "TL: 1/%d" % tl, 2.0, "G")
        return self

    def _vung(self, t, tl):
        """ve vung in A3 (khong in ra giay) + ten to o ty le dau tien, dung vi tri nhu tren Layout"""
        x, o = t["vung"][tl], self.o.append; o('(hp:tl "1:%d")' % tl)
        d = " ".join("(10 %.3f %.3f)" % (x + a * tl, b * tl) for a, b in ((0, 0), (420, 0), (420, 297), (0, 297)))
        o('(regapp "HP_TO")(entmake \'((0 . "LWPOLYLINE") (100 . "AcDbEntity") (8 . "%s") (100 . "AcDbPolyline") (90 . 4) (70 . 1) %s (-3 ("HP_TO" (1000 . "%s") (1000 . "%s") (1070 . %d)))))' % (LOP["vp"], d, u(t["so"]), u(t["ten"]), tl))
        o('(entmake \'((0 . "TEXT") (8 . "%s") (10 %.3f %.3f 0.0) (40 . %g) (1 . "%s")))' % (LOP["vp"], x, 303 * tl, 8 * tl, u("%s - TL 1/%d" % (t["so"], tl))))
        if len(t["vung"]) == 1: self._ten_to(t, x, tl)

    def _ten_to(self, t, x=0, k=1):    # ten ban ve lon goc duoi phai; k = 1 tren Layout, = ty le trong Model
        f = lambda a, b: "%.3f,%.3f" % (x + a * k, b * k); T = t["ten"].upper(); a = VUNG[2] - 4
        self._l("tieude"); self.o.append('(command "_.-TEXT" "_S" "KC-50" "_J" "_MR" "_non" "%s" 0 "%s")' % (f(a, VUNG[1] + 6), u(T)))
        self.o.append('(command "_.PLINE" "_non" "%s" "_W" 0 0 "_non" "%s" "")' % (f(a - rong(T, 5.0, True), VUNG[1] + 2), f(a, VUNG[1] + 2)))

    def mm(self, v): return v * self.h["s"]          # mm tren giay -> don vi Model

    def p(self, q):
        h = self.h; X, Y = q[0] + h["dx"], q[1] + h["dy"]
        if abs(X - h["tam"][0]) > h["w"] / 2 + 1 or abs(Y - h["tam"][1]) > h["c"] / 2 + 1: h["n"] += 1
        return '"_non" "%.3f,%.3f"' % (X, Y)

    def _l(self, lop): self.o.append('(setvar "CLAYER" "%s")' % LOP[lop])

    # ---- net ----
    def net(self, pts, lop="btong", kin=False, rong_net=0):
        self._l(lop); self.o.append('(command "_.PLINE" %s "_W" %g %g %s %s)' % (self.p(pts[0]), rong_net, rong_net, " ".join(self.p(q) for q in pts[1:]), '"_C"' if kin else '""'))

    def cn(self, x1, y1, x2, y2, lop="btong"): self.net([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], lop, True)

    def tron(self, x, y, r, lop="btong"):
        self.p((x - r, y - r)); self.p((x + r, y + r))      # de soat() bat duoc vong tron tran khung nhin
        self._l(lop); self.o.append('(command "_.CIRCLE" %s %g)' % (self.p((x, y)), r))

    def cham(self, x, y, d):       # thanh thep bi cat: cham dac, to toi thieu 0.8 mm tren giay de in thay ro
        d = max(d, self.mm(0.8)); self._l("thep")
        self.o.append('(command "_.DONUT" 0 %g %s "")' % (d, self.p((x, y))))

    def ngat(self, a, b):          # net ngat zic-zac giua a va b
        s = self.h["s"]; L = math.dist(a, b); t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-t[1], t[0]); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        f = lambda i, j: (m[0] + t[0] * i * s + n[0] * j * s, m[1] + t[1] * i * s + n[1] * j * s)
        self.net([(a[0] - t[0] * 2 * s, a[1] - t[1] * 2 * s), f(-1, 0), f(-.4, 2), f(.4, -2), f(1, 0), (b[0] + t[0] * 2 * s, b[1] + t[1] * 2 * s)], "manh")

    def to_mau(self, pts, mau="AR-CONC", tl=0.02, goc=0, vien=None):
        """mau hatch; tl = he so nhan mau so ty le (AR-CONC 0.02, ANSI31 0.5, SOLID bo qua)"""
        self.net(pts, vien or "hatch", True); self.o.append('(setq hp:e (entlast))'); self._l("hatch")
        self.o.append('(command "_.-HATCH" "_P" "SOLID" "_S" hp:e "" "")' if mau == "SOLID" else '(command "_.-HATCH" "_P" "%s" %g %g "_S" hp:e "" "")' % (mau, tl * self.h["s"], goc))
        if not vien: self.o.append('(entdel hp:e)')

    # ---- chu, ky hieu ----
    def chu(self, x, y, s, h=2.0, can="T", goc=0, lop="chu"):
        """can: T = trai, G = giua, P = phai (theo chieu ngang, giua chieu cao)"""
        b = rong(s, h) * self.h["s"]; k = h * self.h["s"] / 2; x0 = {"T": x, "G": x - b / 2, "P": x - b}[can]
        if goc == 0: self.h["chu"].append((x0, y - k, x0 + b, y + k, str(s)))
        self._l(lop); self.o.append('(command "_.-TEXT" "_S" "%s" "_J" "%s" %s %g "%s")' % (STYLE[h], {"T": "_ML", "G": "_MC", "P": "_MR"}[can], self.p((x, y)), goc, u(s)))

    def so_hieu(self, x, y, n, r=2.3):   # so hieu thep trong vong tron
        self.tron(x, y, self.mm(r), "chu"); self.chu(x, y, n, 2.0, "G")

    def ghi_thep(self, diem, gay, n, s, ben="P"):
        """Ghi thep kieu ban mau: cac diem tren thanh -> noi toi gay (x,y) -> gach ngang ra vong so hieu; chu nam tren gach.
        diem: danh sach diem tren thanh; ben: P = keo sang phai, T = sang trai."""
        dau = 1 if ben == "P" else -1; L = self.mm(rong(s, 2.0) + 3); x, y = gay
        for q in diem: self.net([q, gay], "manh")
        self.net([gay, (x + dau * L, y)], "manh"); self.chu(x + dau * L / 2, y + self.mm(1.6), s, 2.0, "G")
        self.so_hieu(x + dau * (L + self.mm(2.3)), y, n)

    def cao_do(self, x, y, s, ben="P"):
        m = self.mm; d = 1 if ben == "P" else -1; self._l("kyhieu")
        self.net([(x, y), (x - m(1.5), y + m(2)), (x + m(1.5), y + m(2))], "kyhieu", True)
        self.net([(x - d * m(3), y), (x + d * m(4), y)], "kyhieu"); self.net([(x, y + m(2)), (x + d * m(rong(s, 2.0) + 3), y + m(2))], "kyhieu")
        self.chu(x + d * m(2), y + m(3.6), s, 2.0, "T" if d > 0 else "P", lop="kyhieu")

    def ky_hieu_cat(self, a, b, n, nhin):
        """vet cat tai 2 dau a, b; nhin = vecto huong nhin (0,1)/(1,0)..."""
        m = self.mm; t = ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
        for q, k in ((a, -1), (b, 1)):
            self.net([q, (q[0] + k * t[0] * m(5), q[1] + k * t[1] * m(5))], "kyhieu", rong_net=m(0.5))
            self.chu(q[0] + k * t[0] * m(2.5) + nhin[0] * m(3), q[1] + k * t[1] * m(2.5) + nhin[1] * m(3), n, 2.5, "G", lop="kyhieu")

    def truc(self, a, b, n, dau="dau"):   # duong truc a->b, vong truc o dau a (hoac "cuoi")
        self.net([a, b], "truc"); q, z = (a, b) if dau == "dau" else (b, a); L = math.dist(q, z); r = self.mm(4)
        c = (q[0] + (q[0] - z[0]) / L * r, q[1] + (q[1] - z[1]) / L * r); self.tron(c[0], c[1], r, "kyhieu"); self.chu(c[0], c[1], n, 2.5, "G", lop="kyhieu")

    def dim(self, pts, vi_tri, doc=False, ghi=None):
        """chuoi kich thuoc qua cac toa do pts (x neu ngang, y neu doc). vi_tri = (toa do chan dim, toa do duong dim). ghi={chi so: chu thay}."""
        chan, dg = vi_tri; self._l("dim")
        for i in range(len(pts) - 1):
            a, b = sorted(pts[i:i + 2])
            if b - a < 1: continue
            A, B, C = ((chan, a), (chan, b), (dg, (a + b) / 2)) if doc else ((a, chan), (b, chan), ((a + b) / 2, dg))
            t = (ghi or {}).get(i); self.o.append('(command "_.DIMLINEAR" %s %s %s %s %s)' % (self.p(A), self.p(B), '"_V"' if doc else '"_H"', '"_T" "%s"' % u(t) if t else "", self.p(C)))

    def ghi_chu(self, x, y, dong, h=2.5):
        self.chu(x, y, "GHI CHÚ:", 2.5, lop="tieude")
        for i, t in enumerate(dong, 1): self.chu(x, y - i * self.mm(h * 1.9), t, h)

    def bang(self, x, y, cot, hang, cao=6):
        """bang chu; cot=[(ten, rong mm)], hang=[[...]]; tra ve y day bang"""
        m = self.mm; W = sum(c[1] for c in cot); n = len(hang) + 1
        for i in range(n + 1): self.net([(x, y - i * m(cao)), (x + m(W), y - i * m(cao))], "manh")
        xx = x
        for j, (t, w) in enumerate(cot):
            self.net([(xx, y), (xx, y - n * m(cao))], "manh")
            for i, v in enumerate([t] + [r[j] for r in hang]): self.chu(xx + m(w / 2), y - m(cao * (i + .5)), v, 2.0, "G")
            xx += m(w)
        self.net([(xx, y), (xx, y - n * m(cao))], "manh"); return y - n * m(cao)

    # ---- tu soat, dan to, in ----
    def soat(self):
        loi = []
        for t in self.to_:
            g = [h["giay"] for h in t["hinh"]]
            for i, a in enumerate(g):
                if a[0] < VUNG[0] or a[1] < VUNG[1] or a[2] > VUNG[2] or a[3] > VUNG[3]: loi.append("%s: khung hinh %d ra ngoai vung ve" % (t["so"], i + 1))
                for b in g[i + 1:]:
                    if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]: loi.append("%s: 2 khung hinh chong nhau %s %s" % (t["so"], a, b))
            for h in t["hinh"]:
                if h["n"]: loi.append("%s / %s: %d diem nam ngoai khung nhin" % (t["so"], h["ten"], h["n"]))
                L, gx, gy = h["chu"], h["goc"][0], h["goc"][1]
                for i, a in enumerate(L):
                    if a[0] < gx - h["w"] / 2 or a[2] > gx + h["w"] / 2: loi.append("%s / %s: chu '%s' bi cat mep" % (t["so"], h["ten"], a[4][:30]))
                    for b in L[i + 1:]:
                        if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]: loi.append("%s / %s: chu chong '%s' - '%s'" % (t["so"], h["ten"], a[4][:25], b[4][:25]))
        return loi

    def xuat(self, thu_muc, ten, ctb="HP-KT-A3.ctb", dwt=DWT, in_pdf=True, cho=300, in_model=True):
        """Ve + luu .dwg + in PDF tung to tu Layout va tu Model. Khong ghi de file da co. Tra ve (dwg, [pdf], [loi])."""
        loi = self.soat(); os.makedirs(thu_muc, exist_ok=True); tm = os.path.abspath(thu_muc); dwg = os.path.join(tm, ten + ".dwg")
        if os.path.exists(dwg): raise FileExistsError(dwg + " da co - doi ten file moi, khong ghi de")
        lam = os.path.join(os.environ["TEMP"], "hp_kc_%d" % os.getpid()); os.makedirs(lam, exist_ok=True)
        shutil.copy(dwt, os.path.join(lam, "nen.dwg")); o = list(self.o); q = lam.replace("\\", "/"); pdf = []; pdf_m = []
        for i, t in enumerate(self.to_, 1):
            o.append('(command "_.-LAYOUT" "_N" "%s")(setvar "CTAB" "%s")(command "_.PSPACE")(if (setq ss (ssget "_X" (list (cons 0 "VIEWPORT") (cons 410 "%s") (cons -4 ">") (cons 69 1)))) (command "_.ERASE" ss ""))(command "_.ZOOM" "_W" "_non" "-5,-5" "_non" "425,302")' % ((t["so"],) * 3))   # ca to phai nam trong man hinh, khung nhin ngoai man hinh khong kich hoat duoc
            giu, self.o = self.o, o; self._ten_to(t); self.o = giu
            for h in t["hinh"]:
                x1, y1, x2, y2 = h["giay"]; o.append('(setvar "CLAYER" "%s")(command "_.MVIEW" "_non" "%g,%g" "_non" "%g,%g")(setq hp:v (entlast))' % (LOP["vp"], x1, y1, x2, y2))
                o.append('(command "_.MSPACE")(setvar "CVPORT" (cdr (assoc 69 (entget hp:v))))(setvar "CANNOSCALE" "1:%d")(command "_.ZOOM" "_C" "_non" "%.3f,%.3f" "1/%dxp")(command "_.PSPACE")(command "_.MVIEW" "_L" "_ON" hp:v "")' % (h["s"], h["tam"][0], h["tam"][1], h["s"]))
        o.append('(command "_.-LAYOUT" "_D" "Layout1")(setvar "CTAB" "Model")(command "_.ZOOM" "_E")(setvar "CTAB" "%s")' % self.to_[0]["so"])
        o.append('(command "_.SAVEAS" "2018" "%s/ra.dwg")(setvar "CMDECHO" 1)(setvar "BACKGROUNDPLOT" 0)' % q)
        if in_pdf:
            for t in self.to_:
                pdf.append(os.path.join(tm, "%s - %s.pdf" % (ten, t["so"])))
                o += ["-PLOT", "Y", t["so"], "DWG To PDF.pc3", "ISO_full_bleed_A3_(420.00_x_297.00_MM)", "M", "L", "N", "L", "1:1", "0,0", "Y", ctb, "Y", "N", "N", "N", '"%s/%s.pdf"' % (q, t["so"]), "Y", "Y"]
        if in_model:
            o.append('(setvar "CTAB" "Model")(command "_.UCS" "_W")(command "_.PLAN" "_W")(setvar "ANNOALLVISIBLE" 0)')
            for t in self.to_:
                for tl, x in t["vung"].items():
                    o += ['(setvar "CANNOSCALE" "1:%d")' % tl, "-PLOT", "Y", "Model", "DWG To PDF.pc3", "ISO_full_bleed_A3_(420.00_x_297.00_MM)", "M", "L", "N", "W", "%.3f,0" % x, "%.3f,%d" % (x + 420 * tl, 297 * tl),
                          "1=%d" % tl, "0,0", "Y", ctb, "Y", "A", '"%s/M_%s_%d.pdf"' % (q, t["so"], tl), "N", "Y"]
            o.append('(setvar "CTAB" "%s")' % self.to_[0]["so"])
        if in_pdf or in_model: o.append('(command "_.QSAVE")')
        o += ["QUIT", "Y"]
        scr = os.path.join(lam, "ve.scr"); open(scr, "w", encoding="ascii").write("\n".join(o) + "\n")
        with open(os.path.join(lam, "ve.log"), "wb") as f:
            pr = subprocess.Popen('"%s" /i "%s" /s "%s" /l en-US' % (ACC, os.path.join(lam, "nen.dwg"), scr), stdout=f, cwd=lam)
            try: pr.wait(cho)
            except subprocess.TimeoutExpired: pr.kill(); loi.append("AutoCAD ngam qua %d giay" % cho)
        nk = open(os.path.join(lam, "ve.log"), "rb").read().decode("utf-16", "ignore").splitlines()
        loi += ["AutoCAD: " + x.strip() for x in nk if any(k in x for k in ("; error", "Invalid", "Unknown command", "*Cancel*", "bad argument"))][:15]
        if not os.path.exists(os.path.join(lam, "ra.dwg")): return None, [], loi + ["Khong luu duoc dwg, xem " + os.path.join(lam, "ve.log")]
        shutil.copy(os.path.join(lam, "ra.dwg"), dwg)
        for t in self.to_ if in_model else []:      # chong cac lop ty le cua 1 to thanh 1 trang
            lop = [os.path.join(lam, "M_%s_%d.pdf" % (t["so"], tl)) for tl in t["vung"]]; thieu = [g for g in lop if not os.path.exists(g)]
            if thieu: loi.append("Khong in duoc tu Model %s (%d vung)" % (t["so"], len(thieu))); continue
            d = os.path.join(tm, "%s - Model - %s.pdf" % (ten, t["so"])); self._chong(lop, d); pdf_m.append(d)
        for t, d in zip(self.to_, pdf):
            g = os.path.join(lam, t["so"] + ".pdf")
            if os.path.exists(g): shutil.copy(g, d)
            else: loi.append("Khong in duoc " + t["so"])
        return dwg, pdf + pdf_m, loi

    @staticmethod
    def _chong(lop, dich):
        if len(lop) == 1: shutil.copy(lop[0], dich); return
        import pymupdf
        ra = pymupdf.open(lop[0])
        for g in lop[1:]:
            with pymupdf.open(g) as n: ra[0].show_pdf_page(ra[0].rect, n, 0)
        ra.save(dich, garbage=3, deflate=True); ra.close()
