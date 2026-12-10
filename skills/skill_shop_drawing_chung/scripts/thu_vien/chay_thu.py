# -*- coding: utf-8 -*-
"""Chay thu ve + in cac skill: python chay_thu.py [ten_skill ...] (khong tham so = tat ca).
Ket qua: ban_ve_thu/<skill>/<skill>.pdf (gop cac to), xem_<skill>.png, bao_cao.txt. Ngay viet: 10/12/2026"""
import sys, os, glob, subprocess, importlib, shutil, io, contextlib
import fitz
GOC = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, GOC)
from thuvien_ban_ve import Doc
ACC = r"C:\Program Files\Autodesk\AutoCAD 2023\accoreconsole.exe"
TO = 240
NEN = os.path.join(GOC, "nen_trang.dwg")
if not os.path.exists(NEN):
    shutil.copy(os.path.expandvars(r"%LOCALAPPDATA%\Autodesk\AutoCAD 2023\R24.2\enu\Template\acadiso.dwt"), NEN)
SPECS = {}
for f in sorted(glob.glob(os.path.join(GOC, "mau_*.py"))):
    m = importlib.import_module(os.path.basename(f)[:-3]); SPECS.update(m.SPECS)

def chay(ten):
    tieu_de, ham = SPECS[ten]; d = os.path.join(GOC, "ban_ve_thu", ten).replace("\\", "/")
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    doc = Doc(tieu_de); ham(doc); scr, pdfs, loi = doc.ket_thuc(d, ten, os.environ.get("HP_CHE_DO", "layout"))
    p = os.path.join(d, "ve.scr"); open(p, "w", encoding="ascii").write(scr)
    try:
        with open(os.path.join(d, "ve.raw"), "wb") as fo:
            subprocess.run([ACC, "/i", NEN, "/s", p, "/l", "en-US"], stdout=fo, stderr=subprocess.STDOUT, timeout=TO)
    except subprocess.TimeoutExpired:
        loi.append("TREO accoreconsole (quÃ¡ %ds)" % TO)
        subprocess.run(["taskkill", "/F", "/IM", "accoreconsole.exe"], capture_output=True)
    log = open(os.path.join(d, "ve.raw"), "rb").read().decode("utf-16-le", "ignore")
    open(os.path.join(d, "ve.log"), "w", encoding="utf-8").write(log)
    for k in ("Unknown command", "Invalid", "Point or option keyword required", "Requires", "error:"):
        if k in log: loi.append("Log AutoCAD cÃ³ '%s' (%d láº§n)" % (k, log.count(k)))
    thieu = [x for x in pdfs if not os.path.exists(x)]
    if thieu: loi.append("Thiáº¿u PDF: " + ", ".join(os.path.basename(x) for x in thieu))
    ok = [x for x in pdfs if os.path.exists(x)]
    if ok:
        g = fitz.open()
        for x in ok: g.insert_pdf(fitz.open(x))
        g.save(os.path.join(d, ten + ".pdf"))
        ims = [fitz.open(x)[0].get_pixmap(dpi=55) for x in ok]
        W = sum(i.width for i in ims); H = max(i.height for i in ims)
        out = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, W, H), False); out.clear_with(255); x = 0
        for i in ims:
            i2 = fitz.Pixmap(fitz.csRGB, i) if i.n != 3 else i; i2.set_origin(x, 0); out.copy(i2, i2.irect); x += i.width
        out.save(os.path.join(d, "xem_%s.png" % ten))
    return loi, len(ok)

if __name__ == "__main__":
    ds = sys.argv[1:] or list(SPECS)
    bc = []
    for t in ds:
        loi, n = chay(t); bc.append((t, n, loi))
        print(("Äáº T  " if not loi else "Lá»–I  ") + t + " (%d tá»)" % n + ("" if not loi else ": " + " | ".join(loi[:6])), flush=True)
    open(os.path.join(GOC, "ban_ve_thu", "bao_cao.txt"), "a", encoding="utf-8").write("\n".join("%s\t%d\t%s" % (t, n, " | ".join(l)) for t, n, l in bc) + "\n")
