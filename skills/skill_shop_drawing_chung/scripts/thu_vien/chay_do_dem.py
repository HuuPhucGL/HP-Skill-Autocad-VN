# -*- coding: utf-8 -*-
"""Do/dem tren ban sao file .dwg mau bang do_dem.lsp (accoreconsole), so voi so lieu trong bang. Ngay viet: 10/12/2026"""
import os, sys, subprocess, shutil, collections
from decimal import Decimal, ROUND_HALF_UP
G = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(G, "ban_ve_thu")
ACC = r"C:\Program Files\Autodesk\AutoCAD 2023\accoreconsole.exe"
L = " ".join(l for l in open(os.path.join(G, "do_dem.lsp"), encoding="utf-8").read().split("\n") if not l.strip().startswith(";"))
def do(sk):
    d = os.path.join(B, sk); out = os.path.join(d, "do_dem.txt").replace("\\", "/")
    if os.path.exists(out): os.remove(out)
    shutil.copy(os.path.join(d, sk + ".dwg"), os.path.join(d, "ban_sao_do.dwg"))
    open(os.path.join(d, "do.scr"), "w", encoding="ascii").write(L + '\n(hp-do-dem "%s")\n' % out)
    try: subprocess.run([ACC, "/i", os.path.join(d, "ban_sao_do.dwg"), "/s", os.path.join(d, "do.scr"), "/l", "en-US"], stdout=subprocess.DEVNULL, timeout=120)
    except subprocess.TimeoutExpired: subprocess.run(["taskkill", "/F", "/IM", "accoreconsole.exe"], capture_output=True); return []
    return [l.strip().split("|") for l in open(out, encoding="latin-1") if l.strip()] if os.path.exists(out) else []
r2 = lambda v: float(Decimal(str(v)).quantize(Decimal("0.01"), ROUND_HALF_UP))
kq = []
r = do("skill_quy_hoach_phan_lo"); lo = [x for x in r if x[0] == "PL" and x[1] == "CAT" and abs(float(x[2]) - 1e8) < 1]
kq += [("Phân lô: số lô 5x20m", len(lo), 40), ("Phân lô: tổng diện tích lô (m²)", r2(sum(float(x[2]) for x in lo) / 1e6), 4000.0),
       ("Phân lô: diện tích ranh (m²)", r2(max([float(x[2]) for x in r if x[0] == "PL" and x[1] == "RANH"] or [0]) / 1e6), 6000.0)]
r = do("skill_trich_do_thua_dat"); kq.append(("Trích đo: diện tích thửa (m²) = Excel Gauss", r2(max([float(x[2]) for x in r if x[0] == "PL" and x[1] == "RANH"] or [0]) / 1e6), 252.33))
r = do("skill_ban_do_dia_chinh"); kq.append(("Địa chính: diện tích thửa (m²)", r2(max([float(x[2]) for x in r if x[0] == "PL" and x[1] == "RANH"] or [0]) / 1e6), 466.10))
r = do("skill_trong_cay"); ci = collections.Counter(round(float(x[2])) for x in r if x[0] == "CI" and x[1] == "THAY")
kq += [("Trồng cây: số cây C1", ci.get(900, 0), 3), ("Trồng cây: số cây C2", ci.get(300, 0), 6),
       ("Trồng cây: diện tích thảm cỏ từ hatch (m²)", r2(sum(float(x[2]) for x in r if x[0] == "HA" and x[1] == "GRASS") / 1e6), 9.8)]
loi = 0
for t, v, e in kq:
    ok = abs(v - e) < 0.001; loi += not ok; print(("ĐẠT " if ok else "LỖI ") + t, v, "/", e)
print("TỔNG LỖI:", loi)
