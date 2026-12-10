# -*- coding: utf-8 -*-
"""Ham dung hinh dung chung cho ban ve mau cac skill. Ngay viet: 10/12/2026"""
import math
T1, T2 = 220, 110  # tuong (GIA DINH)

def tuong(d, x1, y1, x2, y2, day=T1, ho=()):
    """Tuong thang (ngang/doc) quanh truc, co lo cua ho=[(a,b)] theo toa do doc tuong."""
    if y1 == y2:
        a0, a1 = min(x1, x2), max(x1, x2); doan = [];
        cur = a0
        for a, b in sorted(ho): doan.append((cur, a)); cur = b
        doan.append((cur, a1))
        for a, b in doan:
            if b - a > 1: d.hrect(a, y1 - day / 2, b, y1 + day / 2, "gach")
    else:
        a0, a1 = min(y1, y2), max(y1, y2); doan = []; cur = a0
        for a, b in sorted(ho): doan.append((cur, a)); cur = b
        doan.append((cur, a1))
        for a, b in doan:
            if b - a > 1: d.hrect(x1 - day / 2, a, x1 + day / 2, b, "gach")

def cua_di(d, x, y, rong, huong="len", ben="trai"):
    """Cua di 1 canh tai lo bat dau (x,y) tren tuong ngang; huong mo len/xuong."""
    sg = 1 if huong == "len" else -1; xa = x if ben == "trai" else x + rong
    d.line(xa, y, xa, y + sg * rong, "THAY")
    if ben == "trai": d.arc(xa, y, rong, 0 if sg > 0 else -90, 90 if sg > 0 else 0, "THAY")
    else: d.arc(xa, y, rong, 90 if sg > 0 else 180, 180 if sg > 0 else 270, "THAY")

def cua_so(d, x1, x2, y, day=T1):
    for k in (-day / 2, -day / 6, day / 6, day / 2): d.line(x1, y + k, x2, y + k, "THAY")

PHONG = [("P.KHÁCH + BẾP", 250, 4000, 22.5), ("P.NGỦ", 250, 8500, 14.4), ("H.LANG", 3350, 6050, 3.6), ("WC", 3350, 8500, 4.5)]

def mb_nha(d, ten_phong=True, kich_thuoc=True, xam=False):
    """Mat bang nha mau 5000x9000 (GIA DINH). Truc A,B (x=0,5000); 1,2,3 (y=0,4500,9000)."""
    if xam:
        d.L("NEN")
        for (a, b, c, e) in [(0, 0, 5000, 0), (5000, 0, 5000, 9000), (5000, 9000, 0, 9000), (0, 9000, 0, 0)]:
            d.line(a, b, c, e, "NEN")
        d.line(0, 4500, 5000, 4500, "NEN"); d.line(3200, 4500, 3200, 9000, "NEN"); d.line(3200, 6500, 5000, 6500, "NEN")
    else:
        tuong(d, 0, 0, 5000, 0, ho=[(1500, 3300)]); tuong(d, 0, 9000, 5000, 9000, ho=[(800, 2400)])
        tuong(d, 0, -110, 0, 9110); tuong(d, 5000, -110, 5000, 9110)
        tuong(d, 110, 4500, 4890, 4500, T2, ho=[(3700, 4600)]); tuong(d, 3200, 4555, 3200, 8890, T2, ho=[(5000, 5800)])
        tuong(d, 3255, 6500, 4890, 6500, T2, ho=[(3800, 4500)])
        cua_di(d, 1500, 110, 900); cua_di(d, 2400, 110, 900, ben="phai"); cua_so(d, 800, 2400, 9000)
        d.line(3255, 5000, 3255 - 800, 5000, "THAY"); d.arc(3255, 5000, 800, 90, 180, "THAY")
        cua_di(d, 3800, 6445, 700, "xuong")
    if ten_phong:
        for t, x, y, s in PHONG:
            d.txt(x, y, t, 2.2); d.txt(x, y - 4 * d.cur["s"], "S=%.1fm²" % s, 2.0)
    if kich_thuoc:
        s = d.cur["s"]
        d.dimc_ngang = None
        for (a, b) in [(-110, 1500), (1500, 3300), (3300, 5110)]: d.dim((a, -110), (b, -110), ((a + b) / 2, -8 * s))
        d.dim((0, -110), (5000, -110), (2500, -16 * s)); d.dim((-110, -110), (5110, -110), (2500, -24 * s))
        for (a, b) in [(0, 4500), (4500, 9000)]: d.dim((-110, a), (-110, b), (-8 * s, (a + b) / 2))
        d.dim((-110, -110), (-110, 9110), (-16 * s, 4500))
        for x, n in ((0, "A"), (5000, "B")): d.truc(x, -28 * s, n)
        for y, n in ((0, "1"), (4500, "2"), (9000, "3")): d.truc(-28 * s, y, n, "trai")

def lop_cat(d, x, y, rong, lop, ghi=True, ngat=True):
    """Mat cat nhieu lop tu tren xuong: lop=[(day, vat_lieu, nhan)]. Tra ve y day."""
    yy = y
    for day, vl, nhan in lop:
        d.hrect(x, yy - day, x + rong, yy, vl)
        if ghi and nhan: d.note((x + rong * 0.7, yy - day / 2), nhan)
        yy -= day
    if ngat: d.ngat(x, y + 0.3 * (y - yy), x, yy - 0.3 * (y - yy)) if False else None
    yk = y
    for day, vl, nhan in lop:
        if day / d.cur["s"] >= 8: d.dim((x, yk), (x, yk - day), (x - 6 * d.cur["s"], yk - day / 2))
        yk -= day
    d.dim((x + rong, y), (x + rong, yy), (x + rong + 6 * d.cur["s"], (y + yy) / 2), "%g" % (y - yy))
    return yy

def hop(d, x, y, w, h, nhan, lop="THIETBI"):
    d.rect(x, y, x + w, y + h, lop)
    for k, t in enumerate(nhan if isinstance(nhan, list) else [nhan]):
        d.txt(x + 1.5 * d.cur["s"], y + h - (4 + 4 * k) * d.cur["s"], t, 2.2)

def mui_ten(d, x1, y1, x2, y2, lop="ONG"):
    s = d.cur["s"]; d.line(x1, y1, x2, y2, lop); a = math.atan2(y2 - y1, x2 - x1)
    d.pl([(x2 - 2.5 * s * math.cos(a - 0.35), y2 - 2.5 * s * math.sin(a - 0.35)), (x2, y2), (x2 - 2.5 * s * math.cos(a + 0.35), y2 - 2.5 * s * math.sin(a + 0.35))], lop=lop)

def trac_doc(d, coc, ztn, ztk, kc, fx, fz, z0, ten_hang=("TÊN CỌC", "KHOẢNG CÁCH (m)", "CAO ĐỘ TỰ NHIÊN", "CAO ĐỘ THIẾT KẾ")):
    """Trac doc: coc ten; ztn/ztk cao do (m); kc khoang cach (m); fx/fz mm ban ve tren 1 m (ngang/dung) o ty le hinh."""
    s = d.cur["s"]; X = [0]
    for k in kc: X.append(X[-1] + k)
    px = lambda m: m * fx; pz = lambda z: (z - z0) * fz
    d.pl([(px(X[i]), pz(ztn[i])) for i in range(len(X))], lop="THAY")
    d.pl([(px(X[i]), pz(ztk[i])) for i in range(len(X))], lop="CAT")
    hh = 7 * s; yb = -6 * s
    for r in range(len(ten_hang) + 1): d.line(-40 * s, yb - r * hh, px(X[-1]), yb - r * hh, "KHUNG")
    d.line(-40 * s, yb, -40 * s, yb - len(ten_hang) * hh, "KHUNG")
    for r, t in enumerate(ten_hang): d.txt(-39 * s, yb - (r + 1) * hh + 2 * s, t, 2.0)
    for i, xm in enumerate(X):
        x = px(xm); d.line(x, pz(min(ztn[i], ztk[i])), x, yb, "THAY")
        d.txt(x + 0.8 * s, yb - hh + 2 * s, coc[i], 2.0)
        d.txt(x + 0.8 * s, yb - 3 * hh + 2 * s, "%.2f" % ztn[i], 2.0); d.txt(x + 0.8 * s, yb - 4 * hh + 2 * s, "%.2f" % ztk[i], 2.0)
        if i: d.txt((px(X[i - 1]) + x) / 2 - 2 * s, yb - 2 * hh + 2 * s, "%g" % kc[i - 1], 2.0)
    d.dim((0, pz(ztk[0])), (0, pz(z0 + 0.0)), (-10 * s, pz(ztk[0]) / 2), "MSS %.2f" % z0) if False else None
    return yb - len(ten_hang) * hh
