# -*- coding: utf-8 -*-
"""Xuat DXF duong cat khai trien ton va kiem tra bang ezdxf (chu vi cung = chu vi mieng phieu). Ngay viet: 10/12/2026"""
import os, subprocess, shutil, math, ezdxf
G = os.path.dirname(os.path.abspath(__file__)); d = os.path.join(G, "ban_ve_thu", "skill_trien_khai_ton"); sk = "skill_trien_khai_ton"
L = " ".join(l for l in open(os.path.join(G, "xuat_dxf.lsp"), encoding="utf-8").read().split("\n") if not l.strip().startswith(";"))
out = os.path.join(d, "duong_cat_phieu.dxf").replace("\\", "/")
if os.path.exists(out): os.remove(out)
shutil.copy(os.path.join(d, sk + ".dwg"), os.path.join(d, "ban_sao_dxf.dwg"))
open(os.path.join(d, "dxf.scr"), "w", encoding="ascii").write(L + '\n(hp-xuat-dxf "%s" "CAT" 40)\n' % out)
subprocess.run([r"C:\Program Files\Autodesk\AutoCAD 2023\accoreconsole.exe", "/i", os.path.join(d, "ban_sao_dxf.dwg"), "/s", os.path.join(d, "dxf.scr"), "/l", "en-US"], stdout=subprocess.DEVNULL, timeout=120)
doc = ezdxf.readfile(out); pls = [e for e in doc.modelspace() if e.dxftype() == "LWPOLYLINE"]
print("So polyline trong DXF:", len(pls), "| kin:", [p.closed for p in pls], "| so dinh:", [len(p) for p in pls])
p = pls[0]; pts = [(x, y) for x, y, *_ in p.get_points()]; n = len(pts) // 2
L1 = sum(math.dist(pts[i], pts[i + 1]) for i in range(n - 1)); L2 = sum(math.dist(pts[n + i], pts[n + i + 1]) for i in range(n - 1))
for t, v, e in (("Cung lon = chu vi Ø600", L1, math.pi * 600), ("Cung nho = chu vi Ø200", L2, math.pi * 200)):
    print(("ĐẠT " if abs(v - e) / e < 0.003 else "LỖI ") + t, round(v, 1), "/", round(e, 1), "(24 doan thang, sai so day cung)")
