# -*- coding: utf-8 -*-
"""HINH_BO_SUNG.PY - Ham ve bo sung: ho thang may, thang bo, thep gia cuong goi dam, be phot, lanh to, thep san.
Cach dung : from hinh_bo_sung import *  (dung kem khung_ve.py, hinh_ket_cau.py). Vi du so lieu: vi_du_bo_sung().
Nguon     : ho_thang_may, be_phot bam to mau tuong ung. thang_bo, lanh_to, thep_san, dam_goi: mau KHONG co chi tiet -> cach ve la DE XUAT.
Nguyen tac: khong co so lieu mac dinh, thieu thi bao ValueError; khong tu tinh thep. Ngay viet: 17/12/2026"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from khung_ve import BanVe, rong
from hinh_ket_cau import (_req, _thep_str, _fmt_cos, _cos_m, _sap_xep_y, _mo_hinh, _dedup_pts, _ve_moc_dai, _ve_coc_mb,
                          _canh_hop, _ve_mat_cat_dam, mat_cat_dam, _req_thep, _hop_trung, _chu_box, _ve_lot_vong)

_A, _S = ["phi", "a", "sh"], ["so", "phi", "sh"]


def _sa(t): return _thep_str(None, t["phi"], t["a"])
def _ss(t): return _thep_str(t["so"], t["phi"])


def _chia(x1, x2, a):
    """Toa do cac thanh tu x1 den x2, co thanh o 2 mep, buoc thuc <= buoc a."""
    n = max(1, math.ceil((x2 - x1) / float(a) - 0.02)); return [x1 + (x2 - x1) * i / n for i in range(n + 1)]


def _hang(b, x1, x2, y, t):
    """Hang so thanh thep doc bi cat, deu tu x1 den x2; tra ve danh sach diem."""
    n = int(t["so"]); p = [((x1 + x2) / 2, y)] if n == 1 else [(x1 + (x2 - x1) * i / (n - 1), y) for i in range(n)]
    for q in p: b.cham(q[0], q[1], t["phi"])
    return p


def _tiet_dien(b, x1, y1, x2, y2, bv, d, tl):
    """Cot thep 1 tiet dien dam/giang: dai co moc + thep tren, duoi, gia (neu co)."""
    _ve_moc_dai(b, x1 + bv, y1 + bv, x2 - bv, y2 - bv, tl); o = bv + max(d["dai"]["phi"] / 2 + d["tren"]["phi"] / 2, b.mm(0.5))
    r = {"tren": _hang(b, x1 + o, x2 - o, y2 - o, d["tren"]), "duoi": _hang(b, x1 + o, x2 - o, y1 + o, d["duoi"])}
    if d.get("gia"): r["gia"] = _hang(b, x1 + o, x2 - o, (y1 + y2) / 2, dict(d["gia"], so=2))
    return r


# ---------------------------------------------------------------- 1. HO THANG MAY (bam to mau "dai ho thang may")
def ho_thang_may(b, giay_mb, giay_mc, tl, d):
    """Mat bang + mat cat 1-1 ho thang may. Goc (0,0) = goc trai duoi LONG ho.
    d: long=(Lx,Ly), vach, ban_ra=(trai,phai,duoi,tren) phan ban day nho ngoai vach, day_ban, lot, lot_ra, bv, cos_0, cos_day (day ban),
       giang=dict(ten,rong,cao,cos_dinh,tren,duoi,dai,gia), duoi_x,duoi_y,tren_x,tren_y, giua(so,phi,sh), vach_dung, vach_ngang,
       c=dict(phi,a,sh), y_cat; tuy chon: coc=[(x,y,D,ten)] + ngam_coc + neo_coc(so_ve,bv,dai), cot=[..], giang_mb=[(x1,y1,x2,y2)],
       truc_x, truc_y = [(ten, toa do)]"""
    _req(d, ["long", "vach", "ban_ra", "day_ban", "lot", "lot_ra", "bv", "cos_0", "cos_day", "giang", "giua", "y_cat"], "ho_thang_may")
    for k in ("duoi_x", "duoi_y", "tren_x", "tren_y", "vach_dung", "vach_ngang", "c"): _req(d, [k]); _req(d[k], _A, k)
    g = d["giang"]; _req(g, ["ten", "rong", "cao", "cos_dinh", "tren", "duoi", "dai"], "giang"); _req(d["giua"], _S, "giua")
    if d.get("coc"): _req(d, ["ngam_coc"], "ho_thang_may co coc")
    m = lambda v: v * tl; (Lx, Ly), t, (r1, r2, r3, r4) = d["long"], d["vach"], d["ban_ra"]; bv = d["bv"]; lr = d["lot_ra"]
    X1, X2, Y1, Y2 = -t - r1, Lx + t + r2, -t - r3, Ly + t + r4
    # --- mat bang
    tx, ty = d.get("truc_x") or [], d.get("truc_y") or []
    gm = d.get("giang_mb") or []
    gx1 = min([X1] + [q[0] for q in gm]); gx2 = max([X2] + [q[2] for q in gm]); gy1 = min([Y1] + [q[1] for q in gm]); gy2 = max([Y2] + [q[3] for q in gm])
    _mo_hinh(b, "MẶT BẰNG HỐ THANG MÁY", tl, giay_mb, gx1 - m(30 if ty else 18), gx2 + m(10), gy1 - m(30 if tx else 18), gy2 + m(4))
    for n, x in tx: b.truc((x, gy1 - m(20)), (x, gy2 + m(3)), n)
    for n, y in ty: b.truc((gx1 - m(20), y), (gx2 + m(3), y), n)
    hop = [(-t, -t, Lx + t, Ly + t)] + [tuple(q[:4]) for q in gm]
    _canh_hop(b, (X1, Y1, X2, Y2), hop)
    for q in hop: _canh_hop(b, q, [z for z in hop if z != q])
    b.cn(0, 0, Lx, Ly, "btong")
    for c in d.get("coc") or []:
        _ve_coc_mb(b, c[0], c[1], c[2], tl)
        if len(c) > 3: b.chu(c[0] - c[2] / 2 - m(1.5), c[1] + c[2] / 2 + m(1), c[3], 2.0, "P")
    for q in d.get("cot") or []: b.to_mau([(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])], "SOLID", vien="btong")
    b.net([(0, 0), (Lx, Ly)], "khuat"); b.net([(0, Ly), (Lx, 0)], "khuat")
    b.ky_hieu_cat((X1 - m(1.5), d["y_cat"]), (X2 + m(1.5), d["y_cat"]), "1", (0, 1))
    b.dim(_dedup_pts([X1, -t, 0, Lx, Lx + t, X2]), (gy1, gy1 - m(8))); b.dim([X1, X2], (gy1, gy1 - m(15)))
    b.dim(_dedup_pts([Y1, -t, 0, Ly, Ly + t, Y2]), (gx1, gx1 - m(8)), True); b.dim([Y1, Y2], (gx1, gx1 - m(15)), True)
    # --- mat cat 1-1 (y = 0 o day ban)
    H = round((_cos_m(d["cos_0"]) - _cos_m(d["cos_day"])) * 1000); D = d["day_ban"]; gT = round((_cos_m(g["cos_dinh"]) - _cos_m(d["cos_day"])) * 1000); gB = gT - g["cao"]
    if not D <= gB < gT <= H: raise ValueError("Thieu so lieu: cao do giang phai nam giua mat ban day va cos_0")
    if g["rong"] < t: raise ValueError("Thieu so lieu: giang phai rong >= vach")
    ph = [(H - m(4), "vach_dung", _sa(d["vach_dung"])), (H - m(11), "c", "%sx%g" % (_sa(d["c"]), d["c"]["a"])), (H - m(18), "vach_ngang", _sa(d["vach_ngang"]))]
    ph += [(gT - m(1), "g_tren", _ss(g["tren"]))] + ([((gT + gB) / 2, "g_gia", _ss(g["gia"]))] if g.get("gia") else [])
    ph += [((gT + gB) / 2 - m(5), "g_dai", _sa(g["dai"])), (gB, "g_duoi", _ss(g["duoi"])), (D / 2, "giua", _ss(d["giua"]))]
    ph = _sap_xep_y([(y, (k, s)) for y, k, s in ph], m(6.5)); xg = max(X2, Lx + g["rong"]) + m(5)
    ce = [(H, _fmt_cos(d["cos_0"])), (gT, _fmt_cos(g["cos_dinh"])), (0, _fmt_cos(d["cos_day"]))]; xl = min(X1 - lr, -g["rong"])
    yb = -d["lot"]; yd = yb - m(12); wl = m(max(rong(s, 2) for _, s in ce) + 4)
    _mo_hinh(b, "MẶT CẮT 1-1", tl, giay_mc, xl - m(19) - wl, xg + m(max(rong(s, 2) for _, (_, s) in ph) + 8.5), yd - m(18), max(H, ph[0][0]) + m(7))
    coc = [c for c in d.get("coc") or []]; khoang = [(X1 - lr, X2 + lr)]
    for c in coc:
        a, e = c[0] - c[2] / 2, c[0] + c[2] / 2; khoang = [z for p, q in khoang for z in ((p, min(q, a)), (max(p, e), q)) if z[1] - z[0] > 1]
        b.net([(a, yb - m(9)), (a, d["ngam_coc"]), (e, d["ngam_coc"]), (e, yb - m(9))], "manh"); b.ngat((a, yb - m(9)), (e, yb - m(9)))
        if d.get("neo_coc"):
            nc = d["neo_coc"]; _req(nc, ["so_ve", "bv", "dai"], "neo_coc"); rn = c[2] / 2 - nc["bv"]
            for i in range(nc["so_ve"]): xn = c[0] - rn + 2 * rn * i / max(1, nc["so_ve"] - 1); b.net([(xn, d["ngam_coc"]), (xn, d["ngam_coc"] + nc["dai"])], "thep")
    for p, q in khoang: b.to_mau([(p, yb), (q, yb), (q, 0), (p, 0)], "AR-CONC", 0.02, vien="manh")
    gr = g["rong"]
    b.net([(0, D), (0, H), (-t, H), (-t, gT), (-gr, gT), (-gr, gB), (-t, gB), (-t, D), (X1, D), (X1, 0), (X2, 0), (X2, D), (Lx + t, D),
           (Lx + t, gB), (Lx + gr, gB), (Lx + gr, gT), (Lx + t, gT), (Lx + t, H), (Lx, H), (Lx, D), (0, D)], "manh")
    # thep ban day: luoi duoi nam tren dau coc, be dung 2 dau
    yd1 = max(bv, d["ngam_coc"] if coc else 0); yt1 = D - bv; e = max(d["duoi_y"]["phi"], m(0.6)); xa, xb = X1 + bv, X2 - bv
    b.net([(xa, yt1), (xa, yd1), (xb, yd1), (xb, yt1)], "thep"); b.net([(xa + m(.5), yd1 + m(1)), (xa + m(.5), yt1), (xb - m(.5), yt1), (xb - m(.5), yd1 + m(1))], "thep")
    cd = _chia(xa + m(1.2), xb - m(1.2), d["duoi_y"]["a"]); ct = _chia(xa + m(1.2), xb - m(1.2), d["tren_y"]["a"])
    for x in cd: b.cham(x, yd1 + e, d["duoi_y"]["phi"])
    for x in ct: b.cham(x, yt1 - e, d["tren_y"]["phi"])
    for x in (xa + m(1), xb - m(1)): b.cham(x, D / 2, d["giua"]["phi"])
    # thep vach 2 ben + giang
    ys = _chia(D + m(1.5), H - bv, d["vach_ngang"]["a"]); diem = {}
    nc = max(1, int(d["c"]["a"] // ((ys[-1] - ys[0]) / (len(ys) - 1))))      # cu nc lop thep ngang co 1 hang thep C
    for x0, x1, ben in ((-t, 0, -1), (Lx, Lx + t, 1)):
        a, c = x0 + bv, x1 - bv
        for x, k in ((a, -1), (c, 1)): b.net([(x + k * 200 if X1 + bv < x + k * 200 < X2 - bv else x, yd1 + 2 * e), (x, yd1 + 2 * e), (x, H - bv)], "thep")
        for i, y in enumerate(ys):
            if gB - m(1) < y < gT + m(1): continue            # trong giang: nhu mau, khong ve chong len thep giang
            b.cham(a + m(.6), y, d["vach_ngang"]["phi"]); b.cham(c - m(.6), y, d["vach_ngang"]["phi"])
            if i % nc == 0: yy = y - m(.7); b.net([(a, yy + m(.9)), (a, yy), (c, yy), (c, yy + m(.9))], "dai")
        G = _tiet_dien(b, *((-gr, gB, 0, gT) if ben < 0 else (Lx, gB, Lx + gr, gT)), bv, g, tl)
        if ben > 0: diem = G
    xc = Lx + t - bv; yv = [y for y in ys if y > gT + m(1)] or ys[-2:]
    neo = {"vach_dung": [(xc, ph[0][0])], "c": [((2 * Lx + t) / 2, max(y for i, y in enumerate(ys) if i % nc == 0 and y > gT + m(1)) - m(.7))], "vach_ngang": [(xc - m(.6), y) for y in yv[:2]],
           "g_tren": diem["tren"][-1:], "g_gia": (diem.get("gia") or [None])[-1:], "g_dai": [(Lx + gr - bv, gB + g["cao"] * .3)], "g_duoi": diem["duoi"][-1:], "giua": [(xb - m(1), D / 2)]}
    sh = {"g_tren": g["tren"], "g_gia": g.get("gia"), "g_dai": g["dai"], "g_duoi": g["duoi"]}
    for y, (k, s) in ph: b.ghi_thep(neo[k], (xg, y), (sh.get(k) or d.get(k))["sh"], s)
    b.ghi_thep([(Lx * .18, yt1)], (Lx * .22, D + m(13)), d["tren_x"]["sh"], _sa(d["tren_x"])); kt = [x for x in ct if x < Lx * .5][-2:]
    b.ghi_thep([(x, yt1 - e) for x in kt], (Lx * .5, D + m(6)), d["tren_y"]["sh"], _sa(d["tren_y"]))
    trong = [x for x in cd if all(abs(x - c[0]) > c[2] / 2 + m(3) for c in coc)]; trai = not coc or coc[0][0] > Lx / 2; x0 = trong[1 if trai else len(trong) // 2]
    b.ghi_thep([(x0 + m(2), yd1)], (x0 + m(4), yb - m(4)), d["duoi_x"]["sh"], _sa(d["duoi_x"])); x1 = x0 + m(27); kt = sorted(trong, key=lambda x: abs(x - x1))[:2]
    b.ghi_thep([(x, yd1 + e) for x in kt], (x1 + m(4), yb - m(4)), d["duoi_y"]["sh"], _sa(d["duoi_y"]))
    b.chu(Lx / 2, (gT + gB) / 2 + m(2), "%s (%gx%g) - HAI BÊN" % (g["ten"], gr, g["cao"]), 2.0, "G"); b.chu(Lx / 2, H - m(5), "VÁCH HỐ THANG MÁY DÀY %g" % t, 2.0, "G")
    for x, k in ((0, -1), (Lx, 1)): b.net([(x + k * t / 2, H - m(5)), (Lx / 2 + k * m(rong("VÁCH HỐ THANG MÁY DÀY %g" % t, 2) / 2 + 1), H - m(5))], "manh")
    for y, s in _sap_xep_y(ce, m(6)): b.cao_do(xl - m(19), y, s, "T")
    b.dim([yb, 0, D, gB, gT, H], (xl, xl - m(8)), True); b.dim([0, H], (xl, xl - m(15)), True)
    b.dim(_dedup_pts([X1 - lr, X1, -t, 0, Lx, Lx + t, X2, X2 + lr]), (yb - m(10), yd - m(6))); b.dim([X1, X2], (yb - m(10), yd - m(13)))


# ---------------------------------------------------------------- 2. THANG BO (de xuat; mau chi ghi 1 dong "thep cau thang")
def thang_bo(b, giay, tl, d):
    """Mat cat doc 1 ve thang ban BTCT. Goc (0,0) = chan bac 1, mat san/chieu nghi duoi.
    d: ten, n_bac (so lan buoc len), b_bac, h_bac, day_ban, day_san (ban phia duoi), bv, cos_duoi, cos_tren, doc, ngang (phi,a,sh),
       dam_duoi, dam_tren = dict(ten,rong,cao,tren,duoi,dai); tuy chon: mu=dict(phi,a,sh,vuon) (None = 1 lop thep nhu mau),
       chieu_nghi=dict(dai, day, doc, ngang, dam=dict(...)) (None = ban san ngat)."""
    _req(d, ["ten", "n_bac", "b_bac", "h_bac", "day_ban", "day_san", "bv", "cos_duoi", "cos_tren", "doc", "ngang", "dam_duoi", "dam_tren"], "thang_bo")
    for k in ("doc", "ngang"): _req(d[k], _A, k)
    for k in ("dam_duoi", "dam_tren"): _req(d[k], ["ten", "rong", "cao", "tren", "duoi", "dai"], k)
    mu, cn = d.get("mu"), d.get("chieu_nghi")
    if mu: _req(mu, _A + ["vuon"], "mu")
    if cn: _req(cn, ["dai", "day", "doc", "ngang", "dam"], "chieu_nghi")
    m = lambda v: v * tl; n, B, h, t, bv = d["n_bac"], d["b_bac"], d["h_bac"], d["day_ban"], d["bv"]
    H, L, k = n * h, (n - 1) * B, h / B; c = 1 / math.hypot(1, k); s = k * c; T = t / c       # T = day ban do theo phuong dung
    if _cos_m(d["cos_duoi"]) is not None and _cos_m(d["cos_tren"]) is not None and abs((_cos_m(d["cos_tren"]) - _cos_m(d["cos_duoi"])) * 1000 - H) > 1:
        raise ValueError("Thieu so lieu: so bac x cao bac = %g khong khop chenh cao do" % H)
    d1, d2 = d["dam_duoi"], d["dam_tren"]; b1, h1, b2, h2 = d1["rong"], d1["cao"], d2["rong"], d2["cao"]
    if h1 < T or h2 < h + T: raise ValueError("Thieu so lieu: dam thang thap hon mep ban thang, kiem tra lai dam (can >= %.0f va %.0f)" % (T, h + T))
    ct = cn["day"] if cn else d["day_san"]; x3 = L + b2 + (cn["dai"] if cn else m(16)); x4 = x3 + (cn["dam"]["rong"] if cn else 0); xt = -b1 - m(16)
    y0 = -h1 - m(16)
    _mo_hinh(b, "MẶT CẮT %s-%s (VẾ THANG %s)" % ((d["ten"],) * 3), tl, giay, xt - m(14), x4 + m(20), y0 - m(13), H + m(27))
    ben = lambda x: k * x - T                                     # mat duoi ban thang
    # be tong
    bac = [(0, 0)] + [q for i in range(n) for q in ((i * B, (i + 1) * h), ((i + 1) * B, (i + 1) * h))][:-1]
    b.net([(xt, 0)] + bac + [(x3 if not cn else x4, H)], "manh")
    b.net([(xt, -d["day_san"]), (-b1, -d["day_san"]), (-b1, -h1), (0, -h1), (0, ben(0)), (L, ben(L)), (L, H - h2), (L + b2, H - h2), (L + b2, H - ct), (x3, H - ct)] +
          ([(x3, H - cn["dam"]["cao"]), (x4, H - cn["dam"]["cao"]), (x4, H)] if cn else []), "manh")
    b.ngat((xt, -d["day_san"]), (xt, 0))
    if not cn: b.ngat((x3, H - ct), (x3, H))
    _tiet_dien(b, -b1, -h1, 0, 0, bv, d1, tl); _tiet_dien(b, L, H - h2, L + b2, H, bv, d2, tl)
    if cn: _tiet_dien(b, x3, H - cn["dam"]["cao"], x4, H, bv, cn["dam"], tl)
    # thep doc ban thang: nam sat mat duoi, neo vao 2 dam
    f = lambda x, o: ben(x) + o / c; xe = min(L + b2 - bv, (H - bv + T - bv / c) / k)
    b.net([(-b1 + bv, f(0, bv)), (0, f(0, bv)), (xe, f(xe, bv))], "thep")
    e = max(d["ngang"]["phi"], m(.6)); nl = _chia(m(1), L / c - m(1), d["ngang"]["a"]); dg = [(u * c, f(u * c, bv + e)) for u in nl]
    for q in dg: b.cham(q[0], q[1], d["ngang"]["phi"])
    if mu:                                                        # thep mu 2 dau, be moc vuong goc mat ban
        z = t - 2 * bv; g = lambda x: f(x, t - bv); V = mu["vuon"]
        b.net([(-b1 + bv, g(0) - m(3)), (-b1 + bv, g(0)), (0, g(0)), (V, g(V)), (V + s * z, g(V) - c * z)], "thep")
        yc = min(g(L) + k * (b2 - bv), H - bv)
        b.net([(L - V + s * z, g(L - V) - c * z), (L - V, g(L - V)), (L, g(L)), (L + (yc - g(L)) / k, yc), (L + b2 - bv, yc), (L + b2 - bv, yc - m(3))], "thep")
        for r in (_chia(m(1), V / c - m(1), d["ngang"]["a"]), [L / c - u for u in _chia(m(1), V / c - m(1), d["ngang"]["a"])]):
            for u in r: b.cham(u * c, f(u * c, t - bv - e), d["ngang"]["phi"])
        q = [(V * .88, g(V * .88))]; b.ghi_thep(q, (V * .88 - m(4), g(V) + 2 * h + m(11)), mu["sh"], _sa(mu), "T")
        xq = L - V * .15; b.ghi_thep([(xq, g(xq))], (xq - m(4), H + m(21)), mu["sh"], _sa(mu), "T")
        b.dim([0, V], (0, g(V) + h + m(6) + h)); b.dim([L - V, L], (H, H + m(16)))
    if cn:
        ya = H - ct + bv; xa = L + bv; b.net([(xa, ya + m(2)), (xa, ya), (x4 - bv, ya), (x4 - bv, ya + m(2))], "thep")
        cc = _chia(L + b2 + m(1), x3 - m(1), cn["ngang"]["a"])
        for x in cc: b.cham(x, ya + e, cn["ngang"]["phi"])
        xm = (L + b2 + x3) / 2
        b.ghi_thep([(xm - m(8), ya)], (xm - m(9), H - ct - m(14)), cn["doc"]["sh"], _sa(cn["doc"])); b.ghi_thep([(x, ya + e) for x in cc[-3:-1]], (xm - m(5), H - ct - m(7)), cn["ngang"]["sh"], _sa(cn["ngang"]))
    # ghi thep ban thang o khoang trong duoi ban, ten dam
    x1, x2 = L * .46, L * .58; yq = ben(x1) - m(16)
    b.ghi_thep([(x1, f(x1, bv))], (x1 + m(3), yq), d["doc"]["sh"], _sa(d["doc"])); kk = sorted(dg, key=lambda q: abs(q[0] - x2))[:2]
    b.ghi_thep(kk, (x2 + m(3), yq + m(8)), d["ngang"]["sh"], _sa(d["ngang"]))
    for x, y, q in [(-b1 / 2, -h1, d1), (L + b2 / 2, H - h2, d2)] + ([((x3 + x4) / 2, H - cn["dam"]["cao"], cn["dam"])] if cn else []):
        b.chu(x, y - m(2.2), "%s(%gx%g)" % (q["ten"], q["rong"], q["cao"]), 2.0, "G")
    xd = L * .2; b.net([(xd, ben(xd)), (xd - s * t, ben(xd) + c * t)], "dim"); b.chu(xd + m(1.5), ben(xd) - m(3), "BẢN DÀY %g" % t, 2.0, "T")
    b.cao_do(xt + m(5), 0, _fmt_cos(d["cos_duoi"]), "P"); b.cao_do(L + b2 + m(6), H, _fmt_cos(d["cos_tren"]), "P")
    xs = [-b1, 0, L, L + b2] + ([x3, x4] if cn else []); b.dim(xs, (-h1 - m(5), y0), ghi={1: "%dx%g=%g" % (n - 1, B, L)})
    b.dim([xs[0], xs[-1]], (-h1 - m(5), y0 - m(7)))
    b.dim([0, H], (xt, xt - m(8)), True, ghi={0: "%dx%g=%g" % (n, h, H)}); xr = x4 + (0 if cn else m(3)); b.dim([H - h2, H - ct, H], (xr, xr + m(8)), True)


def mb_thang(b, giay, tl, d):
    """Mat bang ket cau thang 2 ve + chieu nghi. d: n_bac, b_bac, rong_ve, ho (khe giua 2 ve), dam_duoi, dam_tren (rong, ten), dai_cn, dam_cn (rong, ten), bv,
       doc, ngang (phi,a,sh). Goc (0,0) = mep dam duoi, mep ngoai ve 1."""
    _req(d, ["n_bac", "b_bac", "rong_ve", "ho", "dam_duoi", "dam_tren", "dai_cn", "dam_cn", "bv", "doc", "ngang"], "mb_thang")
    m = lambda v: v * tl; L = (d["n_bac"] - 1) * d["b_bac"]; R, o = d["rong_ve"], d["ho"]; W = 2 * R + o; b1, b2, b3 = (d[k]["rong"] for k in ("dam_duoi", "dam_tren", "dam_cn"))
    x2 = L + b2; x3 = x2 + d["dai_cn"]; x4 = x3 + b3; bv = d["bv"]
    _mo_hinh(b, "MẶT BẰNG KẾT CẤU THANG", tl, giay, -b1 - m(18), x4 + m(5), -m(21), W + m(6))
    for u, v in ((-b1, 0), (L, x2), (x3, x4)): b.cn(u, 0, v, W, "btong")
    b.net([(x2, 0), (x3, 0)], "btong"); b.net([(x2, W), (x3, W)], "btong")
    for y in (0, R + o):
        b.cn(0, y, L, y + R, "btong")
        for i in range(1, d["n_bac"] - 1): b.net([(i * d["b_bac"], y), (i * d["b_bac"], y + R)], "manh")
    for y, u, v in ((R * .8, m(3), L - m(3)), (R + o + R * .8, L - m(3), m(3))):     # mui ten huong len
        q = 1 if v > u else -1; b.net([(u, y), (v, y)], "kyhieu"); b.net([(v - q * m(2.5), y + m(1)), (v, y), (v - q * m(2.5), y - m(1))], "kyhieu"); b.chu(u + q * m(.5), y + m(1.8), "LÊN", 2.0, "T" if q > 0 else "P")
    b.net([(-b1 + bv, R * .3), (x2 - bv, R * .3)], "thep"); xn = round(L * .5 / d["b_bac"] - .5) * d["b_bac"] + d["b_bac"] / 2; b.net([(xn, bv), (xn, R - bv)], "thep")
    xx = xn + d["b_bac"] * .25; b.ghi_thep([(xx, R * .3)], (xx + m(1), R * .3 + m(3)), d["doc"]["sh"], _sa(d["doc"])); b.ghi_thep([(xn, R * .55)], (xn - m(1), R * .55 + m(1.5)), d["ngang"]["sh"], _sa(d["ngang"]), "T")
    for u, v, k in ((-b1, 0, "dam_duoi"), (L, x2, "dam_tren"), (x3, x4, "dam_cn")): b.chu((u + v) / 2, W / 2, d[k]["ten"], 2.0, "G", goc=90)
    b.chu((x2 + x3) / 2, W / 2, "CHIẾU NGHỈ", 2.0, "G")
    b.ky_hieu_cat((-b1 - m(1.5), R / 2), (x4 - m(1), R / 2), "1", (0, 1))
    b.dim([-b1, 0, L, x2, x3, x4], (0, -m(8)), ghi={1: "%dx%g=%g" % (d["n_bac"] - 1, d["b_bac"], L)}); b.dim([-b1, x4], (0, -m(15)))
    b.dim([0, R, R + o, W], (-b1, -b1 - m(8)), True); b.dim([0, W], (-b1, -b1 - m(15)), True)


# ---------------------------------------------------------------- 3. DAM LIEN TUC CO THEP GIA CUONG GOI, DAI DAY O GOI (de xuat; mau chi co lop 2 "1a" o dam con son)
def dam_goi(b, giay_doc, tl_doc, giay_cat2, tl_cat, d):
    """Mat dung dam nhieu nhip + mat cat 1-1 (goi), 2-2 (nhip). giay_cat2 = 2 khung.
    d: ten, rong, cao, h_san, cos, bv, truc=[(ten,x)], goi=[be rong goi], tren, duoi (so,phi,sh) chay suot, dai (phi,a,sh) giua nhip,
       dai_goi (phi,a,sh,doan) doan tinh tu mep goi, gia_cuong=[dict(goi=chi so, trai, phai (vuon tu mep goi, 0 = khong co), so, phi, sh)], goi_cat, (tuy chon) duoi2."""
    _req(d, ["ten", "rong", "cao", "h_san", "cos", "bv", "truc", "goi", "tren", "duoi", "dai", "dai_goi", "gia_cuong", "goi_cat"], "dam_goi")
    _req(d["dai_goi"], _A + ["doan"], "dai_goi")
    for q in d["gia_cuong"]: _req(q, ["goi", "trai", "phai"] + _S, "gia_cuong")
    if len(d["goi"]) != len(d["truc"]): raise ValueError("Thieu so lieu: goi phai co du be rong cho moi truc")
    m = lambda v: v * tl_doc; X = [x for _, x in d["truc"]]; G = [(x - w / 2, x + w / 2) for x, w in zip(X, d["goi"])]; h, bv = d["cao"], d["bv"]; dg = d["dai_goi"]
    gc = {q["goi"]: q for q in d["gia_cuong"]}; a0, a1 = G[0][0], G[-1][1]; ys = -m(9)
    _mo_hinh(b, "DẦM %s(%gx%g)" % (d["ten"], d["rong"], h), tl_doc, giay_doc, a0 - m(6), a1 + m(12), ys - m(36), h + m(21))
    for n, x in d["truc"]: b.truc((x, ys - m(27)), (x, h + m(2)), n)
    b.net([(a0, ys), (a0, h), (a1, h), (a1, ys)], "manh")
    for i, (u, v) in enumerate(G):
        b.ngat((u, ys), (v, ys))
        if i: b.net([(G[i - 1][1], ys), (G[i - 1][1], 0), (u, 0), (u, ys)], "manh"); b.net([(G[i - 1][1], h - d["h_san"]), (u, h - d["h_san"])], "khuat")
    yt, yb = h - bv, bv; mo = max(h * .45, m(3))
    b.net([(a0 + bv, yt - mo), (a0 + bv, yt), (a1 - bv, yt), (a1 - bv, yt - mo)], "thep"); b.net([(a0 + bv + m(.6), yb + mo * .6), (a0 + bv + m(.6), yb), (a1 - bv - m(.6), yb), (a1 - bv - m(.6), yb + mo * .6)], "thep")
    y2 = yt - max(25 + d["tren"]["phi"], m(1.3)); xdai = []
    for i, q in gc.items():                       # thep gia cuong = lop 2, duoi thep chay suot
        u, v = G[i]; p = [(u - q["trai"], y2), (v + q["phai"], y2)] if q["trai"] and q["phai"] else [(u + bv + m(.6), y2 - mo * .7), (u + bv + m(.6), y2), (v + q["phai"], y2)] if q["phai"] else [(u - q["trai"], y2), (v - bv - m(.6), y2), (v - bv - m(.6), y2 - mo * .7)]
        b.net(p, "thep"); xq = v + q["phai"] * .2 if q["phai"] else u - q["trai"] * .75
        b.ghi_thep([(xq, y2)], (xq + m(2), h + m(5)), q["sh"], _ss(q)); b.dim(_dedup_pts([u - q["trai"], u, v, v + q["phai"]]), (h, h + m(15)))
    for i in range(1, len(G)):
        u, v = G[i - 1][1], G[i][0]; dz = dg["doan"]
        if 2 * dz >= v - u: raise ValueError("Thieu so lieu: doan dai day dai hon nua nhip")
        tr = _chia(u + 50, u + dz, dg["a"]); ph = _chia(v - dz, v - 50, dg["a"]); gi = _chia(u + dz, v - dz, d["dai"]["a"])[1:-1]
        for x in tr + gi + ph: b.net([(x, yb), (x, yt)], "dai")
        L = v - u; b.dim([u, u + dz, v - dz, v], (0, ys - m(8)), ghi={j: "%s" % z for j, z in enumerate(("%s/%g" % (_sa(dg), dz), "%s/%g" % (_sa(d["dai"]), L - 2 * dz), "%s/%g" % (_sa(dg), dz)))})
        b.ghi_thep([(x, yb + m(2)) for x in tr[1:3]], (tr[2] + m(2), -m(5)), dg["sh"], _sa(dg)); b.ghi_thep([(x, yb + m(2)) for x in gi[:2]], (gi[1] + m(2), -m(5)), d["dai"]["sh"], _sa(d["dai"]))
        x = v - dz - m(19); b.ghi_thep([(x, yb)], (x + m(1), -m(5)), d["duoi"]["sh"], _ss(d["duoi"])); xm = (u + v) / 2; b.ghi_thep([(xm - m(18), yt)], (xm - m(16), h + m(5)), d["tren"]["sh"], _ss(d["tren"]))
    b.dim(_dedup_pts([a0] + X + [a1]), (ys - m(9), ys - m(15))); b.dim([a0, a1], (ys - m(9), ys - m(22))); b.dim([0, h], (a1, a1 + m(8)), True)
    i = d["goi_cat"]; q = gc.get(i)
    if not q: raise ValueError("Thieu so lieu: goi_cat phai la goi co thep gia cuong")
    xc = G[i][0] - q["trai"] * .5 if q["trai"] else G[i][1] + q["phai"] * .9; ben = i if i + 1 < len(G) else i - 1; xn = (G[ben][1] + G[ben + 1][0]) / 2 + m(9.5)
    for x, n in ((xc, "1"), (xn, "2")): b.ky_hieu_cat((x, -m(.5)), (x, h + m(.5)), n, (-1, 0))
    _ve_mat_cat_dam(b, tl_cat, giay_cat2[0], dict(d, tren2=q, dai=dg), "MẶT CẮT 1-1"); _ve_mat_cat_dam(b, tl_cat, giay_cat2[1], dict(d, tren2=None), "MẶT CẮT 2-2")

def _dim2(b, pts, tot, chan, off1, off2, doc=False, tol=1.0):
    """Ve 2 lop kich thuoc: chi tiet (off1) va tong (off2)."""
    p = _dedup_pts(pts, tol)
    if len(p) >= 2: b.dim(p, (chan, chan + off1), doc=doc)
    b.dim([tot[0], tot[-1]], (chan, chan + off2), doc=doc)


def _cham_buoc(b, x1, x2, y, step, phi, tl):
    """Rai cham thep tu x1 den x2 voi buoc thuc <= step, tra ve [(x, y)]."""
    span = x2 - x1
    n = 1 if span <= 1.0 else max(1, math.ceil(span / float(step) - 1e-6))
    xs = [(x1 + x2) / 2.0] if span <= 1.0 else [x1 + i * span / n for i in range(n + 1)]
    for x in xs: b.cham(x, y, float(phi))
    return [(x, y) for x in xs]


def _dat_chu(b, txt, tl, boxes, cands, goc=0, sh_off=None):
    """Chon vi tri khong de chu/vong so hieu trong boxes; tra ve (x, y) da dat."""
    r_sh = 2.4 * tl
    def _bx(px, py, can):
        bx = _chu_box(px, py, txt, 2.0, can, tl) if goc == 0 else (px - 1.1 * tl, py - rong(txt, 2.0) * tl / 2.0, px + 1.1 * tl, py + rong(txt, 2.0) * tl / 2.0)
        return bx, ((px + sh_off[0] - r_sh, py + sh_off[1] - r_sh, px + sh_off[0] + r_sh, py + sh_off[1] + r_sh) if sh_off else None)
    chon = next(((px, py, can, *bs) for px, py, can in cands for bs in [_bx(px, py, can)]
                 if not any(_hop_trung(bs[0], o, 0.4 * tl) or (bs[1] and _hop_trung(bs[1], o, 0.4 * tl)) for o in boxes)), None)
    if chon is None: chon = (*cands[0], *_bx(*cands[0]))
    b.chu(chon[0], chon[1], txt, 2.0, chon[2], goc=goc); boxes.append(chon[3])
    if chon[4]: boxes.append(chon[4])
    return chon[0], chon[1]


def _hang_cham(b, dx1, dx2, yc, info, tren, tl):
    """Ve 1 hang cham thep sat mep dai ngang yc."""
    so, phi = int(info["so"]), float(info["phi"])
    r_pad = max(phi, tl * 0.8) / 2.0
    y_c = yc - r_pad if tren else yc + r_pad
    xa, xb = dx1 + r_pad, dx2 - r_pad
    xs = [(xa + xb) / 2.0] if so <= 1 else [xa + i * (xb - xa) / (so - 1) for i in range(so)]
    for xp in xs: b.cham(xp, y_c, phi)
    return [(xp, y_c) for xp in xs]


def _o_tham(b, x0, y0, w_dan, h_dan, bv, tw, th, mx, my):
    """Ve lo tham trong tam dan D2; tra ve toa do goc (mx, my) cuc bo."""
    if tw > w_dan - 2 * bv or th > h_dan - 2 * bv: raise ValueError("Thieu so lieu: lo tham lon hon tam dan")
    if mx + tw > w_dan - bv or my + th > h_dan - bv: raise ValueError("Thieu so lieu: lo tham ra ngoai tam dan")
    b.cn(x0 + mx, y0 + my, x0 + mx + tw, y0 + my + th, "btong")
    b.net([(x0 + mx, y0 + my), (x0 + mx + tw, y0 + my + th)], "manh")
    b.net([(x0 + mx, y0 + my + th), (x0 + mx + tw, y0 + my)], "manh")
    return mx, my


# ---- 1. BE PHOT BTCT (6 HINH) ----
def _ve_tam_dan(b, ten, tl, giay, w_dan, h_dan, bv, tx, ty, tham=None):
    """Ve chi tiet tam dan D1 hoac D2 (co lo tham)."""
    m = lambda v: v * tl
    sx, sy = _thep_str(None, tx["phi"], tx["a"]), _thep_str(None, ty["phi"], ty["a"])
    gay_x = w_dan + m(4.5)
    phai = _sap_xep_y([(h_dan * 0.78, ("x", sx, tx["sh"])), (h_dan * 0.28, ("y", sy, ty["sh"]))], m(6.2))
    pad_l = m(19.0 if tham else 12.0)
    _mo_hinh(b, ten, tl, giay, -pad_l, gay_x + m(max(rong(sx, 2.0), rong(sy, 2.0)) + 8.5),
             min(-pad_l, phai[-1][0] - m(3.0)), max(h_dan + m(4.0), phai[0][0] + m(3.5)))
    b.cn(0.0, 0.0, w_dan, h_dan, "btong")
    if tham:
        tw, th = float(tham[0]), float(tham[1])
        mx, my = _o_tham(b, 0.0, 0.0, w_dan, h_dan, bv, *map(float, tham))
        y_hx = my + th + (h_dan - my - th) * 0.5 if (h_dan - my - th) >= 2 * bv else my * 0.5
        x_vy = mx * 0.5 if mx >= 2 * bv else mx + tw + (w_dan - mx - tw) * 0.5
        _dim2(b, [0.0, my, my + th, h_dan], [0.0, h_dan], 0.0, -m(8.0), -m(15.0), True, max(1.0, m(1.5)))
        _dim2(b, [0.0, mx, mx + tw, w_dan], [0.0, w_dan], 0.0, -m(8.0), -m(15.0), False, max(1.0, m(1.5)))
    else:
        y_hx, x_vy = h_dan * 0.52, w_dan * 0.45
        b.dim([0.0, h_dan], (0.0, -m(8.0)), doc=True); b.dim([0.0, w_dan], (0.0, -m(8.0)), doc=False)
    hk = min(m(1.2), 30.0)
    b.net([(bv, y_hx + hk), (bv, y_hx), (w_dan - bv, y_hx), (w_dan - bv, y_hx + hk)], "thep")
    b.net([(x_vy - hk, bv), (x_vy, bv), (x_vy, h_dan - bv), (x_vy - hk, h_dan - bv)], "thep")
    for y_ct, (tag, txt, sh) in phai:
        b.ghi_thep([(w_dan - bv - (w_dan - 2 * bv) * 0.15, y_hx) if tag == "x" else (x_vy, min(h_dan - bv, max(bv, y_ct)))],
                   (gay_x, y_ct), sh, txt, "P")


def be_phot(b, tl, giay6, d):
    """6 hinh be phot 3 ngan (bam to mau). y = 0 o day ban; lot phang; dam bien nho len tren ban day, vat vao long be.
    d: dai, rong (phu bi tuong), lot, lot_ra, day (ban day), dam_bien=dict(rong, cao, vat (be rong vat), so, phi, sh, dai), tuong, tuong_giua, x_giua, y_giua (tim tuong ngan),
       cao_tuong (tu mat ban day den day nap), nap, bv, cos_tren (mat nap), cos_duoi (day lop lot), thep_day_x/y, thep_dan_x/y (phi,a,sh),
       lo_thong=dict(so (so lo moi tuong ngan), rong, cao, cach_day, cao_tren (lo sat nap, 0 = khong co)), dan=dict(cot, hang, vi_tri_tham=(cot, hang) tinh tu 0, tham=(rong, cao, x, y))."""
    _req(d, ["dai", "rong", "lot", "lot_ra", "day", "dam_bien", "tuong", "tuong_giua", "x_giua", "y_giua",
             "cao_tuong", "nap", "bv", "cos_tren", "cos_duoi", "thep_day_x", "thep_day_y", "lo_thong",
             "dan", "thep_dan_x", "thep_dan_y"], "be_phot")
    if not isinstance(giay6, (tuple, list)) or len(giay6) != 6: raise ValueError("Thieu so lieu: giay6 phai gom 6 khung")
    _req_thep(d["dam_bien"], ["rong", "cao", "vat", "so", "phi", "sh", "dai"], "dam_bien")
    _req_thep(d["dam_bien"]["dai"], ["phi", "a", "sh"], "dam_bien.dai")
    for k in ("thep_day_x", "thep_day_y", "thep_dan_x", "thep_dan_y"): _req_thep(d[k], ["phi", "a", "sh"], k)
    _req(d["lo_thong"], ["so", "rong", "cao", "cach_day", "cao_tren"], "lo_thong"); _req(d["dan"], ["cot", "hang", "tham", "vi_tri_tham"], "dan")
    if len(d["dan"]["tham"]) != 4: raise ValueError("Thieu so lieu: dan.tham phai gom (rong, cao, x, y) - x, y tinh tu goc trai duoi tam D2")

    m = lambda v: v * tl
    dai, rong_b, lot, lot_ra, day = float(d["dai"]), float(d["rong"]), float(d["lot"]), float(d["lot_ra"]), float(d["day"])
    tuong, tg, xg, yg = float(d["tuong"]), float(d["tuong_giua"]), float(d["x_giua"]), float(d["y_giua"])
    cao_t, nap, bv = float(d["cao_tuong"]), float(d["nap"]), float(d["bv"])
    db, lt = d["dam_bien"], d["lo_thong"]
    db_r, db_c, db_so, db_phi = float(db["rong"]), float(db["cao"]), int(db["so"]), float(db["phi"])
    lo_r, lo_c, lo_cd = float(lt["rong"]), float(lt["cao"]), float(lt["cach_day"])
    cot_n, hang_n, tham = int(d["dan"]["cot"]), int(d["dan"]["hang"]), d["dan"]["tham"]
    xg1, xg2, yg1, yg2, tol = xg - tg / 2.0, xg + tg / 2.0, yg - tg / 2.0, yg + tg / 2.0, max(1.0, m(1.5))

    # Hinh 1: MAT BANG DAN THEP DAY BE PHOT
    tx, ty = d["thep_day_x"], d["thep_day_y"]
    sx, sy = _thep_str(None, tx["phi"], tx["a"]), _thep_str(None, ty["phi"], ty["a"])
    w_in = max(rong(sx, 2.0), rong(sy, 2.0))
    trong_mb = (dai - 2 * bv >= m(w_in + 18.0)) and (rong_b >= m(28.0))
    _mo_hinh(b, "MẶT BẰNG ĐAN THÉP ĐÁY BỂ PHỐT", tl, giay6[0], -lot_ra - m(19.0),
             dai + lot_ra + (m(4.0) if trong_mb else m(w_in + 13.0)), -lot_ra - m(4.0), rong_b + lot_ra + m(19.0))
    _ve_lot_vong(b, 0.0, 0.0, dai, rong_b, -lot_ra, -lot_ra, dai + lot_ra, rong_b + lot_ra); b.cn(0.0, 0.0, dai, rong_b, "btong")
    y_hx, x_vy, hk = rong_b * 0.30, dai * 0.30, min(m(1.2), 30.0)
    b.net([(bv, y_hx + hk), (bv, y_hx), (dai - bv, y_hx), (dai - bv, y_hx + hk)], "thep")
    b.net([(x_vy - hk, bv), (x_vy, bv), (x_vy, rong_b - bv), (x_vy - hk, rong_b - bv)], "thep")
    if trong_mb:
        b.ghi_thep([(x_vy, rong_b * 0.65)], (dai * 0.46, rong_b * 0.72), ty["sh"], sy, "P")
        b.ghi_thep([(dai * 0.54, y_hx)], (dai * 0.46, rong_b * 0.44), tx["sh"], sx, "P")
    else:
        for y_ct, (tag, txt, sh) in _sap_xep_y([(rong_b * 0.7, ("y", sy, ty["sh"])), (rong_b * 0.3, ("x", sx, tx["sh"]))], m(6.2)):
            b.ghi_thep([(x_vy, min(rong_b - bv, y_ct)) if tag == "y" else (dai - bv - 50.0, y_hx)], (dai + lot_ra + m(4.5), y_ct), sh, txt, "P")
    _dim2(b, [-lot_ra, 0.0, dai, dai + lot_ra], [-lot_ra, dai + lot_ra], rong_b + lot_ra, m(8.0), m(15.0), False, tol)
    _dim2(b, [-lot_ra, 0.0, rong_b, rong_b + lot_ra], [-lot_ra, rong_b + lot_ra], -lot_ra, -m(8.0), -m(15.0), True, tol)

    # Hinh 2: MAT BANG BE PHOT
    n_lo = int(lt["so"])
    def _lo(u, v):            # chia deu n_lo lo trong doan u..v
        k = (v - u - n_lo * lo_r) / (n_lo + 1)
        if k < 30: raise ValueError("Thieu so lieu: lo thong khong vua tuong ngan")
        return [(u + k + i * (k + lo_r), u + k + i * (k + lo_r) + lo_r) for i in range(n_lo)]
    def _dac(u, v, lo): q = [u] + [z for l in lo for z in l] + [v]; return list(zip(q[::2], q[1::2]))
    lo1, lo2 = _lo(tuong, yg1), _lo(tuong, xg1); y_cat = sum(lo1[-1]) / 2.0
    _mo_hinh(b, "MẶT BẰNG BỂ PHỐT", tl, giay6[1], -lot_ra - m(19.0), dai + lot_ra + m(6.5), -lot_ra - m(4.0), rong_b + lot_ra + m(19.0))
    _ve_lot_vong(b, 0.0, 0.0, dai, rong_b, -lot_ra, -lot_ra, dai + lot_ra, rong_b + lot_ra)
    for rx1, ry1, rx2, ry2 in ((0.0, 0.0, tuong, rong_b), (dai - tuong, 0.0, dai, rong_b), (tuong, 0.0, dai - tuong, tuong),
                               (tuong, rong_b - tuong, dai - tuong, rong_b), *((xg1, u, xg2, v) for u, v in _dac(tuong, rong_b - tuong, lo1)),
                               *((u, yg1, v, yg2) for u, v in _dac(tuong, xg1, lo2))):
        if rx2 - rx1 > 1.0 and ry2 - ry1 > 1.0: b.to_mau([(rx1, ry1), (rx2, ry1), (rx2, ry2), (rx1, ry2)], "ANSI31", 0.5)
    for r in ((0.0, 0.0, dai, rong_b), (xg2, tuong, dai - tuong, rong_b - tuong), (tuong, yg2, xg1, rong_b - tuong), (tuong, tuong, xg1, yg1)): b.cn(*r, "btong")
    for u, v in lo1: b.net([(xg1, u), (xg2, u)], "btong"); b.net([(xg1, v), (xg2, v)], "btong")
    for u, v in lo2: b.net([(u, yg1), (u, yg2)], "btong"); b.net([(v, yg1), (v, yg2)], "btong")
    b.chu((tuong + xg1) / 2.0, (yg2 + rong_b - tuong) / 2.0, "BỂ LỌC", 2.0, "G")
    b.chu((tuong + xg1) / 2.0, (tuong + yg1) / 2.0, "BỂ LẮNG", 2.0, "G")
    b.chu((xg2 + dai - tuong) / 2.0, (yg2 + rong_b - tuong) / 2.0, "BỂ CHỨA", 2.0, "G")
    b.dim([tuong] + [z for q in lo1 for z in q] + [yg1], (xg2, xg2 + m(6.0)), doc=True); b.dim([tuong] + [z for q in lo2 for z in q] + [xg1], (yg2, yg2 + m(6.0)))
    b.ky_hieu_cat((-lot_ra - m(1.5), y_cat), (dai + lot_ra + m(1.5), y_cat), "1", (0, 1))
    _dim2(b, [-lot_ra, 0.0, tuong, xg1, xg2, dai - tuong, dai, dai + lot_ra], [-lot_ra, dai + lot_ra], rong_b + lot_ra, m(8.0), m(15.0), False, tol)
    _dim2(b, [-lot_ra, 0.0, tuong, yg1, yg2, rong_b - tuong, rong_b, rong_b + lot_ra], [-lot_ra, rong_b + lot_ra], -lot_ra, -m(8.0), -m(15.0), True, tol)

    # Hinh 3: MAT CAT 1-1
    y_db_bot, w_vat = 0.0, float(db["vat"])
    if db_c < day or 2 * (db_r + w_vat) >= dai: raise ValueError("Thieu so lieu: dam bien phai cao >= ban day va lot vua long be")
    ct, cd = _cos_m(d["cos_tren"]), _cos_m(d["cos_duoi"])
    if ct is not None and cd is not None and abs((ct - cd) * 1000 - (lot + day + cao_t + nap)) > 1: raise ValueError("Thieu so lieu: cos_tren - cos_duoi khong khop tong chieu cao be")
    y_wtop, y_top = day + cao_t, day + cao_t + nap
    s_ctren, s_cduoi = _fmt_cos(d["cos_tren"]), _fmt_cos(d["cos_duoi"])
    y_ct0 = max(db_c + m(4.0), 3 * m(6.2))
    phai_mc = _sap_xep_y([(y_ct0, ("db_dai", _thep_str(None, db["dai"]["phi"], db["dai"]["a"]), db["dai"]["sh"])),
                          (y_ct0 - m(6.2), ("db_bar", _thep_str(db_so, db_phi), db["sh"])),
                          (bv + m(5.5), ("day_y", sy, ty["sh"])), (bv, ("day_x", sx, tx["sh"]))], m(6.2))
    gay_mc = dai + lot_ra + m(4.5)
    _mo_hinh(b, "MẶT CẮT 1-1", tl, giay6[2], -lot_ra - m(19.0 + max(rong(s_ctren, 2.0), rong(s_cduoi, 2.0)) + 4.0),
             gay_mc + m(max(rong(it[1][1], 2.0) for it in phai_mc) + 8.5), y_db_bot - lot - m(19.0), max(y_top + m(4.0), phai_mc[0][0] + m(3.5)))
    if lot > 0: b.to_mau([(-lot_ra, -lot), (dai + lot_ra, -lot), (dai + lot_ra, 0.0), (-lot_ra, 0.0)], "AR-CONC", 0.02, vien="manh")
    b.net([(0.0, 0.0), (dai, 0.0), (dai, db_c), (dai - db_r, db_c), (dai - db_r - w_vat, day), (db_r + w_vat, day), (db_r, db_c), (0.0, db_c)], "manh", kin=True)
    n_t, db_pts_r = db_so // 2, []
    for x0 in (0.0, dai - db_r):
        dx1, dy1, dx2, dy2 = x0 + bv, y_db_bot + bv, x0 + db_r - bv, db_c - bv
        _ve_moc_dai(b, dx1, dy1, dx2, dy2, tl)
        pts_t, pts_b = _hang_cham(b, dx1, dx2, dy2, {"so": n_t, "phi": db_phi}, True, tl), _hang_cham(b, dx1, dx2, dy1, {"so": db_so - n_t, "phi": db_phi}, False, tl)
        if x0 > 0: db_pts_r = pts_t + pts_b
    hk_d = max(20.0, min(db_c - 2.0 * bv, 80.0))
    b.net([(bv + 10.0, bv + hk_d), (bv + 10.0, bv), (dai - bv - 10.0, bv), (dai - bv - 10.0, bv + hk_d)], "thep")
    d_dot_b = max(float(ty["phi"]), m(0.8))
    dots_day = _cham_buoc(b, db_r + d_dot_b / 2.0, dai - db_r - d_dot_b / 2.0, bv + d_dot_b / 2.0, ty["a"], ty["phi"], tl)
    lo_y1, lo_y2, w_dan = day + lo_cd, day + lo_cd + lo_c, dai / cot_n; y_lt = y_wtop - float(lt["cao_tren"])
    for rx1, ry1, rx2, ry2 in ((0.0, db_c, tuong, y_wtop), (dai - tuong, db_c, dai, y_wtop), (xg1, day, xg2, lo_y1), (xg1, lo_y2, xg2, y_lt)):
        if ry2 - ry1 > 1.0: b.to_mau([(rx1, ry1), (rx2, ry1), (rx2, ry2), (rx1, ry2)], "ANSI31", 0.5, vien="manh")
    b.net([(xg1, lo_y1), (xg1, lo_y2)], "manh"); b.net([(xg2, lo_y1), (xg2, lo_y2)], "manh"); 
    for u, v in lo2:
        b.cn(u, lo_y1, v, lo_y2, "manh")
        if y_lt < y_wtop: b.cn(u, y_lt, v, y_wtop, "manh")
    for i in range(cot_n): b.to_mau([(i * w_dan, y_wtop), ((i + 1) * w_dan, y_wtop), ((i + 1) * w_dan, y_top), (i * w_dan, y_top)], "AR-CONC", 0.02, vien="manh")
    y_bl = (day + lo_y1) * 0.5 if (y_wtop - lo_y2 < m(6.0) and lo_y1 - day >= m(6.0)) else (lo_y2 + y_lt) / 2.0
    b.chu((tuong + xg1) / 2.0, y_bl, "BỂ LẮNG", 2.0, "G"); b.chu((xg2 + dai - tuong) / 2.0 + m(4.0), (lo_y2 + y_lt) / 2.0, "BỂ CHỨA", 2.0, "G"); b.dim(_dedup_pts([day, lo_y1, lo_y2, y_lt, y_wtop]), (xg2, xg2 + m(6.0)), doc=True)
    for y_ct, (tag, txt, sh) in phai_mc:
        pts_p = {"db_dai": [(dai - bv, db_c * 0.7)], "db_bar": sorted(db_pts_r, key=lambda q: (-q[1], -q[0]))[:2],
                 "day_y": dots_day[-2:], "day_x": [(max(xg2 + 30.0, dai - db_r - w_vat - m(8.0)), bv)]}[tag]
        b.ghi_thep(pts_p, (gay_mc, y_ct), sh, txt, "P")
    for ye, lbl in _sap_xep_y([(y_top, s_ctren), (-lot, s_cduoi)], m(5.5)): b.cao_do(-lot_ra - m(19.0), ye, lbl, "T")
    _dim2(b, [-lot, 0.0, day, db_c, y_wtop, y_top], [-lot, y_top], -lot_ra, -m(8.0), -m(15.0), True, tol)
    _dim2(b, [-lot_ra, 0.0, tuong, db_r, xg1, xg2, dai - db_r, dai - tuong, dai, dai + lot_ra], [-lot_ra, dai + lot_ra], y_db_bot - lot, -m(8.0), -m(15.0), False, tol)

    # Hinh 4, 5, 6: MAT BANG TAM DAN & TAM DAN D1, D2
    h_dan = rong_b / hang_n
    _mo_hinh(b, "MẶT BẰNG TẤM ĐAN BỂ PHỐT", tl, giay6[3], -m(19.0), dai + m(4.0), -m(4.0), rong_b + m(19.0))
    for r in ((tuong, tuong, dai - tuong, rong_b - tuong), (xg1, tuong, xg2, rong_b - tuong), (tuong, yg1, xg1, yg2)): b.cn(*r, "khuat")
    b.cn(0.0, 0.0, dai, rong_b, "btong")
    for i in range(1, cot_n): b.net([(i * w_dan, 0.0), (i * w_dan, rong_b)], "btong")
    for j in range(1, hang_n): b.net([(0.0, j * h_dan), (dai, j * h_dan)], "btong")
    (c_d2, r_d2), tw, th = d["dan"]["vi_tri_tham"], float(tham[0]), float(tham[1])
    for i in range(cot_n):
        for j in range(hang_n):
            x0, y0 = i * w_dan, j * h_dan
            if i == c_d2 and j == r_d2:
                mx_l, _ = _o_tham(b, x0, y0, w_dan, h_dan, bv, tw, th, *map(float, tham[2:]))
                b.so_hieu(x0 + max(m(3.0), mx_l * 0.5), y0 + h_dan * 0.5, "Đ2")
            else: b.so_hieu(x0 + w_dan * 0.5, y0 + h_dan * 0.72, "Đ1")
    _dim2(b, [i * w_dan for i in range(cot_n + 1)], [0.0, dai], rong_b, m(8.0), m(15.0), False)
    _dim2(b, [j * h_dan for j in range(hang_n + 1)], [0.0, rong_b], 0.0, -m(8.0), -m(15.0), True)
    _ve_tam_dan(b, "TẤM ĐAN Đ1 (SL: %02d)" % (cot_n * hang_n - 1), tl, giay6[4], w_dan, h_dan, bv, d["thep_dan_x"], d["thep_dan_y"])
    _ve_tam_dan(b, "TẤM ĐAN Đ2 (SL: 01)", tl, giay6[5], w_dan, h_dan, bv, d["thep_dan_x"], d["thep_dan_y"], tham)


# ---- 2. LANH TO BTCT (MAT DUNG + MAT CAT 1-1) ----
def lanh_to(b, giay_dung, tl_dung, giay_cat, tl_cat, d):
    """Ve mat dung lanh to tren o cua va mat cat 1-1."""
    _req(d, ["ten", "sl", "o_cua", "gac", "rong", "cao", "bv", "cos_day", "tren", "duoi", "dai"], "lanh_to")
    for k, flds in (("tren", ["so", "phi", "sh"]), ("duoi", ["so", "phi", "sh"]), ("dai", ["phi", "a", "sh"])): _req_thep(d[k], flds, k)
    o_cua, gac, rong_lt, cao_lt, bv = float(d["o_cua"]), float(d["gac"]), float(d["rong"]), float(d["cao"]), float(d["bv"])
    L_tot, sl_txt = o_cua + 2.0 * gac, ("%02d" % int(d["sl"]) if isinstance(d["sl"], (int, float)) else str(d["sl"]))

    m = lambda v: v * tl_dung
    x_wl, x_wr = -max(250.0, m(9.0)), L_tot + max(250.0, m(9.0))
    y_wb, y_wt = -max(300.0, m(12.0)), cao_lt + max(250.0, m(9.0))
    s_cos, s_tr = _fmt_cos(d["cos_day"]), _thep_str(d["tren"]["so"], d["tren"]["phi"])
    s_du, s_da = _thep_str(d["duoi"]["so"], d["duoi"]["phi"]), _thep_str(None, d["dai"]["phi"], d["dai"]["a"])
    duoi_trong, x_cd, y_nt = o_cua >= m(rong(s_du, 2.0) + 14.0), x_wl - m(4.0), y_wt + m(6.0)
    _mo_hinh(b, "LANH TÔ %s (SL: %s)" % (d["ten"], sl_txt), tl_dung, giay_dung, min(x_cd - m(rong(s_cos, 2.0) + 4.0), x_wl - m(3.0)),
             max(x_wr + m(12.0), L_tot * 0.55 + m(rong(s_da, 2.0) + 9.0)), y_wb - m(19.0), y_nt + m(4.0))
    b.to_mau([(x_wl, y_wb), (gac, y_wb), (gac, 0.0), (0.0, 0.0), (0.0, cao_lt), (L_tot, cao_lt),
              (L_tot, 0.0), (gac + o_cua, 0.0), (gac + o_cua, y_wb), (x_wr, y_wb), (x_wr, y_wt), (x_wl, y_wt)], "ANSI31", 0.5)
    b.net([(gac, y_wb), (gac, 0.0)], "manh"); b.net([(gac + o_cua, y_wb), (gac + o_cua, 0.0)], "manh"); b.cn(0.0, 0.0, L_tot, cao_lt, "manh")
    for p1, p2 in (((x_wl, y_wt), (x_wr, y_wt)), ((x_wl, y_wb), (x_wl, y_wt)), ((x_wr, y_wb), (x_wr, y_wt)),
                   ((x_wl, y_wb), (gac, y_wb)), ((gac + o_cua, y_wb), (x_wr, y_wb))): b.ngat(p1, p2)
    y_b, y_t = bv, cao_lt - bv
    b.net([(bv, y_b + 15.0), (bv, y_t), (L_tot - bv, y_t), (L_tot - bv, y_b + 15.0)], "thep")
    b.net([(bv + 10.0, y_t - 15.0), (bv + 10.0, y_b), (L_tot - bv - 10.0, y_b), (L_tot - bv - 10.0, y_t - 15.0)], "thep")
    a_dai, xs_dai, xd = float(d["dai"]["a"]), [], 50.0
    while xd <= L_tot - 50.0 + 1e-6: xs_dai.append(xd); xd += a_dai
    if xs_dai and (L_tot - 50.0 - xs_dai[-1] > 1.0): xs_dai.append(L_tot - 50.0)
    for x_d in xs_dai: b.net([(x_d, y_b), (x_d, y_t)], "dai")
    x_cut = gac + o_cua * (0.25 if duoi_trong else 0.5)
    b.ky_hieu_cat((x_cut, -m(1.5)), (x_cut, cao_lt + m(1.5)), "1", (-1, 0)); b.cao_do(x_cd, 0.0, s_cos, "T")
    x_tr_g = min(gac + o_cua * 0.38, L_tot * 0.42); x_da_g = max(x_tr_g + m(4.0), L_tot * 0.56)
    b.ghi_thep([(x_tr_g, y_t)], (x_tr_g, y_nt), d["tren"]["sh"], s_tr, "T")
    b.ghi_thep([(x_d, (y_b + y_t) * 0.5) for x_d in xs_dai if x_d >= x_da_g - m(4.0)][:2] or [(xs_dai[-1], (y_b + y_t) * 0.5)],
               (x_da_g, y_nt), d["dai"]["sh"], s_da, "P")
    b.ghi_thep([(gac + o_cua * 0.55, y_b)] if duoi_trong else [(L_tot - gac * 0.5, y_b)],
               (gac + o_cua * 0.45, -m(7.0)) if duoi_trong else (x_wr + m(12.0), -m(5.0)), d["duoi"]["sh"], s_du, "P")
    b.dim([0.0, cao_lt], (L_tot, x_wr + m(8.0)), doc=True)
    _dim2(b, [0.0, gac, gac + o_cua, L_tot], [0.0, L_tot], 0.0, y_wb - m(8.0), y_wb - m(15.0), False)

    mc = lambda v: v * tl_cat
    phai_c = _sap_xep_y([(cao_lt + mc(2.0), ("tren", s_tr, d["tren"]["sh"])), (cao_lt * 0.45, ("dai", s_da, d["dai"]["sh"])),
                         (-mc(1.0), ("duoi", s_du, d["duoi"]["sh"]))], mc(6.2))
    gay_c = rong_lt / 2.0 + mc(4.5)
    _mo_hinh(b, "MẶT CẮT 1-1", tl_cat, giay_cat, -rong_lt / 2.0 - mc(13.0),
             gay_c + mc(max(rong(it[1][1], 2.0) for it in phai_c) + 8.5),
             min(-mc(12.0), phai_c[-1][0] - mc(3.0)), max(cao_lt + mc(4.0), phai_c[0][0] + mc(3.5)))
    b.cn(-rong_lt / 2.0, 0.0, rong_lt / 2.0, cao_lt, "manh")
    dx1, dy1, dx2, dy2 = -rong_lt / 2.0 + bv, bv, rong_lt / 2.0 - bv, cao_lt - bv
    _ve_moc_dai(b, dx1, dy1, dx2, dy2, tl_cat)
    pts_t, pts_b = _hang_cham(b, dx1, dx2, dy2, d["tren"], True, tl_cat), _hang_cham(b, dx1, dx2, dy1, d["duoi"], False, tl_cat)
    for y_ct, (tag, txt, sh) in phai_c:
        b.ghi_thep(pts_t[-2:] if tag == "tren" else (pts_b[-2:] if tag == "duoi" else [(dx2, cao_lt * 0.45)]), (gay_c, y_ct), sh, txt, "P")
    b.dim([0.0, cao_lt], (-rong_lt / 2.0, -rong_lt / 2.0 - mc(8.0)), doc=True); b.dim([-rong_lt / 2.0, rong_lt / 2.0], (0.0, -mc(8.0)), doc=False)


# ---- 3. THEP SAN (MAT BANG + MAT CAT 1-1) ----
def _mu_span(mi, bv):
    """Tra ve (mep_1, mep_2, dau_1, dau_2, vuon_1, vuon_2) cho thanh thep mu."""
    c, bd = (float(mi["x"]) if str(mi["phuong"]).lower() == "x" else float(mi["y"])), float(mi["b_dam"])
    d1, d2, v1, v2 = c - bd / 2.0, c + bd / 2.0, float(mi["vuon_1"]), float(mi["vuon_2"])
    return d1, d2, (d1 - v1 if v1 > 0 else d1 + bv), (d2 + v2 if v2 > 0 else d2 - bv), v1, v2


def thep_san(b, giay_mb, tl_mb, giay_cat, tl_cat, d):
    """Ve mat bang bo tri thep san va mat cat 1-1 theo phuong X."""
    _req(d, ["truc_x", "truc_y", "bien", "cot", "dam", "o_san", "h_san", "h_dam", "bv", "cos", "duoi_x", "duoi_y", "mu", "cau_tao", "y_cat"], "thep_san")
    if not d["truc_x"] or not d["truc_y"] or len(d["bien"]) != 4: raise ValueError("Thieu so lieu: truc_x, truc_y khong rong va bien gom 4 so")
    for k in ("duoi_x", "duoi_y", "cau_tao"): _req_thep(d[k], ["phi", "a", "sh"], k)
    for i, mi in enumerate(d["mu"]):
        _req_thep(mi, ["phuong", "x", "y", "b_dam", "vuon_1", "vuon_2", "phi", "a", "sh"], "mu[%d]" % i)
        if str(mi["phuong"]).lower() not in ("x", "y"): raise ValueError("Thieu so lieu: mu[%d].phuong phai la 'x' hoac 'y'" % i)

    m = lambda v: v * tl_mb
    tx_s, ty_s = sorted(d["truc_x"], key=lambda t: t[1]), sorted(d["truc_y"], key=lambda t: t[1])
    bx1, bx2, by1, by2 = min(d["bien"][0], d["bien"][2]), max(d["bien"][0], d["bien"][2]), min(d["bien"][1], d["bien"][3]), max(d["bien"][1], d["bien"][3])
    dam_h = [(min(q[0], q[2]), min(q[1], q[3]), max(q[0], q[2]), max(q[1], q[3])) for q in d["dam"]]
    all_r = list(d["cot"]) + dam_h
    gx1, gx2 = min([bx1] + [t[1] for t in tx_s] + [q[0] for q in all_r]), max([bx2] + [t[1] for t in tx_s] + [q[2] for q in all_r])
    gy1, gy2 = min([by1] + [t[1] for t in ty_s] + [q[1] for q in all_r]), max([by2] + [t[1] for t in ty_s] + [q[3] for q in all_r])
    pts_xt, pts_yt = _dedup_pts([gx1] + [t[1] for t in tx_s] + [gx2]), _dedup_pts([gy1] + [t[1] for t in ty_s] + [gy2])
    y_truc_b, x_truc_l = gy1 - (m(19.0) if len(pts_xt) >= 3 else m(13.0)), gx1 - (m(19.0) if len(pts_yt) >= 3 else m(13.0))
    y_cat, bv = float(d["y_cat"]), float(d["bv"])

    _mo_hinh(b, "MẶT BẰNG THÉP SÀN", tl_mb, giay_mb, x_truc_l - m(7.0), gx2 + m(6.5), y_truc_b - m(4.2), gy2 + m(2.8))
    for ten_t, xt in tx_s: b.truc((xt, y_truc_b), (xt, gy2 + m(2.5)), str(ten_t), dau="dau")
    for ten_t, yt in ty_s: b.truc((x_truc_l, yt), (gx2 + m(2.5), yt), str(ten_t), dau="dau")
    b.cn(bx1, by1, bx2, by2, "khuat")
    for q in dam_h: _canh_hop(b, q, [p for p in dam_h if p != q])
    for cx1, cy1, cx2, cy2 in d["cot"]: b.to_mau([(cx1, cy1), (cx2, cy1), (cx2, cy2), (cx1, cy2)], "SOLID", vien="btong")

    boxes = list(dam_h) + [(gx1 - m(6.0), y_cat - m(2.0), gx1 + m(1.0), y_cat + m(5.0)), (gx2 - m(1.0), y_cat - m(2.0), gx2 + m(6.0), y_cat + m(5.0))]
    dx_inf, dy_inf = d["duoi_x"], d["duoi_y"]
    s_dx, s_dy, hk = _thep_str(None, dx_inf["phi"], dx_inf["a"]), _thep_str(None, dy_inf["phi"], dy_inf["a"]), min(m(1.4), 80.0)
    for os_it in d["o_san"]:
        if len(os_it) != 5: raise ValueError("Thieu so lieu: o_san phai gom (x1, y1, x2, y2, ten)")
        ox1, ox2 = min(float(os_it[0]), float(os_it[2])), max(float(os_it[0]), float(os_it[2]))
        oy1, oy2 = min(float(os_it[1]), float(os_it[3])), max(float(os_it[1]), float(os_it[3]))
        yb = oy1 + (oy2 - oy1) * (0.35 if abs(y_cat - (oy1 + (oy2 - oy1) * 0.35)) > m(5.0) else 0.65)
        xb, xm, ym = ox1 + (ox2 - ox1) * 0.42, (ox1 + ox2) * 0.54, oy1 + (oy2 - oy1) * 0.62
        b.net([(ox1, yb + hk), (ox1, yb), (ox2, yb), (ox2, yb + hk)], "thep")
        b.net([(xb - hk, oy1), (xb, oy1), (xb, oy2), (xb - hk, oy2)], "thep")
        off_x, off_y = rong(s_dx, 2.0) * tl_mb * 0.5 + m(2.6), rong(s_dy, 2.0) * tl_mb * 0.5 + m(2.8)
        px_c, py_c = _dat_chu(b, s_dx, tl_mb, boxes, [(xm, yb + m(2.0), "G"), (xm, yb - m(2.0), "G")], sh_off=(off_x, 0.0))
        b.so_hieu(px_c + off_x, py_c, dx_inf["sh"], r=2.0)
        px_y, py_y = _dat_chu(b, s_dy, tl_mb, boxes, [(xb - m(2.0), ym, "G"), (xb + m(2.0), ym, "G")], goc=90, sh_off=(0.0, off_y))
        b.so_hieu(px_y, py_y + off_y, dy_inf["sh"], r=2.0)
        if str(os_it[4]): _dat_chu(b, str(os_it[4]), tl_mb, boxes, [(ox2 - m(5.0), oy2 - m(5.0), "P"), (ox1 + m(5.0), oy2 - m(5.0), "T")])

    for mi in d["mu"]:
        ph, mx, my = str(mi["phuong"]).lower(), float(mi["x"]), float(mi["y"])
        d1, d2, a1, a2, v1, v2 = _mu_span(mi, bv)
        s_m = _thep_str(None, mi["phi"], mi["a"]); wm = rong(s_m, 2.0) * tl_mb
        if ph == "x":
            b.net([(a1, my - hk), (a1, my), (a2, my), (a2, my - hk)], "thep")
            if v1 > 0: b.dim([a1, d1], (my, my + m(4.0)), doc=False)
            if v2 > 0: b.dim([d2, a2], (my, my + m(4.0)), doc=False)
            xc_m = (d2 + m(1.5) + wm * 0.5) if v2 >= v1 else (d1 - m(6.5) - wm * 0.5)
            px_m, py_m = _dat_chu(b, s_m, tl_mb, boxes, [(xc_m, my - m(2.8), "G"), (xc_m, my + m(8.0), "G"), (xc_m, my - m(7.0), "G")], sh_off=(wm * 0.5 + m(2.5), 0.0))
            b.so_hieu(px_m + wm * 0.5 + m(2.5), py_m, mi["sh"], r=2.0)
        else:
            b.net([(mx + hk, a1), (mx, a1), (mx, a2), (mx + hk, a2)], "thep")
            if v1 > 0: b.dim([a1, d1], (mx, mx + m(4.5)), doc=True)
            if v2 > 0: b.dim([d2, a2], (mx, mx + m(4.5)), doc=True)
            yc_m = (d2 + m(1.5) + wm * 0.5) if v2 >= v1 else (d1 - m(6.5) - wm * 0.5)
            px_m, py_m = _dat_chu(b, s_m, tl_mb, boxes, [(mx - m(2.0), yc_m, "G"), (mx - m(6.0), yc_m, "G")], goc=90, sh_off=(0.0, wm * 0.5 + m(2.6)))
            b.so_hieu(px_m, py_m + wm * 0.5 + m(2.6), mi["sh"], r=2.0)
    b.ky_hieu_cat((gx1 - m(2.0), y_cat), (gx2 + m(2.0), y_cat), "1", (0, 1))
    _dim2(b, pts_xt, pts_xt, gy1, -m(8.0), -m(15.0), False); _dim2(b, pts_yt, pts_yt, gx1, -m(8.0), -m(15.0), True)

    # Hinh 2: MAT CAT 1-1
    mc = lambda v: v * tl_cat
    h_san, h_dam = float(d["h_san"]), float(d["h_dam"])
    cut_beams = sorted([(x1, x2) for x1, y1, x2, y2 in dam_h if y1 <= y_cat <= y2 and (y2 - y1) >= (x2 - x1)])
    if not cut_beams: raise ValueError("Thieu so lieu: y_cat khong cat qua dam nao")
    x_s1, x_s2, y_ngat = min(bx1, cut_beams[0][0]), max(bx2, cut_beams[-1][1]), -min(max(h_dam - h_san, mc(6.0)), mc(8.0))
    mu_x = [(xb1, xb2, min(cs, key=lambda mi: abs(float(mi["y"]) - y_cat))) for xb1, xb2 in cut_beams
            for cs in [[mi for mi in d["mu"] if str(mi["phuong"]).lower() == "x" and abs(float(mi["x"]) - (xb1 + xb2) * 0.5) <= (xb2 - xb1) * 0.6]] if cs]
    s_cos, s_ct, y_truc_c = _fmt_cos(d["cos"]), _thep_str(None, d["cau_tao"]["phi"], d["cau_tao"]["a"]), y_ngat - mc(14.5)
    _mo_hinh(b, "MẶT CẮT 1-1", tl_cat, giay_cat, min(x_s1 - mc(11.0), x_s1 - mc(rong(s_cos, 2.0) + 5.0)), x_s2 + mc(5.0), y_truc_c - mc(4.5), h_san + mc(19.5))
    for ten_t, xt in tx_s: b.truc((xt, y_truc_c), (xt, h_san + mc(3.0)), str(ten_t), dau="dau")
    b.net([(x_s1, h_san), (x_s2, h_san)], "manh"); x_cur = x_s1
    for xb1, xb2 in cut_beams:
        if xb1 > x_cur + 1.0: b.net([(x_cur, 0.0), (xb1, 0.0)], "manh")
        b.net([(xb1, 0.0), (xb1, y_ngat)], "manh"); b.net([(xb2, y_ngat), (xb2, 0.0)], "manh"); b.ngat((xb1, y_ngat), (xb2, y_ngat)); x_cur = xb2
    if x_s2 > x_cur + 1.0: b.net([(x_cur, 0.0), (x_s2, 0.0)], "manh")
    hk_s, d_dot_b, dots_bot = max(20.0, h_san - 2.0 * bv), max(float(dy_inf["phi"]), mc(0.8)), []
    b.net([(x_s1 + bv, bv + hk_s), (x_s1 + bv, bv), (x_s2 - bv, bv), (x_s2 - bv, bv + hk_s)], "thep")
    for i in range(len(cut_beams) - 1): dots_bot += _cham_buoc(b, cut_beams[i][1] + d_dot_b / 2.0 + 15.0, cut_beams[i + 1][0] - d_dot_b / 2.0 - 15.0, bv + d_dot_b / 2.0, dy_inf["a"], dy_inf["phi"], tl_cat)
    y_top_bar, d_dot_t, dots_ct, mu_boxes = h_san - bv, max(float(d["cau_tao"]["phi"]), mc(0.8)), [], []
    for xb1, xb2, mi in mu_x:
        d1, d2, a1, a2, v1, v2 = _mu_span(mi, bv)
        b.net([(a1, y_top_bar - hk_s), (a1, y_top_bar), (a2, y_top_bar), (a2, y_top_bar - hk_s)], "thep")
        if v1 > 0: b.dim([a1, xb1], (h_san, h_san + mc(8.0)), doc=False); dots_ct += _cham_buoc(b, a1 + d_dot_t / 2.0 + 15.0, xb1 - d_dot_t / 2.0, y_top_bar - d_dot_t / 2.0, d["cau_tao"]["a"], d["cau_tao"]["phi"], tl_cat)
        if v2 > 0: b.dim([xb2, a2], (h_san, h_san + mc(8.0)), doc=False); dots_ct += _cham_buoc(b, xb2 + d_dot_t / 2.0, a2 - d_dot_t / 2.0 - 15.0, y_top_bar - d_dot_t / 2.0, d["cau_tao"]["a"], d["cau_tao"]["phi"], tl_cat)
        s_m, ben_m = _thep_str(None, mi["phi"], mi["a"]), ("T" if v1 == 0 else "P")
        xp_m, wm_c = a1 + (a2 - a1) * (0.8 if ben_m == "T" else 0.2), mc(rong(_thep_str(None, mi["phi"], mi["a"]), 2.0) + 7.6)
        b.ghi_thep([(xp_m, y_top_bar)], (xp_m, h_san + mc(15.0)), mi["sh"], s_m, ben_m)
        mu_boxes.append((xp_m if ben_m == "P" else xp_m - wm_c, h_san + mc(13.0), xp_m + wm_c if ben_m == "P" else xp_m, h_san + mc(18.5)))
    if dots_ct:
        w_ct = mc(rong(s_ct, 2.0) + 7.6)
        gx_ct = next((cx for cx in (cut_beams[0][1] + float(mu_x[0][2]["vuon_2"]) + mc(3.0) if mu_x else x_s1 + mc(20.0), (x_s1 + x_s2) * 0.5, dots_ct[len(dots_ct) // 2][0])
                      if not any(_hop_trung((cx, h_san + mc(13.0), cx + w_ct, h_san + mc(18.5)), mbx, mc(1.0)) for mbx in mu_boxes)), (x_s1 + x_s2) * 0.5)
        b.ghi_thep([min(dots_ct, key=lambda q: abs(q[0] - gx_ct))], (gx_ct, h_san + mc(15.0)), d["cau_tao"]["sh"], s_ct, "P")
    span_0 = (cut_beams[0][1], cut_beams[1][0]) if len(cut_beams) >= 2 else (x_s1, x_s2)
    xm0 = (span_0[0] + span_0[1]) * 0.5
    b.ghi_thep([(xm0 - mc(10.0), bv)], (xm0 - mc(12.0), -mc(4.5)), dx_inf["sh"], s_dx, "T")
    b.ghi_thep(dots_bot[len(dots_bot) // 2:len(dots_bot) // 2 + 2] or [(xm0 + mc(8.0), bv + d_dot_b / 2.0)], (xm0 + mc(8.0), -mc(4.5)), dy_inf["sh"], s_dy, "P")
    b.cao_do(x_s1 - mc(3.0), h_san, s_cos, "T"); b.dim([0.0, h_san], (x_s1, x_s1 - mc(8.0)), doc=True)
    b.dim(_dedup_pts([x_s1] + [t[1] for t in tx_s] + [x_s2]), (y_ngat, y_ngat - mc(8.0)), doc=False)


# ---- VI DU MINH HOA 3 TO KC-07, KC-09, KC-10 (SO LIEU GIA DINH) ----
def vi_du_ag(b):
    """Them 3 to KC-07, KC-09, KC-10 voi so lieu GIA DINH vao BanVe b."""
    b.to("KC-07", "Chi tiết bể phốt 3 ngăn (GIẢ ĐỊNH)")
    be_phot(b, 25, [(20, 155, 138, 285), (140, 155, 260, 285), (20, 18, 168, 152), (170, 34, 268, 152), (270, 118, 350, 196), (269, 34, 350, 115)], {
        "dai": 1800, "rong": 2000, "lot": 100, "lot_ra": 100, "day": 150,          # GIA DINH
        "dam_bien": {"rong": 220, "cao": 250, "vat": 100, "so": 4, "phi": 14, "sh": "3", "dai": {"phi": 6, "a": 150, "sh": "4"}},
        "tuong": 220, "tuong_giua": 110, "x_giua": 850, "y_giua": 1000, "cao_tuong": 1400, "nap": 100, "bv": 25, "cos_tren": "-0.050", "cos_duoi": "-1.800",
        "thep_day_x": {"phi": 10, "a": 150, "sh": "1"}, "thep_day_y": {"phi": 10, "a": 150, "sh": "2"},
        "lo_thong": {"so": 2, "rong": 100, "cao": 150, "cach_day": 500, "cao_tren": 100}, "dan": {"cot": 2, "hang": 4, "vi_tri_tham": (1, 1), "tham": (300, 300, 340, 100)},
        "thep_dan_x": {"phi": 10, "a": 150, "sh": "5"}, "thep_dan_y": {"phi": 10, "a": 150, "sh": "6"},
    })
    b.hinh(None, 1, (262, 198, 350, 285), goc=(306, 241.5))
    b.ghi_chu(265, 276, ["- SỐ LIỆU BỂ PHỐT LÀ GIẢ ĐỊNH.", "- TẤM ĐAN BT B15, ĐÁ 1x2.", "- XÂY GẠCH ĐẶC VXM M75."], h=2.0)

    b.to("KC-09", "Chi tiết lanh tô BTCT (GIẢ ĐỊNH)")
    lanh_to(b, (20, 155, 180, 285), 25, (190, 165, 350, 285), 10, {
        "ten": "LT1", "sl": 4, "o_cua": 900, "gac": 250, "rong": 220, "cao": 200, "bv": 25, "cos_day": "+2.200",  # GIA DINH
        "tren": {"so": 2, "phi": 12, "sh": "1"}, "duoi": {"so": 3, "phi": 14, "sh": "2"}, "dai": {"phi": 6, "a": 150, "sh": "3"},
    })
    b.hinh(None, 1, (20, 35, 168, 145), goc=(94, 90))
    b.ghi_chu(24, 136, ["1. MỌI SỐ LIỆU LANH TÔ LÀ GIẢ ĐỊNH.", "2. BT B20, BẢO VỆ 25 MM.", "3. ĐAI ĐẦU CÁCH MÉP 50 MM."], h=2.0)

    b.to("KC-10", "Mặt bằng và chi tiết thép sàn (GIẢ ĐỊNH)")
    thep_san(b, (20, 15, 145, 219), 50, (20, 221, 350, 285), 20, {
        "truc_x": [("1", 0), ("2", 4000)], "truc_y": [("A", 0), ("B", 4000), ("C", 8000)], "bien": (-110, -110, 4110, 8110),
        "cot": [(x - 110, y - 110, x + 110, y + 110) for x in (0, 4000) for y in (0, 4000, 8000)],
        "dam": [(-110, y - 110, 4110, y + 110) for y in (0, 4000, 8000)] + [(x - 110, -110, x + 110, 8110) for x in (0, 4000)],
        "o_san": [(110, 110, 3890, 3890, "S1"), (110, 4110, 3890, 7890, "S2")], "h_san": 120, "h_dam": 400, "bv": 15, "cos": "+3.600",  # GIA DINH
        "duoi_x": {"phi": 8, "a": 150, "sh": "1"}, "duoi_y": {"phi": 8, "a": 150, "sh": "2"}, "cau_tao": {"phi": 6, "a": 200, "sh": "4"},
        "mu": [{"phuong": "x", "x": 0, "y": 2400, "b_dam": 220, "vuon_1": 0, "vuon_2": 800, "phi": 8, "a": 150, "sh": "3"},
               {"phuong": "x", "x": 4000, "y": 2400, "b_dam": 220, "vuon_1": 800, "vuon_2": 0, "phi": 8, "a": 150, "sh": "3"},
               {"phuong": "y", "x": 2400, "y": 4000, "b_dam": 220, "vuon_1": 800, "vuon_2": 800, "phi": 8, "a": 150, "sh": "3"}],
        "y_cat": 2400,
    })
    b.hinh(None, 1, (152, 34, 350, 218), goc=(251, 126))
    b.ghi_chu(158, 206, ["1. MỌI SỐ LIỆU THÉP SÀN LÀ GIẢ ĐỊNH.", "2. SÀN DÀY 120, BT B20, BẢO VỆ 15 MM.", "3. THÉP MŨ VƯƠN TÍNH TỪ MÉP DẦM.", "4. THÉP CẤU TẠO ĐẶT DƯỚI THÉP MŨ."], h=2.0)
    return b



def _gd(so, phi, sh): return {"so": so, "phi": phi, "sh": sh}
def _ga(phi, a, sh, **k): return dict(phi=phi, a=a, sh=sh, **k)


def vi_du_bo_sung(b):
    """Them cac to ve thu KC-06, KC-08, KC-11 (+ KC-07, 09, 10) - MOI SO LIEU LA GIA DINH, khong dung cho cong trinh that."""
    b.to("KC-06", "Chi tiết hố thang máy (GIẢ ĐỊNH)")
    dg = dict(ten="GM", rong=330, cao=600, cos_dinh=-0.6, tren=_gd(3, 20, "9"), duoi=_gd(3, 20, "10"), dai=_ga(8, 150, "11"), gia=_gd(2, 12, "12"))
    ho_thang_may(b, (20, 60, 166, 285), (168, 60, 350, 285), 25, dict(long=(1800, 1700), vach=220, ban_ra=(250, 250, 250, 250), day_ban=700, lot=100, lot_ra=100, bv=50, cos_0=0.0, cos_day=-2.1,
        giang=dg, duoi_x=_ga(14, 150, "1"), duoi_y=_ga(14, 150, "2"), tren_x=_ga(14, 150, "3"), tren_y=_ga(14, 150, "4"), giua=_gd(1, 12, "5"), vach_dung=_ga(10, 150, "6"), vach_ngang=_ga(10, 150, "7"), c=_ga(6, 300, "8"),
        y_cat=1250, coc=[(1350, 1250, 400, "D400")], ngam_coc=100, neo_coc=dict(so_ve=4, bv=50, dai=400), cot=[(-220, -220, 0, 0), (1800, -220, 2020, 0), (-220, 1700, 0, 1920), (1800, 1700, 2020, 1920)],
        truc_x=[("3", -110), ("4", 1910)], truc_y=[("A", -110), ("B", 1810)]))
    b.hinh(None, 1, (20, 18, 165, 58), goc=(92, 38)); b.ghi_chu(24, 52, ["- MỌI SỐ LIỆU HỐ THANG MÁY LÀ GIẢ ĐỊNH.", "- KÍCH THƯỚC HỐ THEO HÃNG THANG MÁY."], 2.0)
    b.to("KC-08", "Chi tiết thang bộ (GIẢ ĐỊNH)")
    dm = lambda t: dict(ten=t, rong=220, cao=350, tren=_gd(2, 16, "6"), duoi=_gd(2, 18, "7"), dai=_ga(6, 150, "8"))
    doc, ng = _ga(10, 100, "1"), _ga(8, 200, "2"); cn = dict(dai=900, day=120, doc=_ga(10, 100, "4"), ngang=_ga(8, 200, "5"), dam=dm("DT3"))
    v1 = dict(ten="1", n_bac=10, b_bac=250, h_bac=165, day_ban=120, day_san=120, bv=20, cos_duoi=0.0, cos_tren=1.65, doc=doc, ngang=ng, dam_duoi=dm("DT1"), dam_tren=dm("DT2"), mu=_ga(10, 150, "3", vuon=700), chieu_nghi=cn)
    thang_bo(b, (20, 118, 240, 285), 25, v1)
    mb_thang(b, (20, 15, 172, 116), 50, dict(n_bac=10, b_bac=250, rong_ve=1000, ho=100, dam_duoi=dm("DT1"), dam_tren=dm("DT2"), dai_cn=900, dam_cn=dm("DT3"), bv=20, doc=doc, ngang=ng))
    mat_cat_dam(b, 20, (242, 190, 350, 285), dict(ten="DẦM THANG DT1, DT2, DT3", rong=220, cao=350, h_san=120, cos="XEM MẶT CẮT", bv=25, tren=_gd(2, 16, "6"), duoi=_gd(2, 18, "7"), dai=_ga(6, 150, "8")))
    b.hinh(None, 1, (242, 118, 350, 188), goc=(296, 153)); b.ghi_chu(246, 180, ["- MỌI SỐ LIỆU THANG LÀ GIẢ ĐỊNH.", "- CÁCH VẼ LÀ ĐỀ XUẤT, BẢN MẪU KHÔNG CÓ."], 2.0)
    b.to("KC-11", "Dầm có thép gia cường gối (GIẢ ĐỊNH)")
    dam_goi(b, (20, 145, 350, 285), 25, [(20, 35, 130, 143), (132, 35, 242, 143)], 20, dict(ten="D2", rong=220, cao=400, h_san=120, cos="+3.600", bv=25, truc=[("A", 0), ("B", 3400), ("C", 6800)], goi=[220, 220, 220],
        tren=_gd(2, 18, "1"), duoi=_gd(3, 18, "2"), dai=_ga(8, 200, "3"), dai_goi=_ga(8, 100, "4", doan=800), goi_cat=1,
        gia_cuong=[dict(goi=0, trai=0, phai=800, so=2, phi=16, sh="5"), dict(goi=1, trai=800, phai=800, so=2, phi=18, sh="6"), dict(goi=2, trai=800, phai=0, so=2, phi=16, sh="5")]))
    b.hinh(None, 1, (244, 60, 350, 143), goc=(297, 101)); b.ghi_chu(248, 135, ["- MỌI SỐ LIỆU DẦM LÀ GIẢ ĐỊNH.", "- CÁCH VẼ LÀ ĐỀ XUẤT, BẢN MẪU CHỈ CÓ", "  THÉP LỚP 2 Ở DẦM VỊ TRÍ CON SƠN."], 2.0)
    vi_du_ag(b); b.to_.sort(key=lambda t: t["so"])
    return b
