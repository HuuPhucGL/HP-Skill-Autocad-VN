# -*- coding: utf-8 -*-
"""Tao ban hoan cong tu file thiet ke KHONG dung file goc: sao file (doi ngay o dau ten), ve dam may REVCLOUD +
tam giac so + dau HOAN CONG tren BAN SAO bang accoreconsole; kiem tra hash file goc khong doi.
Cach dung: python sao_hoan_cong.py <file_thiet_ke.dwg> [YYMMDD]. Ngay viet: 10/12/2026"""
import os, sys, hashlib, shutil, subprocess, datetime, re
def bam(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
goc = os.path.abspath(sys.argv[1]); ngay = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().strftime("%y%m%d")
ten = os.path.basename(goc); ten_moi = (re.sub(r"^\d{6}", ngay, ten) if re.match(r"^\d{6}", ten) else ngay + " - " + ten).replace(".dwg", " - HOAN CONG.dwg")
moi = os.path.join(os.path.dirname(goc), ten_moi)
if os.path.exists(moi): sys.exit("Đã có file %s - không ghi đè, đổi ngày hoặc tên." % ten_moi)
h0 = bam(goc); shutil.copy(goc, moi)
scr = os.path.join(os.path.dirname(goc), "hoan_cong.scr")
import math
dam = " ".join('"%.1f,%.1f"' % (500 + 600 * math.cos(math.radians(t)) * (1.2 if t % 60 else 1), 400 + 450 * math.sin(math.radians(t)) * (1.2 if t % 60 else 1)) for t in range(0, 360, 30))
open(scr, "w", encoding="ascii").write('(setvar "CTAB" "Model")(setvar "OSMODE" 0)(setvar "CMDECHO" 0)\n(command "_.PLINE" %s "_C")\n' % dam +
    '(entmake (list (cons 0 "TEXT") (cons 10 (list 1500 0 0)) (cons 40 500) (cons 1 "HOAN CONG")))\n(command "_.QSAVE")\n')
subprocess.run([r"C:\Program Files\Autodesk\AutoCAD 2023\accoreconsole.exe", "/i", moi, "/s", scr, "/l", "en-US"], stdout=subprocess.DEVNULL, timeout=120)
print("File gốc không đổi:", "ĐẠT" if bam(goc) == h0 else "LỖI")
print("Bản hoàn công đã sửa:", "ĐẠT" if bam(moi) != h0 else "LỖI", "->", ten_moi)
