# -*- coding: utf-8 -*-
# Sinh script accoreconsole: chi tiet cau thang chu U day du cau tao, hatch, chu thich (so lieu GIA DINH)
# Ngay viet: 10/12/2026 - skill_cau_thang
import os, math
H, NB, B, W, GIENG, CN = 3600, 24, 260, 1000, 100, 1000        # GIA DINH
LC, TB, DA, VUA, TRAT, TU = 900, 120, 20, 20, 15, 220             # lan can, ban BTCT, da, vua, trat, tuong
DCT, DCN, DB = (200, 300), (200, 350), (200, 400)                 # dam chan thang, chieu nghi, bien lo (b x h)
h = H / NB; n1 = NB // 2; L = (n1 - 1) * B; HT = DA + VUA        # 40 = lop hoan thien
cosa = B / math.hypot(B, h); TV = TB / cosa                       # chieu day ban theo phuong dung
D = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
out = []
def u(s): return "".join(c if ord(c) < 128 else "\\U+%04X" % ord(c) for c in s).replace('"', '\\"')
def cmd(*a): out.append("(command " + " ".join(str(x) for x in a) + ")")
def P(x, y): return '"%s,%s"' % (round(x, 2), round(y, 2))
def lay(n, c, lt="CONTINUOUS"):
    out.append('(if (not (tblsearch "LAYER" "%s")) (command "_.-LAYER" "_N" "%s" "_C" "%d" "%s" ""))(setvar "CLAYER" "%s")' % (n, n, c, n, n))
def pl(pts, close=False): cmd('"_.PLINE"', *[P(*p) for p in pts], '"_C"' if close else '""')
def hatch(pts, pat, sc, ang=0):
    pl(pts, True); out.append('(setq e (entlast))')
    cmd('"_.-HATCH" "_P"', '"%s"' % pat, sc, ang, '"_S" e "" ""')
def T(x, y, s, ht=62.5): out.append('(entmake (list (cons 0 "TEXT") (cons 8 (getvar "CLAYER")) (cons 7 "HP-ARIAL") (cons 10 (list %s %s 0)) (cons 40 %s) (cons 1 "%s")))' % (x, y, ht, u(s)))
def dim(p1, p2, loc, ovr=None): cmd('"_.DIMLINEAR"', P(*p1), P(*p2), ('"_T" "%s" ' % u(ovr) if ovr else "") + P(*loc))
def cao_do(x, y, s, sc=1):
    lay("KT-KYHIEU", 4); pl([(x, y), (x - 60 * sc, y + 100 * sc), (x + 60 * sc, y + 100 * sc)], True); pl([(x, y + 100 * sc), (x + 700 * sc, y + 100 * sc)]); T(x + 80 * sc, y + 130 * sc, s, 62.5 * sc)
def chu_thich(pt, txy, lines, ht=55):   # duong dan kieu gach chan chu
    lay("KT-TEXT", 2); w = max(len(z) for z in lines) * ht * 0.62
    n = len(lines); x1, x2 = txy[0] - 30, txy[0] + w
    for k, s_ in enumerate(lines): T(txy[0], txy[1] - k * ht * 1.6, s_, ht)
    yb = txy[1] - (n - 1) * ht * 1.6 - ht * 0.35                         # gach chan duoi dong cuoi
    pl([(x1, yb), (x2, yb)]); pl([pt, (x2 if pt[0] > x2 else x1, yb)])
out.append('(setvar "CMDECHO" 0)(setvar "OSMODE" 0)(setvar "FILEDIA" 0)(setvar "EXPERT" 5)(setvar "HPASSOC" 0)')
out.append('(entmake (list (cons 0 "STYLE") (cons 100 "AcDbSymbolTableRecord") (cons 100 "AcDbTextStyleTableRecord") (cons 2 "HP-ARIAL") (cons 70 0) (cons 40 0.0) (cons 41 1.0) (cons 3 "arial.ttf")))')
GACH, BT1, BT2, CAT = ("ANSI31", 15), ("ANSI31", 8), ("AR-CONC", 0.6), ("AR-SAND", 0.6)

# =============== MAT CAT 1-1 (X0) ===============
X0 = 12000
yt = lambda x: (x - X0 - DA) * h / B - HT                        # mat tren ban BTCT (qua goc trong bac ket cau)
# 1. Hoan thien (net cat dam): bac 1..12 + chieu nghi
lay("KT-NETCAT", 1)
fin = [(X0 - 600, 0), (X0, 0)]
for i in range(1, n1 + 1):
    x = X0 + (i - 1) * B; fin += [(x, i * h)]
    fin += [(x + B, i * h)] if i < n1 else [(X0 + L + CN, n1 * h)]
pl(fin)
for i in range(1, n1):                                            # vach phan da / vua tren mat bac
    x = X0 + (i - 1) * B; pl([(x + DA, i * h - DA), (x + B, i * h - DA)])
# 2. Bac xay gach (tam giac) - hatch gach
for i in range(1, n1):
    xa = X0 + (i - 1) * B + DA; xb = X0 + i * B + DA
    hatch([(xa, yt(xa)), (xa, i * h - HT), (xb, i * h - HT)], *GACH)
# 3. Dam chan thang, ban thang, dam chieu nghi, ban chieu nghi - hatch BTCT 2 lop
xD1 = X0 + DA; xD2 = X0 + L + DA; xD3 = xD2 + DCN[0]
dct = [(X0 - DCT[0] + DA, -HT - DCT[1]), (X0 + DA, -HT - DCT[1]), (X0 + DA, -HT), (X0 - DCT[0] + DA, -HT)]
ban = [(xD1, yt(xD1)), (xD2, yt(xD2)), (xD2, yt(xD2) - TV), (xD1, yt(xD1) - TV)]
dcn = [(xD2, n1 * h - HT - DCN[1]), (xD3, n1 * h - HT - DCN[1]), (xD3, n1 * h - HT), (xD2, n1 * h - HT)]
bcn = [(xD3, n1 * h - HT - TB), (X0 + L + CN, n1 * h - HT - TB), (X0 + L + CN, n1 * h - HT), (xD3, n1 * h - HT)]
# o bac 12 tren dam chieu nghi (gach) + hoan thien
for poly in (dct, ban, dcn, bcn):
    hatch(poly, *BT1); out.append('(command "_.-HATCH" "_P" "%s" %s 0 "_S" e "" "")' % BT2)
# 4. Nen tang 1: BTCT nen 100 + cat dam
for xa, xb in ((X0 - 600, X0 - DCT[0] + DA), (X0 + DA, X0 + L + CN)):
    hatch([(xa, -HT - 100), (xb, -HT - 100), (xb, -HT), (xa, -HT)], *BT1)
    hatch([(xa, -HT - 300), (xb, -HT - 300), (xb, -HT - 100), (xa, -HT - 100)], *CAT)
# 5. San tang 2 + dam bien lo thang
db = [(X0 - DB[0], H - HT - DB[1]), (X0, H - HT - DB[1]), (X0, H - HT), (X0 - DB[0], H - HT)]
s2 = [(X0 - 600, H - HT - TB), (X0 - DB[0], H - HT - TB), (X0 - DB[0], H - HT), (X0 - 600, H - HT)]
for poly in (db, s2):
    hatch(poly, *BT1); out.append('(command "_.-HATCH" "_P" "%s" %s 0 "_S" e "" "")' % BT2)
lay("KT-NETCAT", 1); pl([(X0 - 600, H), (X0, H), (X0, H - HT)])
# 6. Tuong cuoi chieu nghi (cat)
hatch([(X0 + L + CN, -HT), (X0 + L + CN + TU, -HT), (X0 + L + CN + TU, H), (X0 + L + CN, H)], *GACH)
# 7. Lop trat day ban + net ngat
lay("KT-NETMANH", 8)
pl([(xD1, yt(xD1) - TV - TRAT / cosa), (xD2, yt(xD2) - TV - TRAT / cosa)])
pl([(xD3, n1 * h - HT - TB - TRAT), (X0 + L + CN, n1 * h - HT - TB - TRAT)])
for xx in (X0 - 600,):
    pl([(xx, -HT - 350), (xx, H + 100)])
# 8. Ve 2 nhin thay (net thay)
lay("KT-THAY", 8)
v2 = [(X0 + L + CN, n1 * h)]
for i in range(1, n1 + 1):
    x = X0 + L - (i - 1) * B; v2 += [(x, n1 * h + i * h)]
    if i < n1: v2 += [(x - B, n1 * h + i * h)]
pl(v2); pl([(X0 + L, n1 * h - HT - TB - TRAT), (X0, H - HT - TB - TRAT)])
# 9. Lan can: thanh dung + tay vin
lay("KT-LANCAN", 5)
ry = lambda x: (x - X0) * h / B + h + LC
for i in range(1, n1):
    xc = X0 + (i - 1) * B + B / 2; pl([(xc, i * h), (xc, ry(xc) - 25)])
pl([(X0 + B / 2, ry(X0 + B / 2)), (X0 + L, ry(X0 + L)), (X0 + L + CN - 50, ry(X0 + L))])
pl([(X0 + B / 2, ry(X0 + B / 2) - 50), (X0 + L, ry(X0 + L) - 50), (X0 + L + CN - 50, ry(X0 + L) - 50)])
xc = X0 + L + CN - 60; pl([(xc, n1 * h), (xc, ry(X0 + L) - 50)])
# 10. Cao do
cao_do(X0 - 450, 0, "±0.000"); cao_do(X0 + L + 150, n1 * h, "+1.800"); cao_do(X0 - 450, H, "+3.600")
# 11. Kich thuoc
lay("KT-DIM", 3)
XR = X0 + L + CN + TU
dim((XR, 0), (XR, n1 * h), (XR + 300, n1 * h / 2), "12x150=1800"); dim((XR, n1 * h), (XR, H), (XR + 300, 2700), "12x150=1800")
dim((XR, 0), (XR, H), (XR + 600, H / 2))
dim((X0, -HT - 350), (X0 + L, -HT - 350), (X0 + L / 2, -HT - 550), "11x260=2860"); dim((X0 + L, -HT - 350), (X0 + L + CN, -HT - 350), (X0 + L + CN / 2, -HT - 550))
dim((X0 + L + CN, -HT - 350), (XR, -HT - 350), (XR - 50, -HT - 550))
dim((X0 + 4 * B + B / 2, 5 * h), (X0 + 4 * B + B / 2, 5 * h + LC), (X0 + 4 * B - 150, 5 * h + 450), "900")
dim((X0 + 60, h), (X0 + 60, H - HT - DB[1]), (X0 + 350, 1900))      # thong thuy dau
# 12. Chu thich cau tao
chu_thich((X0 + B + 150, 2 * h - 90), (X0 - 2450, 1100), ["CẤU TẠO BẬC THANG (GIẢ ĐỊNH - CHỜ DUYỆT):", "- ĐÁ GRANITE MẶT BẬC, CỔ BẬC DÀY 20", "- VỮA XI MĂNG LÓT DÀY 20", "- BẬC XÂY GẠCH ĐẶC", "- BẢN THANG BTCT DÀY 120", "- TRÁT TRẦN VỮA XI MĂNG DÀY 15"])
chu_thich((X0 + 4 * B + 130, ry(X0 + 4 * B + 130) - 25), (X0 + 150, 2550), ["TAY VỊN + THANH ĐỨNG LAN CAN", "(VẬT LIỆU, TIẾT DIỆN CHỜ ANH CHỐT)"])
chu_thich((xD2 + 150, n1 * h - HT - 250), (X0 + 3250, 1250), ["DCN 200x350"])
chu_thich((X0 - 100, -HT - 200), (X0 - 2450, -150), ["DẦM CHÂN THANG DCT 200x300"])
chu_thich((X0 - 120, H - HT - 250), (X0 - 2450, 3300), ["DẦM BIÊN LỖ THANG DB 200x400"])
chu_thich((X0 - 400, -HT - 60), (X0 - 2450, -800), ["NỀN BTCT DÀY 100 / CÁT ĐẦM CHẶT"])
chu_thich((X0 + L + CN + 110, 700), (X0 + 3000, 500), ["TƯỜNG GẠCH 220"])
chu_thich((X0 + 1950, 2480), (X0 + 2000, 3000), ["VẾ 2 (NÉT THẤY)"])
lay("KT-TEXT", 2)
T(X0 - 600, -1500, "MẶT CẮT 1-1 - TL 1/25", 100)
T(X0 - 600, -1650, "THÔNG THỦY ĐẦU TẠI BẬC 1 = 3600 - 40 - 400 - 150 = 3010 (THEO SỐ LIỆU GIẢ ĐỊNH)", 50)

# =============== MAT BANG (goc 0,0) ===============
WT = 2 * W + GIENG; X2 = W + GIENG
lay("KT-THANG", 7)
pl([(0, 0), (WT, 0), (WT, L + CN), (0, L + CN)], True)
for i in range(n1):
    pl([(0, i * B), (W, i * B)]); pl([(X2, i * B), (WT, i * B)])
pl([(W, 0), (W, L)]); pl([(X2, 0), (X2, L)])
for xa, xb, ya, yb in ((-TU, 0, -300, L + CN + TU), (WT, WT + TU, -300, L + CN + TU), (0, WT, L + CN, L + CN + TU)):
    hatch([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], *GACH)
lay("KT-LANCAN", 5); pl([(W - 30, 0), (W - 30, L + 30), (X2 + 30, L + 30), (X2 + 30, 0)]); pl([(W - 80, 0), (W - 80, L + 80), (X2 + 80, L + 80), (X2 + 80, 0)])
lay("KT-THAY", 8); pl([(-TU, -20), (WT + TU, -20)])
lay("KT-KYHIEU", 4)
pl([(W / 2, 0), (W / 2, L + CN / 2), (X2 + W / 2, L + CN / 2), (X2 + W / 2, 200)])
pl([(X2 + W / 2 - 60, 320), (X2 + W / 2, 200), (X2 + W / 2 + 60, 320)])
for k in range(n1):
    lay("KT-TEXT", 2); T(80, k * B + 90, str(k + 1), 50); T(X2 + 80, L - k * B - 170 + B, str(n1 + k + 1), 50)
T(W / 2 - 90, -200, "LÊN", 62.5); T(W / 2 + 200, L + CN / 2 + 120, "CHIẾU NGHỈ +1.800", 62.5)
lay("KT-KYHIEU", 4)                                               # ky hieu mat cat 1-1
for y0, d in ((-650, 1), (L + CN + TU + 750, -1)):
    pl([(W / 2, y0), (W / 2, y0 + d * 250)]); pl([(W / 2, y0), (W / 2 + 300, y0)]); pl([(W / 2 + 220, y0 + 50), (W / 2 + 300, y0), (W / 2 + 220, y0 - 50)])
    T(W / 2 + 330, y0 - 30, "1", 80)
lay("KT-DIM", 3)
dim((0, L + CN + TU), (W, L + CN + TU), (W / 2, L + CN + 450)); dim((W, L + CN + TU), (X2, L + CN + TU), (W + 50, L + CN + 450)); dim((X2, L + CN + TU), (WT, L + CN + TU), (X2 + W / 2, L + CN + 450))
dim((WT + TU, 0), (WT + TU, L), (WT + 550, L / 2), "11x260=2860"); dim((WT + TU, L), (WT + TU, L + CN), (WT + 550, L + CN / 2))
lay("KT-TEXT", 2); T(-200, -1050, "MẶT BẰNG CẦU THANG - TL 1/25", 100)

# =============== CHI TIET BAC 1/5 (ve phong 5 lan, DIMLFAC 0.2) ===============
X3, K = 24000, 5
def Q(x, y): return (X3 + x * K, y * K)
lay("KT-NETCAT", 1)
pl([Q(-B, 0), Q(0, 0), Q(0, h), Q(B, h)])                                   # mat hoan thien
for r in [((-B, -DA), (0, 0)), ((0, -HT), (DA, h - DA)), ((0, h - DA), (B, h))]:            # da granite
    (xa, ya), (xb, yb) = r; hatch([Q(xa, ya), Q(xb, ya), Q(xb, yb), Q(xa, yb)], "ANSI37", 4)
for r in [((-B, -HT), (0, -DA)), ((DA, -HT), (HT, h - HT)), ((DA, h - HT), (B, h - DA))]:   # vua lot
    (xa, ya), (xb, yb) = r; hatch([Q(xa, ya), Q(xb, ya), Q(xb, yb), Q(xa, yb)], *CAT)
for r in [((-B, -200), (HT, -HT)), ((HT, -200), (B, h - HT))]:                            # gach
    (xa, ya), (xb, yb) = r; hatch([Q(xa, ya), Q(xb, ya), Q(xb, yb), Q(xa, yb)], *GACH)
lay("KT-NETMANH", 8)                                                         # net ngat
for (xa, ya, xb, yb) in [(-B - 30, -200, B + 30, -200)]:
    pl([Q(xa, ya), Q((xa + xb) / 2 - 15, ya), Q((xa + xb) / 2 - 5, ya + 25), Q((xa + xb) / 2 + 5, ya - 25), Q((xa + xb) / 2 + 15, ya), Q(xb, yb)])
lay("KT-DIM", 3); out.append('(setvar "DIMLFAC" 0.2)')
dim(Q(0, h), Q(B, h), (X3 + B / 2 * K, (h + 60) * K))
dim(Q(B, h), Q(B, 0), (X3 + (B + 70) * K, h / 2 * K))
dim(Q(-B, 0), Q(-B, -DA), (X3 - (B + 70) * K, -10 * K))
dim(Q(-B, -DA), Q(-B, -HT), (X3 - (B + 130) * K, -30 * K))
out.append('(setvar "DIMLFAC" 1.0)')
chu_thich(Q(5, h - 5), (X3 - 2500, (h + 200) * K), ["ĐÁ GRANITE MẶT BẬC DÀY 20 (GIẢ ĐỊNH)", "MŨI BẬC VÁT / RÃNH CHỐNG TRƠN (CHỜ CHỐT)"], 55)
chu_thich(Q(DA / 2, h / 2), (X3 - 2500, h * K * 0.9), ["ĐÁ GRANITE CỔ BẬC DÀY 20"], 55)
chu_thich(Q(-B / 2, -30), (X3 - 2500, -60 * K), ["VỮA XI MĂNG LÓT DÀY 20"], 55)
chu_thich(Q(B * 0.6, h / 3), (X3 + 300, -120 * K), ["BẬC XÂY GẠCH ĐẶC"], 55)
lay("KT-TEXT", 2); T(X3 - 1300, -1500, "CHI TIẾT BẬC - TL 1/5", 100)

# =============== GHI CHU CHUNG ===============
T(X0 - 600, -1850, "GHI CHÚ: SỐ LIỆU CHẠY THỬ SKILL LÀ GIẢ ĐỊNH (CAO TẦNG 3600, 24 BẬC x150, RỘNG BẬC 260, VẾ 1000, BẢN 120, DẦM, LAN CAN 900).", 50)
T(X0 - 600, -1950, "CHƯA CÓ MẪU DUYỆT. KẾT CẤU (BẢN, DẦM, THÉP) THEO HỒ SƠ KẾT CẤU. VẬT LIỆU HOÀN THIỆN, LAN CAN CHỜ ANH CHỐT.", 50)

# =============== LAYOUT A3 + IN ===============
VPS = {"KT-THANG-01": [(14, 20, 406, 270, X0 + 900, 800, "1/25xp")],
       "KT-THANG-02": [(14, 20, 190, 270, 1000, 1850, "1/25xp"), (194, 20, 406, 270, X3, 0, "1/25xp")]}
for lo, vps in VPS.items():
    out.append('(command "_.LAYOUT" "_N" "%s")(setvar "CTAB" "%s")(command "_.PSPACE")' % (lo, lo))
    out.append('(command "_.RECTANG" "10,10" "410,287")')
    for (x1, y1, x2, y2, cx, cy, sc) in vps:
        out.append('(command "_.MVIEW" "%s,%s" "%s,%s")' % (x1, y1, x2, y2))
        out.append('(command "_.MSPACE")(setvar "CVPORT" (cdr (assoc 69 (entget (entlast)))))(command "_.ZOOM" "_C" "%s,%s" "%s")(command "_.PSPACE")' % (cx, cy, sc))
    out.append('(entmake (list (cons 0 "TEXT") (cons 7 "HP-ARIAL") (cons 10 (list 20 275 0)) (cons 40 4.0) (cons 1 "%s")))' % u("CHI TIẾT CẦU THANG - TỜ " + lo[-2:] + "/02 (CHẠY THỬ SKILL - KHUNG TÊN GH.A3 CHƯA CHÈN)"))
pdf = D + "/thu_cau_thang_v2.pdf"
out.append('(command "_.SAVEAS" "2018" "%s/261210 - Thu skill cau thang v2.dwg")' % D)
out.append('(setvar "CMDECHO" 1)(setvar "BACKGROUNDPLOT" 0)')
for lo in VPS:
    out += ["-PLOT", "Y", lo, "DWG To PDF.pc3", "ISO_full_bleed_A3_(420.00_x_297.00_MM)", "M", "L", "N", "L", "1:1", "0,0", "Y", "monochrome.ctb", "Y", "N", "N", "N", pdf.replace(".pdf", "_" + lo[-2:] + ".pdf"), "Y", "Y"]
out.append('(command "_.QSAVE")')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ve_thang2.scr"), "w", encoding="ascii").write("\n".join(out) + "\n")
print("ok", len(out))
