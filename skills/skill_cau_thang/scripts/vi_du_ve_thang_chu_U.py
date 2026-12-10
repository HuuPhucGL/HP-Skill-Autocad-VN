# -*- coding: utf-8 -*-
# Sinh script accoreconsole ve cau thang chu U theo skill_cau_thang (so lieu GIA DINH)
import os
H, NB, B, W, GIENG, CN, LC, SAN = 3600, 24, 260, 1000, 100, 1000, 900, 120  # GIA DINH
h = H / NB; n1 = NB // 2           # 12 bac moi ve
L = (n1 - 1) * B                   # 11 mat bac = 2860
D = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
def u(s):  # ma hoa Unicode cho TEXT AutoCAD
    return "".join(c if ord(c) < 128 else "\\U+%04X" % ord(c) for c in s).replace('"', '\\"')
out = []
def cmd(*a): out.append("(command " + " ".join(a) + ")")
def P(x, y): return '"%s,%s"' % (round(x, 2), round(y, 2))
def lay(n, c): out.append('(if (not (tblsearch "LAYER" "%s")) (command "_.-LAYER" "_N" "%s" "_C" "%d" "%s" ""))' % (n, n, c, n)); out.append('(setvar "CLAYER" "%s")' % n)
def line(*pts): cmd('"_.PLINE"', *[P(*p) for p in pts], '""')
def text(x, y, s, ht): out.append('(entmake (list (cons 0 "TEXT") (cons 7 "HP-ARIAL") (cons 10 (list %s %s 0)) (cons 40 %s) (cons 1 "%s")))' % (x, y, ht, u(s)))
def dim(p1, p2, loc, vert=False, ovr=None):
    cmd('"_.DIMLINEAR"', P(*p1), P(*p2), ('"_T" "%s" ' % u(ovr) if ovr else "") + P(*loc))
out.append('(setvar "CMDECHO" 0)(setvar "OSMODE" 0)(setvar "FILEDIA" 0)(setvar "EXPERT" 5)')
out.append('(entmake (list (cons 0 "STYLE") (cons 100 "AcDbSymbolTableRecord") (cons 100 "AcDbTextStyleTableRecord") (cons 2 "HP-ARIAL") (cons 70 0) (cons 40 0.0) (cons 41 1.0) (cons 3 "arial.ttf")))')
# ===== 1. MAT BANG (goc 0,0) 1/25 =====
lay("KT-THANG", 7)
X2 = W + GIENG; WT = 2 * W + GIENG
line((0, 0), (WT, 0), (WT, L + CN), (0, L + CN), (0, 0))          # ranh lo thang
for i in range(n1):                                              # mui bac ve 1, ve 2
    line((0, i * B), (W, i * B)); line((X2, i * B), (WT, i * B))
line((W, 0), (W, L)); line((X2, 0), (X2, L))                    # gieng thang
line((W / 2, 0), (W / 2, L + CN / 2), (X2 + W / 2, L + CN / 2), (X2 + W / 2, 200))  # duong di
line((X2 + W / 2 - 60, 320), (X2 + W / 2, 200), (X2 + W / 2 + 60, 320))           # mui ten
lay("KT-TEXT", 2)
text(W / 2 - 90, -180, "LÊN", 62.5)
text(0, -420, "MẶT BẰNG CẦU THANG - TL 1/25", 100)
lay("KT-DIM", 3)
dim((0, L + CN), (W, L + CN), (W / 2, L + CN + 120)); dim((W, L + CN), (X2, L + CN), (W + 50, L + CN + 120)); dim((X2, L + CN), (WT, L + CN), (X2 + W / 2, L + CN + 120))
dim((WT, 0), (WT, L), (WT + 200, L / 2), ovr="11x260=2860"); dim((WT, L), (WT, L + CN), (WT + 200, L + CN / 2))
# ===== 2. MAT CAT DOC qua ve 1 (goc X0=5000) 1/25 =====
X0 = 5000
lay("KT-MATCAT", 1)
pts = [(X0, 0)]
for i in range(1, n1 + 1):
    x = X0 + (i - 1) * B; pts += [(x, i * h)]
    pts += [(x + B, i * h)] if i < n1 else [(X0 + L + CN, n1 * h)]
line(*pts)
line((X0 - 600, 0), (X0 + L + CN + 400, 0))                      # san tang duoi
line((X0 - 600, H), (X0, H), (X0, H - SAN), (X0 - 600, H - SAN))  # san tang tren (mep lo thang)
line((X0 + L + CN, n1 * h), (X0 + L + CN, n1 * h - SAN), (X0 + L, n1 * h - SAN), (X0 + B, 0))  # ban thang + chieu nghi (so do)
lay("KT-THAY", 8)                                                 # ve 2 nhin thay phia sau
pts = [(X0 + L + CN, n1 * h)]
for i in range(1, n1 + 1):
    x = X0 + L - (i - 1) * B; pts += [(x, n1 * h + i * h)]
    if i < n1: pts += [(x - B, n1 * h + i * h)]
line(*pts)
lay("KT-LANCAN", 5)
line((X0 + B / 2, LC + h), (X0 + L - B / 2, LC + n1 * h), (X0 + L + CN, LC + n1 * h))   # tay vin (cao GIA DINH)
lay("KT-DIM", 3)
dim((X0 + L + CN + 400, 0), (X0 + L + CN + 400, H), (X0 + L + CN + 900, H / 2), ovr="24x150=3600")
dim((X0 + L + CN + 400, 0), (X0 + L + CN + 400, n1 * h), (X0 + L + CN + 650, n1 * h / 2), ovr="12x150=1800")
dim((X0 + 4 * B, 5 * h), (X0 + 4 * B, 5 * h + LC), (X0 + 4 * B - 250, 5 * h + LC / 2), ovr="900 (GIẢ ĐỊNH)")
dim((X0 + 200, h), (X0 + 200, H - SAN), (X0 - 300, H / 2))       # thong thuy dau tai bac 1
lay("KT-TEXT", 2)
text(X0 - 600, H + 100, "+3.600", 62.5); text(X0 - 600, 60, "±0.000", 62.5); text(X0 + L + 50, n1 * h + 80, "+1.800", 62.5)
text(X0, -450, "MẶT CẮT 1-1 CẦU THANG - TL 1/25", 100)
# ===== 3. CHI TIET MUI BAC 1/5 (goc X0=12000) =====
X3 = 12000
lay("KT-CHITIET", 6)
line((X3, 0), (X3, h), (X3 + B, h), (X3 + B, 2 * h), (X3 + 2 * B, 2 * h))
lay("KT-DIM", 3)
text(X3 + B / 2 - 20, h + 20, "260", 12.5); text(X3 + B + 20, 1.5 * h, "150", 12.5)
lay("KT-TEXT", 2)
text(X3, -120, "CHI TIẾT BẬC - TL 1/5", 20); text(X3, -160, "VẬT LIỆU BẬC, MŨI BẬC: CHỜ ANH CHỐT", 12.5)
# ===== GHI CHU =====
text(X0, -650, "GHI CHÚ: SỐ LIỆU GIẢ ĐỊNH ĐỂ CHẠY THỬ SKILL - CAO TẦNG 3600, 24 BẬC x 150, RỘNG BẬC 260, VẾ 1000, SÀN 120, LAN CAN 900.", 62.5)
text(X0, -760, "CHƯA CÓ MẪU DUYỆT - KHUNG TÊN GH.A3 CHƯA CHÈN.", 62.5)
# ===== 4. LAYOUT A3 =====
out.append('(command "_.LAYOUT" "_N" "KT-THANG")(setvar "CTAB" "KT-THANG")(command "_.PSPACE")')
out.append('(command "_.ERASE" (ssget "_X" (list (cons 410 "KT-THANG") (cons 0 "VIEWPORT"))) "")')
out.append('(command "_.RECTANG" "10,10" "410,287")')
for (x1, y1, x2, y2, cx, cy, sc) in [(15, 40, 125, 280, WT / 2 + 300, (L + CN) / 2 + 200, "1/25xp"),
                                     (130, 40, 330, 280, X0 + 1900, 1450, "1/25xp"),
                                     (335, 150, 405, 280, X3 + 300, 150, "1/5xp")]:
    out.append('(command "_.MVIEW" "%s,%s" "%s,%s")' % (x1, y1, x2, y2))
    out.append('(command "_.MSPACE")(setvar "CVPORT" (cdr (assoc 69 (entget (entlast)))))(command "_.ZOOM" "_C" "%s,%s" "%s")(command "_.PSPACE")' % (cx, cy, sc))
out.append('(entmake (list (cons 0 "TEXT") (cons 7 "HP-ARIAL") (cons 10 (list 20 20 0)) (cons 40 4.0) (cons 1 "%s")))' % u("CHI TIẾT CẦU THANG - CHẠY THỬ SKILL"))
# ===== 5. IN THU + LUU =====
pdf = D + "/thu_cau_thang.pdf"
out.append('(command "_.SAVEAS" "2018" "%s/261210 - Thu skill cau thang.dwg")' % D)
out.append('(setvar "CMDECHO" 1)(setvar "BACKGROUNDPLOT" 0)')
out += ["-PLOT","Y","KT-THANG","DWG To PDF.pc3","ISO_full_bleed_A3_(420.00_x_297.00_MM)","M","L","N","L","1:1","0,0","Y","monochrome.ctb","Y","N","N","N",pdf,"Y","Y"]
out.append('(command "_.QSAVE")')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ve_thang.scr"), "w", encoding="ascii").write("\n".join(out) + "\n")
print("ok", len(out), "dong; h =", h, "; thong thuy dau tai bac 1 =", H - SAN - h)
