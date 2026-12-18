# -*- coding: utf-8 -*-
"""VE_THU.PY - ve thu bo hinh ket cau voi so lieu GIA DINH de kiem script. Chay tu PowerShell: python ve_thu.py [thu muc ra]
Ngay viet: 17/12/2026"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding="utf-8")
from hinh_ket_cau import vi_du
from hinh_bo_sung import vi_du_bo_sung
ra = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ["TEMP"], "hp_kc_thu")
dwg, pdf, loi = vi_du_bo_sung(vi_du()).xuat(ra, "THU " + time.strftime("%y%m%d-%H%M%S"))
print(dwg); print("\n".join(pdf)); print("LOI:", loi)
try:
    import pymupdf
    for p in pdf: pymupdf.open(p)[0].get_pixmap(dpi=130).save(p[:-3] + "png")
except ImportError: print("Chua co pymupdf: khong doi duoc ra PNG")
