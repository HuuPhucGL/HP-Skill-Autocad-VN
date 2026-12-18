# -*- coding: utf-8 -*-
"""HINH_KET_CAU.PY - Cac ham ve tung loai hinh ket cau BTCT su dung lop BanVe (khung_ve.py).
Ghi chu: khong dung thu vien ngoai, don vi mm 1:1, moi thong so thieu se bao ValueError.
"""
import math
import os
import sys

# Them thu muc scripts vao sys.path de import khung_ve khi chay doc lap
_SCRIPTS_DIR = r"C:\Users\ADMIN\.claude\skills\skill-hp-ket-cau-xd\scripts"
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from khung_ve import BanVe, VUNG, rong


# ==============================================================================
# CAC HAM HO TRO NOI BO
# ==============================================================================

def _req(d, keys, nhom=""):
    """Kiem tra cac khoa bat buoc trong dict d; thieu hoac None thi bao loi."""
    if not isinstance(d, dict):
        raise ValueError("Thieu so lieu: %s phai la dict" % (nhom or "du lieu"))
    for k in keys:
        if k not in d or d[k] is None:
            ten = "%s.%s" % (nhom, k) if nhom else k
            raise ValueError("Thieu so lieu: %s" % ten)


def _req_thep(d, keys, nhom):
    """Kiem tra dict thong so cot thep/dai."""
    _req(d, keys, nhom)
    return d


def _fmt_cos(v):
    """Dinh dang cao do (m): so 0 -> '±0.000', so khac -> '+/-x.xxx', chuoi giu nguyen."""
    if isinstance(v, str):
        return v.strip()
    val = float(v)
    if abs(val) < 1e-6:
        return "±0.000"
    return "%+.3f" % val


def _cos_m(v):
    """Chuyen cao do sang so thuc (m) neu co the; tra ve None neu la chuoi mo ta."""
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace("±", "").replace("+", "")
    try:
        return float(s)
    except ValueError:
        return None


def _thep_str(so, phi, a=None):
    """Dinh dang chu ghi thep dang '3Ø22' hoac 'Ø8a150'."""
    if a is not None:
        return "Ø%ga%g" % (phi, a)
    return "%dØ%g" % (so, phi)


def _sap_xep_y(items, min_step):
    """Dan deu toa do Y tu tren xuong duoi de cac chu thich khong chong len nhau.
    items: [(y_mong_muon, payload)] -> tra ve [(y_da_chinh, payload)] giu dung thu tu.
    """
    if not items:
        return []
    sx = sorted(enumerate(items), key=lambda t: -t[1][0])
    out = [None] * len(items)
    prev_y = None
    for idx, (y_des, payload) in sx:
        y_cur = y_des if prev_y is None else min(y_des, prev_y - min_step)
        out[idx] = (y_cur, payload)
        prev_y = y_cur
    return out


def _hop_trung(a, b, pad=0.0):
    """Kiem tra 2 hinh chu nhat (x1,y1,x2,y2) co chong nhau khong."""
    return (a[0] - pad < b[2] and b[0] < a[2] + pad and
            a[1] - pad < b[3] and b[1] < a[3] + pad)


def _chu_box(x, y, s, h, can, tl):
    """Tinh hop bao cua chu nam ngang trong toa do Model."""
    w = rong(s, h) * tl
    k = h * tl / 2.0
    if can == "T":
        x0 = x
    elif can == "P":
        x0 = x - w
    else:
        x0 = x - w / 2.0
    return (x0, y - k, x0 + w, y + k)


def _mo_hinh(b, ten, tl, giay, xmin, xmax, ymin, ymax):
    """Tinh tam khung nhin goc=(gx,gy) va goi b.hinh sao cho toan bo hinh nam gon trong giay."""
    if not (isinstance(giay, (tuple, list)) and len(giay) == 4):
        raise ValueError("Thieu so lieu: giay phai la (x1, y1, x2, y2)")
    bot_res = 12.5 * tl if ten else 2.0 * tl
    gx = (xmin + xmax) / 2.0
    gy = (ymin + ymax) / 2.0 - bot_res / 2.0
    b.hinh(ten, tl, giay, goc=(gx, gy))
    return gx, gy


def _dedup_pts(pts, tol=1.0):
    """Sap xep tang dan va loai bo toa do trung/qua sat nhau de dim sach."""
    s = sorted(pts)
    res = []
    for p in s:
        if not res or p - res[-1] >= tol:
            res.append(p)
    return res


def _ve_moc_dai(b, x1, y1, x2, y2, tl):
    """Ve dai kin va 2 rau moc 135 do o goc tren phai dai."""
    b.cn(x1, y1, x2, y2, "dai")
    d = min(b.mm(1.8), max(x2 - x1, y2 - y1) * 0.25)
    b.net([(x2, y2 - d * 0.25), (x2 - d, y2 - d)], "dai")
    b.net([(x2 - d * 0.25, y2), (x2 - d, y2 - d)], "dai")


def _ve_coc_mb(b, cx, cy, D, tl):
    """Ve ky hieu coc tren mat bang: vong tron, dau tam vuot 1.5 mm giay, to SOLID 2 goc doi nhau."""
    r = D / 2.0
    m = lambda v: v * tl
    b.tron(cx, cy, r, "btong")
    ext = m(1.5)
    b.net([(cx - r - ext, cy), (cx + r + ext, cy)], "manh")
    b.net([(cx, cy - r - ext), (cx, cy + r + ext)], "manh")
    # To SOLID goc phan tu I (0..pi/2) va III (pi..3*pi/2)
    n_arc = 16
    for goc0 in (0.0, math.pi):
        pts = [(cx, cy)]
        for i in range(n_arc + 1):
            ang = goc0 + (math.pi / 2.0) * i / n_arc
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        b.to_mau(pts, "SOLID")


def _ve_lot_vong(b, x1, y1, x2, y2, ox1, oy1, ox2, oy2):
    """Ve lop be tong lot vien ngoai (giua hop trong va hop ngoai) hatch AR-CONC."""
    if ox1 < x1 - 0.5:
        b.to_mau([(ox1, oy1), (x1, oy1), (x1, oy2), (ox1, oy2)], "AR-CONC", 0.02)
    if x2 < ox2 - 0.5:
        b.to_mau([(x2, oy1), (ox2, oy1), (ox2, oy2), (x2, oy2)], "AR-CONC", 0.02)
    if oy1 < y1 - 0.5:
        b.to_mau([(x1, oy1), (x2, oy1), (x2, y1), (x1, y1)], "AR-CONC", 0.02)
    if y2 < oy2 - 0.5:
        b.to_mau([(x1, y2), (x2, y2), (x2, oy2), (x1, oy2)], "AR-CONC", 0.02)
    b.cn(ox1, oy1, ox2, oy2, "manh")


# ==============================================================================
# 1. MAT BANG KET CAU CHUNG
# ==============================================================================

def _canh_hop(b, r, khac, lop="btong"):
    """Ve 4 canh hinh chu nhat r, bo phan nam trong cac hinh 'khac' (dai, giang, dam giao nhau thanh 1 duong bao nhu ban mau)."""
    x1, y1, x2, y2 = r; e = 0.5
    for ngang, c, a1, a2 in ((True, y1, x1, x2), (True, y2, x1, x2), (False, x1, y1, y2), (False, x2, y1, y2)):
        ds = [(a1, a2)]
        for q in khac:
            p1, p2, t1, t2 = (q[0], q[2], q[1], q[3]) if ngang else (q[1], q[3], q[0], q[2])
            if not (t1 + e < c < t2 - e):
                continue
            moi = []
            for u1, u2 in ds:
                if p1 > u1 + e: moi.append((u1, min(u2, p1)))
                if p2 < u2 - e: moi.append((max(u1, p2), u2))
                if p2 <= u1 or p1 >= u2: moi = [z for z in moi if z != (u1, min(u2, p1)) and z != (max(u1, p2), u2)] + [(u1, u2)]
            ds = [z for z in moi if z[1] - z[0] > e]
        for u1, u2 in ds:
            b.net([(u1, c), (u2, c)] if ngang else [(c, u1), (c, u2)], lop)


def mat_bang(b, ten, tl, giay, d):
    """Ve mat bang ket cau chung (mong, dam san, cot...).
    d: truc_x=[(ten,x)], truc_y=[(ten,y)], bien=(x1,y1,x2,y2), cot=[(x1,y1,x2,y2)],
       tuy chon: dai, giang/dam, coc, o_trong, ha_cos, san, dim_tren, dim_phai.
    """
    _req(d, ["truc_x", "truc_y", "bien", "cot"], "mat_bang")
    if not d["truc_x"] or not d["truc_y"]:
        raise ValueError("Thieu so lieu: truc_x va truc_y khong duoc rong")
    if len(d["bien"]) != 4:
        raise ValueError("Thieu so lieu: bien phai gom (x1, y1, x2, y2)")

    m = lambda v: v * tl
    truc_x = sorted(d["truc_x"], key=lambda item: item[1])
    truc_y = sorted(d["truc_y"], key=lambda item: item[1])

    bx1, by1, bx2, by2 = d["bien"]
    bx1, bx2 = min(bx1, bx2), max(bx1, bx2)
    by1, by2 = min(by1, by2), max(by1, by2)

    dai = d.get("dai") or []
    giang = list(d.get("giang") or []) + list(d.get("dam") or [])
    coc = d.get("coc") or []
    o_trong = d.get("o_trong") or []
    ha_cos = d.get("ha_cos") or []
    dim_tren = _dedup_pts(d.get("dim_tren") or [])
    dim_phai = _dedup_pts(d.get("dim_phai") or [])

    san_raw = d.get("san")
    san_list = []
    if san_raw is not None:
        if (isinstance(san_raw, (tuple, list)) and len(san_raw) == 4 and
                isinstance(san_raw[0], (int, float))):
            san_list = [san_raw]
        else:
            san_list = list(san_raw)

    # Tinh hop bao hinh hoc thuc te (bien + dai + cot + giang + truc)
    xs = [bx1, bx2] + [t[1] for t in truc_x]
    ys = [by1, by2] + [t[1] for t in truc_y]
    for it in list(d["cot"]) + list(dai) + list(giang):
        xs.extend([it[0], it[2]])
        ys.extend([it[1], it[3]])
    for c in coc:
        xs.extend([c[0] - c[2] / 2.0, c[0] + c[2] / 2.0])
        ys.extend([c[1] - c[2] / 2.0, c[1] + c[2] / 2.0])

    gx1, gx2 = min(xs), max(xs)
    gy1, gy2 = min(ys), max(ys)

    # Chuan bi chuoi dim duoi va trai (truc + tong)
    pts_x_truc = _dedup_pts([gx1] + [t[1] for t in truc_x] + [gx2])
    pts_y_truc = _dedup_pts([gy1] + [t[1] for t in truc_y] + [gy2])

    has_x_chain = len(pts_x_truc) >= 2
    has_x_tot = len(pts_x_truc) >= 3
    has_y_chain = len(pts_y_truc) >= 2
    has_y_tot = len(pts_y_truc) >= 3

    y_dim_duoi1 = gy1 - m(8)
    y_dim_duoi2 = gy1 - m(15)
    y_truc_bot = gy1 - (m(20) if has_x_tot else (m(13) if has_x_chain else m(5)))
    y_truc_top = gy2 + m(3)

    x_dim_trai1 = gx1 - m(8)
    x_dim_trai2 = gx1 - m(15)
    x_truc_left = gx1 - (m(20) if has_y_tot else (m(13) if has_y_chain else m(5)))
    x_truc_right = gx2 + m(3)

    # Tinh khung bao tat ca doi tuong + dim + chu + vong truc
    xmin = min(gx1, x_truc_left - m(8.5))
    xmax = max(gx2, x_truc_right)
    ymin = min(gy1, y_truc_bot - m(8.5))
    ymax = max(gy2, y_truc_top)

    if len(dim_tren) >= 2:
        ymax = max(ymax, gy2 + m(12.5))
    if len(dim_phai) >= 2:
        xmax = max(xmax, gx2 + m(10.5))

    y_san_base = gy2 + (m(17.5) if len(dim_tren) >= 2 else m(9.0))
    for i_s, sn in enumerate(san_list):
        sx, sy, sr, lines = sn
        w_max = max((rong(ln, 2.0) for ln in lines), default=0.0) * tl
        y_top_s = y_san_base + i_s * m(9.0)
        xmax = max(xmax, sx + w_max + m(3.5))
        ymax = max(ymax, y_top_s + m(6.8))

    # Du tru cho nhan dai / giang sat mep ngoai
    xmin -= m(3.0)
    xmax += m(5.0)

    _mo_hinh(b, ten, tl, giay, xmin, xmax, ymin, ymax)

    # 1. Duong truc va vong truc (duoi va trai)
    for ten_t, xt in truc_x:
        b.truc((xt, y_truc_bot), (xt, y_truc_top), str(ten_t), dau="dau")
    for ten_t, yt in truc_y:
        b.truc((x_truc_left, yt), (x_truc_right, yt), str(ten_t), dau="dau")

    # 2. Bien san / mong
    b.cn(bx1, by1, bx2, by2, "khuat")
    hop = [(min(i[0], i[2]), min(i[1], i[3]), max(i[0], i[2]), max(i[1], i[3])) for i in list(dai) + giang]

    # 3. Ha cos san (ANSI31 tl 0.5)
    for hx1, hy1, hx2, hy2 in ha_cos:
        hx1, hx2 = min(hx1, hx2), max(hx1, hx2)
        hy1, hy2 = min(hy1, hy2), max(hy1, hy2)
        b.to_mau([(hx1, hy1), (hx2, hy1), (hx2, hy2), (hx1, hy2)], "ANSI31", 0.5, vien="manh")

    # 4. O trong (2 duong cheo)
    for ox1, oy1, ox2, oy2 in o_trong:
        b.cn(ox1, oy1, ox2, oy2, "btong")
        b.net([(ox1, oy1), (ox2, oy2)], "manh")
        b.net([(ox1, oy2), (ox2, oy1)], "manh")

    # 5. Dai mong
    placed_boxes = []
    for item in dai:
        dx1, dy1, dx2, dy2 = item[:4]
        ten_d = item[4] if len(item) > 4 else ""
        dx1, dx2 = min(dx1, dx2), max(dx1, dx2)
        dy1, dy2 = min(dy1, dy2), max(dy1, dy2)
        _canh_hop(b, (dx1, dy1, dx2, dy2), [q for q in hop if q != (dx1, dy1, dx2, dy2)])
        if ten_d:
            # Thu dat ten dai o goc tren phai / duoi phai sao cho khong de chu khac
            cands = [
                (dx2 + m(1.2), dy2 - m(1.5), "T"),
                (dx2 + m(1.2), dy1 + m(1.5), "T"),
                (dx1 - m(1.2), dy2 - m(1.5), "P"),
                ((dx1 + dx2) / 2.0, dy2 + m(1.5), "G"),
            ]
            chosen = cands[0]
            for cx_t, cy_t, can_t in cands:
                box = _chu_box(cx_t, cy_t, ten_d, 2.0, can_t, tl)
                if not any(_hop_trung(box, pb, m(0.5)) for pb in placed_boxes):
                    chosen = (cx_t, cy_t, can_t)
                    break
            b.chu(chosen[0], chosen[1], ten_d, 2.0, chosen[2])
            placed_boxes.append(_chu_box(chosen[0], chosen[1], ten_d, 2.0, chosen[2], tl))

    # 6. Giang / Dam (ve 2 canh dai, ten dat doc theo dam)
    for item in giang:
        x1, y1, x2, y2 = item[:4]
        ten_g = item[4] if len(item) > 4 else ""
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)
        vat = [q for q in hop if q != (x1, y1, x2, y2)]      # cau kien khac: ten dam phai tranh
        _canh_hop(b, (x1, y1, x2, y2), vat)
        if (x2 - x1) >= (y2 - y1):
            if ten_g:
                xm = (x1 + x2) / 2.0
                cands = [
                    (xm, y1 - m(1.8), "G"),
                ] + [(x1 + (x2 - x1) * k, yy, "G") for yy in (y1 - m(1.8), y2 + m(1.8)) for k in (0.5, 0.35, 0.65, 0.25, 0.75, 0.15, 0.85)] + [
                ]
                chosen = cands[0]
                for cx_t, cy_t, can_t in cands:
                    box = _chu_box(cx_t, cy_t, ten_g, 2.0, can_t, tl)
                    if not any(_hop_trung(box, pb, m(0.4)) for pb in placed_boxes + vat):
                        chosen = (cx_t, cy_t, can_t)
                        break
                b.chu(chosen[0], chosen[1], ten_g, 2.0, chosen[2])
                placed_boxes.append(_chu_box(chosen[0], chosen[1], ten_g, 2.0, chosen[2], tl))
        else:
            if ten_g:
                # Dam dung xoay 90 do, dat canh dam, tranh cau kien khac va chu da dat
                nua = m(rong(ten_g, 2.0)) / 2.0
                chon = None
                vat = vat + [(x1 - m(5), yt - 1, x2 + m(5), yt + 1) for _, yt in truc_y]      # khong de ten len duong truc
                for k in (0.5, 0.35, 0.65, 0.25, 0.75, 0.15, 0.85):
                    for xx in (x1 - m(1.8), x2 + m(1.8)):
                        yy = y1 + (y2 - y1) * k
                        box = (xx - m(1.1), yy - nua, xx + m(1.1), yy + nua)
                        if chon is None and not any(_hop_trung(box, pb, m(0.4)) for pb in placed_boxes + vat):
                            chon = (xx, yy, box)
                if chon is None:
                    chon = (x1 - m(1.8), (y1 + y2) / 2.0, (x1 - m(2.9), (y1 + y2) / 2.0 - nua, x1 - m(0.7), (y1 + y2) / 2.0 + nua))
                b.chu(chon[0], chon[1], ten_g, 2.0, "G", goc=90)
                placed_boxes.append(chon[2])

    # 7. Coc (tron chia 4, SOLID 2 goc doi nhau, dau tam vuot 1.5 mm giay)
    for item in coc:
        cx, cy, D = item[:3]
        ten_c = item[3] if len(item) > 3 else ""
        _ve_coc_mb(b, cx, cy, D, tl)
        if ten_c:
            r = D / 2.0
            cands = [
                (cx + r + m(1.5), cy + r + m(1.0), "T"),
                (cx + r + m(1.5), cy - r - m(1.0), "T"),
                (cx - r - m(1.5), cy + r + m(1.0), "P"),
            ]
            chosen = cands[0]
            for cx_t, cy_t, can_t in cands:
                box = _chu_box(cx_t, cy_t, ten_c, 2.0, can_t, tl)
                if not any(_hop_trung(box, pb, m(0.4)) for pb in placed_boxes):
                    chosen = (cx_t, cy_t, can_t)
                    break
            b.chu(chosen[0], chosen[1], ten_c, 2.0, chosen[2])
            placed_boxes.append(_chu_box(chosen[0], chosen[1], ten_c, 2.0, chosen[2], tl))

    # 8. Cot to SOLID
    for cx1, cy1, cx2, cy2 in d["cot"]:
        b.to_mau([(cx1, cy1), (cx2, cy1), (cx2, cy2), (cx1, cy2)], "SOLID", vien="btong")

    # 9. Ky hieu san (vong tron luoi thep 2 phuong + duong dan len tren ra ngoai mat bang)
    for i_s, sn in enumerate(san_list):
        sx, sy, sr, lines = sn
        b.tron(sx, sy, sr, "manh")
        # Luoi thep 2 phuong cat gon trong vong tron ban kinh sr
        for frac in (-0.55, -0.18, 0.18, 0.55):
            off = frac * sr
            chord = math.sqrt(max(0.0, sr * sr - off * off))
            if chord > 1:
                b.net([(sx + off, sy - chord), (sx + off, sy + chord)], "thep")
                b.net([(sx - chord, sy + off), (sx + chord, sy + off)], "thep")
        y_top_s = y_san_base + i_s * m(9.0)
        w_max = max((rong(ln, 2.0) for ln in lines), default=10.0) * tl
        b.net([(sx, sy + sr), (sx, y_top_s), (sx + w_max + m(3.0), y_top_s)], "manh")
        for idx_l, ln in enumerate(reversed(list(lines))):
            b.chu(sx + m(1.5), y_top_s + m(1.6 + idx_l * 3.6), ln, 2.0, "T")

    # 10. Dim duoi va trai (truc + tong), tren va phai (chi tiet)
    if has_x_chain:
        b.dim(pts_x_truc, (gy1, y_dim_duoi1), doc=False)
    if has_x_tot:
        b.dim([pts_x_truc[0], pts_x_truc[-1]], (gy1, y_dim_duoi2), doc=False)
    if has_y_chain:
        b.dim(pts_y_truc, (gx1, x_dim_trai1), doc=True)
    if has_y_tot:
        b.dim([pts_y_truc[0], pts_y_truc[-1]], (gx1, x_dim_trai2), doc=True)
    if len(dim_tren) >= 2:
        b.dim(dim_tren, (gy2, gy2 + m(8)), doc=False)
    if len(dim_phai) >= 2:
        b.dim(dim_phai, (gx2, gx2 + m(8)), doc=True)


# ==============================================================================
# 2. DAI MONG (4 HINH TRONG 4 KHUNG)
# ==============================================================================

def _chuan_hoa_toa_do_dai(A, B, coc, cot):
    """Dua toa do coc va cot ve he quy chieu tam dai (0,0), ho tro ca he [0..A, 0..B]."""
    cx1, cy1, cx2, cy2 = cot
    cx1, cx2 = min(cx1, cx2), max(cx1, cx2)
    cy1, cy2 = min(cy1, cy2), max(cy1, cy2)
    co_am = (cx1 < -1.0 or cy1 < -1.0 or
             any(x - D / 2.0 < -1.0 or y - D / 2.0 < -1.0 for x, y, D in coc))
    vuot_nua = (cx2 > A / 2.0 + 1.0 or cy2 > B / 2.0 + 1.0 or
                any(x + D / 2.0 > A / 2.0 + 1.0 or y + D / 2.0 > B / 2.0 + 1.0 for x, y, D in coc))
    if not co_am and vuot_nua:
        coc = [(x - A / 2.0, y - B / 2.0, D) for x, y, D in coc]
        cot = (cx1 - A / 2.0, cy1 - B / 2.0, cx2 - A / 2.0, cy2 - B / 2.0)
    else:
        cot = (cx1, cy1, cx2, cy2)
    return coc, cot


def _cat_duong_luon(A, B, lot_ra):
    """Tao duong cong luon nhieu diem cat goc phai duoi dai (don dieu tang theo ca X va Y)."""
    x0, y0 = -0.25 * A, -B / 2.0 - 0.35 * lot_ra
    x1, y1 = A / 2.0 + 0.35 * lot_ra, 0.25 * B
    xc, yc = -0.06 * A, 0.06 * B
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    amp = 0.012 * min(A, B)
    pts = []
    n_pt = 48
    for i in range(n_pt + 1):
        t = i / float(n_pt)
        bx = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * xc + t ** 2 * x1
        by = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * yc + t ** 2 * y1
        w = amp * math.sin(4.0 * math.pi * t)
        pts.append((bx + nx * w, by + ny * w))
    return pts


def _giao_x_tai_y(pts, y):
    """Tim giao diem X cua duong gap khuc pts tai cao do y."""
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if (y1 <= y <= y2) or (y2 <= y <= y1):
            if abs(y2 - y1) < 1e-9:
                return (x1 + x2) / 2.0
            return x1 + (y - y1) * (x2 - x1) / (y2 - y1)
    return None


def _giao_y_tai_x(pts, x):
    """Tim giao diem Y cua duong gap khuc pts tai hoanh do x."""
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if (x1 <= x <= x2) or (x2 <= x <= x1):
            if abs(x2 - x1) < 1e-9:
                return (y1 + y2) / 2.0
            return y1 + (x - x1) * (y2 - y1) / (x2 - x1)
    return None


def _ve_mb_dai(b, ten_hinh, tl, giay, d, ve_thep):
    """Ve MB kich thuoc hoac MB bo tri thep dai mong."""
    m = lambda v: v * tl
    A, B = float(d["A"]), float(d["B"])
    lot_ra = float(d["lot_ra"])
    bv = float(d["bv"])
    coc, cot = _chuan_hoa_toa_do_dai(A, B, d["coc"], d["cot"])
    cx1, cy1, cx2, cy2 = cot

    ox1, oy1 = -A / 2.0 - lot_ra, -B / 2.0 - lot_ra
    ox2, oy2 = A / 2.0 + lot_ra, B / 2.0 + lot_ra

    xmin = ox1 - m(19.0)
    xmax = ox2 + m(17.5)
    ymin = oy1 - m(17.5)
    ymax = oy2 + m(19.5)

    if ve_thep:
        tx = d["thep_duoi_x"]
        ty = d["thep_duoi_y"]
        sx = _thep_str(None, tx["phi"], tx["a"])
        sy = _thep_str(None, ty["phi"], ty["a"])
        w_max = max(rong(sx, 2.0), rong(sy, 2.0))
        gay_x = ox2 + m(17.5)
        xmax = max(xmax, gay_x + m(w_max + 8.5))

    _mo_hinh(b, ten_hinh, tl, giay, xmin, xmax, ymin, ymax)

    # Lot hatch AR-CONC vien ngoai + canh dai btong
    _ve_lot_vong(b, -A / 2.0, -B / 2.0, A / 2.0, B / 2.0, ox1, oy1, ox2, oy2)
    b.cn(-A / 2.0, -B / 2.0, A / 2.0, B / 2.0, "btong")

    # Coc (vong tron + tim)
    for px, py, pD in coc:
        b.tron(px, py, pD / 2.0, "btong")
        ext = m(1.5)
        b.net([(px - pD / 2.0 - ext, py), (px + pD / 2.0 + ext, py)], "manh")
        b.net([(px, py - pD / 2.0 - ext), (px, py + pD / 2.0 + ext)], "manh")

    # Co cot to SOLID
    b.to_mau([(cx1, cy1), (cx2, cy1), (cx2, cy2), (cx1, cy2)], "SOLID", vien="btong")

    # Luoi thep goc phai duoi (neu la MB bo tri thep)
    if ve_thep:
        pts_luon = _cat_duong_luon(A, B, lot_ra)
        b.net(pts_luon, "manh")
        chia = lambda L, a: L / max(1, math.ceil(L / float(a) - 0.05))    # buoc thuc <= buoc ghi
        ax = chia(B - 2 * bv, d["thep_duoi_x"]["a"])
        ay = chia(A - 2 * bv, d["thep_duoi_y"]["a"])
        y_top_luon, y_bot_luon = pts_luon[-1][1], pts_luon[0][1]
        x_left_luon, x_right_luon = pts_luon[0][0], pts_luon[-1][0]

        # Thanh phuong X (nam ngang, buoc ax theo phuong Y)
        bars_x = []
        yy = -B / 2.0 + bv
        while yy <= B / 2.0 - bv + 0.5:
            if yy <= y_top_luon:
                xh = _giao_x_tai_y(pts_luon, yy)
                xs = -A / 2.0 + bv if xh is None else max(-A / 2.0 + bv, xh)
                xe = A / 2.0 - bv
                if xe - xs > 5.0:
                    b.net([(xs, yy), (xe, yy)], "thep")
                    bars_x.append((xs, xe, yy))
            yy += ax

        # Thanh phuong Y (thang dung, buoc ay theo phuong X)
        bars_y = []
        xx = A / 2.0 - bv
        while xx >= -A / 2.0 + bv - 0.5:
            if xx >= x_left_luon:
                yh = _giao_y_tai_x(pts_luon, xx)
                ye = B / 2.0 - bv if yh is None else min(B / 2.0 - bv, yh)
                ys = -B / 2.0 + bv
                if ye - ys > 5.0:
                    b.net([(xx, ys), (xx, ye)], "thep")
                    bars_y.append((xx, ys, ye))
            xx -= ay

        # 2 chu thich thep 2 phuong dat ben phai (ngoai dim phai)
        gay_x = ox2 + m(17.5)
        tx = d["thep_duoi_x"]
        ty = d["thep_duoi_y"]
        pts_pick_x = [(0.5 * (xs + xe) + 0.15 * (xe - xs), yy) for xs, xe, yy in bars_x[1:3]] or [(A / 4.0, -B / 2.0 + bv)]
        pts_pick_y = [(xx, ys + 0.25 * (ye - ys)) for xx, ys, ye in bars_y[1:3]] or [(A / 2.0 - bv - ay, -B / 4.0)]
        y_c1 = max(-B / 2.0 + B * 0.28, -B / 2.0 + m(8.0))
        y_c2 = min(-B / 2.0 + B * 0.08, y_c1 - m(7.0))
        b.ghi_thep(pts_pick_x, (gay_x, y_c1), tx["sh"], _thep_str(None, tx["phi"], tx["a"]), "P")
        b.ghi_thep(pts_pick_y, (gay_x, y_c2), ty["sh"], _thep_str(None, ty["phi"], ty["a"]), "P")

    # Ky hieu mat cat 1-1 ngang va 2-2 doc (nam gon trong khoang ho 8mm truoc dim)
    y_cat1 = max(-B / 2.0 + m(2.0), min(B / 2.0 - m(2.0), (cy1 + cy2) / 2.0))
    x_cat2 = max(-A / 2.0 + m(2.0), min(A / 2.0 - m(2.0), (cx1 + cx2) / 2.0))
    b.ky_hieu_cat((ox1 - m(1.5), y_cat1), (ox2 + m(1.5), y_cat1), "1", (0, 1))
    b.ky_hieu_cat((x_cat2, oy1 - m(1.5)), (x_cat2, oy2 + m(1.5)), "2", (-1, 0))

    # Dim 4 phia: tren & trai cho cot, duoi & phai cho coc + tong
    pts_tren = _dedup_pts([ox1, -A / 2.0, cx1, cx2, A / 2.0, ox2], tol=max(1.0, m(1.5)))
    pts_trai = _dedup_pts([oy1, -B / 2.0, cy1, cy2, B / 2.0, oy2], tol=max(1.0, m(1.5)))
    pts_duoi = _dedup_pts([ox1, -A / 2.0] + [px for px, _, _ in coc] + [A / 2.0, ox2], tol=max(1.0, m(1.5)))
    pts_phai = _dedup_pts([oy1, -B / 2.0] + [py for _, py, _ in coc] + [B / 2.0, oy2], tol=max(1.0, m(1.5)))

    b.dim(pts_tren, (oy2, oy2 + m(8)), doc=False)
    b.dim([-A / 2.0, A / 2.0], (oy2, oy2 + m(15)), doc=False)

    b.dim(pts_duoi, (oy1, oy1 - m(8)), doc=False)
    b.dim([ox1, ox2], (oy1, oy1 - m(15)), doc=False)

    b.dim(pts_trai, (ox1, ox1 - m(8)), doc=True)
    b.dim([-B / 2.0, B / 2.0], (ox1, ox1 - m(15)), doc=True)

    b.dim(pts_phai, (ox2, ox2 + m(8)), doc=True)
    b.dim([oy1, oy2], (ox2, ox2 + m(15)), doc=True)


def _ve_mc_dai(b, ten_hinh, tl, giay, d, phuong):
    """Ve mat cat 1-1 (phuong='x') hoac 2-2 (phuong='y') cua dai mong."""
    m = lambda v: v * tl
    A, B = float(d["A"]), float(d["B"])
    lot = float(d["lot"])
    lot_ra = float(d["lot_ra"])
    bv = float(d["bv"])
    ngam_coc = float(d["ngam_coc"])
    cos_dinh = float(d["cos_dinh"])
    cos_day = float(d["cos_day"])
    cos_0 = float(d["cos_0"])
    H_dai = round((cos_dinh - cos_day) * 1000.0)
    H_co = max(0.0, round((cos_0 - cos_dinh) * 1000.0))
    if H_dai <= 0:
        raise ValueError("Thieu so lieu: cos_dinh phai lon hon cos_day")

    coc, cot = _chuan_hoa_toa_do_dai(A, B, d["coc"], d["cot"])
    cx1, cy1, cx2, cy2 = cot

    if phuong == "x":
        W = A
        c1, c2 = cx1, cx2
        thep_duoi_main = d["thep_duoi_x"]
        thep_duoi_dot = d["thep_duoi_y"]
        thep_tren_main = d["thep_tren_x"]
        thep_tren_dot = d["thep_tren_y"]
        n_cot_bar = int(d["cot_doc"]["so_moi_mat_x"])
        coc_chieu = [(px, pD) for px, _, pD in coc]
    else:
        W = B
        c1, c2 = cy1, cy2
        thep_duoi_main = d["thep_duoi_y"]
        thep_duoi_dot = d["thep_duoi_x"]
        thep_tren_main = d["thep_tren_y"]
        thep_tren_dot = d["thep_tren_x"]
        n_cot_bar = int(d["cot_doc"]["so_moi_mat_y"])
        coc_chieu = [(py, pD) for _, py, pD in coc]

    # Loai bo hinh chieu coc trung toa do
    coc_uniq = []
    for pc, pD in sorted(coc_chieu):
        if not coc_uniq or abs(pc - coc_uniq[-1][0]) > 2.0:
            coc_uniq.append((pc, pD))

    cot_doc = d["cot_doc"]
    dai_cot = d["dai_cot"]
    thep_giua = d["thep_giua"]

    y_pile_bot = -lot - m(9.0)
    y_top_cho = H_dai + H_co + float(cot_doc["cho"])
    y_bot_bar = max(bv, ngam_coc)
    y_top_bar = H_dai - bv
    y_mid_bar = (y_bot_bar + y_top_bar) / 2.0

    # Chu bi danh sach cao do ben trai
    elev_list = [(H_dai + H_co, _fmt_cos(cos_0)), (H_dai, _fmt_cos(cos_dinh)), (0.0, _fmt_cos(cos_day))]
    for cp in (d.get("cos_phu") or []):
        if isinstance(cp, (tuple, list)) and len(cp) >= 2:
            cm = _cos_m(cp[0])
            if cm is not None:
                elev_list.append((round((cm - cos_day) * 1000.0), str(cp[1])))
        else:
            cm = _cos_m(cp)
            if cm is not None:
                elev_list.append((round((cm - cos_day) * 1000.0), _fmt_cos(cp)))
    max_elev_w = max(rong(s, 2.0) for _, s in elev_list)

    # Sap xep vi tri Y cac chu thich ben phai de khong chong chu
    s_cot = _thep_str(cot_doc["tong"], cot_doc["phi"])
    s_dai_cot = _thep_str(None, dai_cot["phi"], dai_cot["a"])
    s_tren_dot = _thep_str(None, thep_tren_dot["phi"], thep_tren_dot["a"])
    s_tren_m = _thep_str(None, thep_tren_main["phi"], thep_tren_main["a"])
    s_giua = _thep_str(thep_giua["so"], thep_giua["phi"])
    s_duoi_m = _thep_str(None, thep_duoi_main["phi"], thep_duoi_main["a"])
    s_duoi_dot = _thep_str(None, thep_duoi_dot["phi"], thep_duoi_dot["a"])

    phai_des = [
        (H_dai + H_co + float(cot_doc["cho"]) * 0.65, ("cot", s_cot, cot_doc["sh"])),
        (H_dai + H_co * 0.55, ("dai", s_dai_cot, dai_cot["sh"])),
        (y_top_bar + m(5.5), ("tren_dot", s_tren_dot, thep_tren_dot["sh"])),
        (y_top_bar + m(2.0), ("tren_m", s_tren_m, thep_tren_main["sh"])),
        (y_mid_bar, ("giua", s_giua, thep_giua["sh"])),
        (y_bot_bar + m(1.5), ("duoi_m", s_duoi_m, thep_duoi_main["sh"])),
        (y_bot_bar - m(4.7), ("duoi_dot", s_duoi_dot, thep_duoi_dot["sh"])),
    ]
    phai_adj = _sap_xep_y(phai_des, m(6.2))
    max_phai_w = max(rong(it[1][1], 2.0) for it in phai_adj)

    gay_x = W / 2.0 + lot_ra + m(5.0)
    x_cao_do = -W / 2.0 - lot_ra - m(19.0)

    xmin = -W / 2.0 - lot_ra - m(19.0) - m(max_elev_w + 4.5)
    xmax = gay_x + m(max_phai_w + 8.5)
    ymin = y_pile_bot - m(16.0)
    ymax = max(y_top_cho + m(4.0), max(y for y, _ in phai_adj) + m(4.0))

    _mo_hinh(b, ten_hinh, tl, giay, xmin, xmax, ymin, ymax)

    # 1. Lop lot duoi dai (tranh phan than coc cat qua lot)
    if lot > 0:
        intervals = [(-W / 2.0 - lot_ra, W / 2.0 + lot_ra)]
        for pc, pD in coc_uniq:
            nxt = []
            l_c, r_c = pc - pD / 2.0, pc + pD / 2.0
            for a_i, b_i in intervals:
                if r_c <= a_i or l_c >= b_i:
                    nxt.append((a_i, b_i))
                else:
                    if a_i < l_c - 0.5:
                        nxt.append((a_i, l_c))
                    if r_c + 0.5 < b_i:
                        nxt.append((r_c, b_i))
            intervals = nxt
        for a_i, b_i in intervals:
            b.to_mau([(a_i, -lot), (b_i, -lot), (b_i, 0.0), (a_i, 0.0)], "AR-CONC", 0.02, vien="manh")

    # 2. Coc ngam vao dai va net ngat duoi
    for pc, pD in coc_uniq:
        b.net([(pc - pD / 2.0, y_pile_bot), (pc - pD / 2.0, ngam_coc),
               (pc + pD / 2.0, ngam_coc), (pc + pD / 2.0, y_pile_bot)], "manh")
        b.ngat((pc - pD / 2.0, y_pile_bot), (pc + pD / 2.0, y_pile_bot))
        if d.get("neo_coc"):      # thep coc neo vao dai nhu ban mau: dict(so_ve=so thanh nhin thay, bv, dai)
            nc = d["neo_coc"]; _req_thep(nc, ["so_ve", "bv", "dai"], "neo_coc"); r_n = pD / 2.0 - float(nc["bv"])
            for k in range(int(nc["so_ve"])):
                xn = pc - r_n + 2 * r_n * k / max(1, int(nc["so_ve"]) - 1)
                b.net([(xn, ngam_coc), (xn, ngam_coc + float(nc["dai"]))], "thep")

    # 3. Be tong dai va co cot
    b.cn(-W / 2.0, 0.0, W / 2.0, H_dai, "manh")
    if H_co > 0:
        b.net([(c1, H_dai), (c1, H_dai + H_co), (c2, H_dai + H_co), (c2, H_dai)], "manh")

    # 4. Thep duoi + thep tren be dung tao long
    x_l, x_r = -W / 2.0 + bv, W / 2.0 - bv
    b.net([(x_l, y_top_bar), (x_l, y_bot_bar), (x_r, y_bot_bar), (x_r, y_top_bar)], "thep")
    off_hook = min(max(float(thep_tren_main["phi"]), m(0.5)), 18.0)
    b.net([(x_l + off_hook, y_bot_bar + 12.0), (x_l + off_hook, y_top_bar),
           (x_r - off_hook, y_top_bar), (x_r - off_hook, y_bot_bar + 12.0)], "thep")

    # 5. Cham thep phuong kia dung buoc a
    def _cham_theo_buoc(y_c, step, phi_c):
        xs_dot = []
        span = x_r - x_l - 2.0 * off_hook - 20.0
        if span <= 0:
            xs_dot = [(x_l + x_r) / 2.0]
        else:
            n_sp = max(1, math.ceil(span / step - 0.05))      # co thanh o 2 mep, buoc thuc <= buoc ghi
            for k in range(n_sp + 1):
                xs_dot.append((x_l + x_r) / 2.0 - span / 2.0 + k * span / n_sp)
        for xd in xs_dot:
            b.cham(xd, y_c, phi_c)
        return xs_dot

    d_off = max(float(thep_duoi_main["phi"]), m(0.55))
    dots_bot = _cham_theo_buoc(y_bot_bar + d_off, float(thep_duoi_dot["a"]), float(thep_duoi_dot["phi"]))
    dots_top = _cham_theo_buoc(y_top_bar - d_off, float(thep_tren_dot["a"]), float(thep_tren_dot["phi"]))

    # 6. Thep giua 2 mat ben
    so_g = int(thep_giua["so"])
    n_side = 1 if so_g <= 2 else max(1, so_g // 2)
    dots_giua_r = []
    for k in range(n_side):
        yg = y_bot_bar + (y_top_bar - y_bot_bar) * (k + 1) / (n_side + 1)
        b.cham(x_l + d_off, yg, float(thep_giua["phi"]))
        b.cham(x_r - d_off, yg, float(thep_giua["phi"]))
        dots_giua_r.append((x_r - d_off, yg))

    # 7. Thep cho cot be chan + 3 dai co cot
    bv_cot = min(bv, (c2 - c1) * 0.25)
    c_l, c_r = c1 + bv_cot, c2 - bv_cot
    n_cb = max(2, n_cot_bar)
    xs_cot = [c_l + i * (c_r - c_l) / (n_cb - 1) for i in range(n_cb)]
    y_chan_cot = y_bot_bar + max(float(cot_doc["phi"]), 10.0)
    be_chan = float(cot_doc["be"])
    for idx_c, xc in enumerate(xs_cot):
        huong = -1.0 if idx_c < len(xs_cot) / 2.0 else 1.0
        b.net([(xc + huong * be_chan, y_chan_cot), (xc, y_chan_cot), (xc, y_top_cho)], "thep")

    # 3 dai co cot trong pham vi co mong (hoac dau tren dai len co mong)
    a_dai = float(dai_cot["a"])
    y_dai_top = H_dai + H_co - min(40.0, H_co * 0.15) if H_co > 60.0 else H_dai + H_co * 0.8
    ys_3dai = [y_dai_top - k * min(a_dai, max(40.0, (H_co + 100.0) / 3.0)) for k in range(3)]
    for yd in ys_3dai:
        b.net([(c_l - 6.0, yd), (c_r + 6.0, yd)], "dai")

    # 8. Chu thich thep ben phai (khong chong len nhau)
    for y_ct, (tag, txt, sh_t) in phai_adj:
        if tag == "cot":
            pts_c = [(xs_cot[-1], min(y_top_cho - m(1.5), y_ct)), (xs_cot[0], min(y_top_cho - m(1.5), y_ct))]
            b.ghi_thep(pts_c[:1], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "dai":
            b.ghi_thep([(c_r + 6.0, yd) for yd in ys_3dai], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "tren_dot":
            pick = [(dots_top[-2], y_top_bar - d_off), (dots_top[-1], y_top_bar - d_off)] if len(dots_top) >= 2 else [(dots_top[0], y_top_bar - d_off)]
            b.ghi_thep(pick, (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "tren_m":
            b.ghi_thep([(x_r - (x_r - x_l) * 0.18, y_top_bar)], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "giua":
            b.ghi_thep(dots_giua_r, (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "duoi_m":
            b.ghi_thep([(x_r - (x_r - x_l) * 0.18, y_bot_bar)], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "duoi_dot":
            b.ghi_thep([(xd, y_bot_bar + d_off) for xd in dots_bot[-2:]], (gay_x, y_ct), sh_t, txt, "P")

    # 9. Cao do ben trai (cach dim trai)
    elev_adj = _sap_xep_y([(ye, lbl) for ye, lbl in elev_list], m(5.5))
    for ye, lbl in elev_adj:
        b.cao_do(x_cao_do, ye, lbl, "T")

    # 10. Dim trai (2 lop) va dim duoi
    pts_trai_1 = _dedup_pts([-lot, 0.0, ngam_coc, H_dai, H_dai + H_co, y_top_cho], tol=max(1.0, m(1.5)))
    pts_trai_2 = _dedup_pts([0.0, H_dai, H_dai + H_co, y_top_cho], tol=max(1.0, m(2.0)))
    b.dim(pts_trai_1, (-W / 2.0 - lot_ra, -W / 2.0 - lot_ra - m(8)), doc=True)
    if len(pts_trai_2) >= 2:
        b.dim(pts_trai_2, (-W / 2.0 - lot_ra, -W / 2.0 - lot_ra - m(15)), doc=True)

    pts_duoi = _dedup_pts([-W / 2.0 - lot_ra, -W / 2.0, c1, c2] +
                          [pc for pc, _ in coc_uniq] + [W / 2.0, W / 2.0 + lot_ra],
                          tol=max(1.0, m(1.5)))
    b.dim(pts_duoi, (y_pile_bot, y_pile_bot - m(8)), doc=False)
    b.dim([-W / 2.0 - lot_ra, W / 2.0 + lot_ra], (y_pile_bot, y_pile_bot - m(15)), doc=False)


def dai_mong(b, tl, giay4, d):
    """Ve 4 hinh chi tiet dai mong trong 4 khung giay4."""
    _req(d, ["ten", "sl", "A", "B", "lot", "lot_ra", "coc", "cot",
             "cos_dinh", "cos_day", "cos_0", "bv", "ngam_coc",
             "thep_duoi_x", "thep_duoi_y", "thep_tren_x", "thep_tren_y",
             "thep_giua", "cot_doc", "dai_cot"], "dai_mong")
    if not isinstance(giay4, (tuple, list)) or len(giay4) != 4:
        raise ValueError("Thieu so lieu: giay4 phai gom 4 khung")
    for k in ("thep_duoi_x", "thep_duoi_y", "thep_tren_x", "thep_tren_y"):
        _req_thep(d[k], ["phi", "a", "sh"], k)
    _req_thep(d["thep_giua"], ["so", "phi", "sh"], "thep_giua")
    _req_thep(d["cot_doc"], ["so_moi_mat_x", "so_moi_mat_y", "tong", "phi", "sh", "be", "cho"], "cot_doc")
    _req_thep(d["dai_cot"], ["phi", "a", "sh"], "dai_cot")

    sl_txt = "%02d" % int(d["sl"]) if isinstance(d["sl"], (int, float)) else str(d["sl"])
    ten_1 = "MẶT BẰNG KÍCH THƯỚC ĐÀI %s, SL-%s" % (d["ten"], sl_txt)
    ten_2 = "MẶT BẰNG BỐ TRÍ THÉP ĐÀI %s" % d["ten"]

    _ve_mb_dai(b, ten_1, tl, giay4[0], d, ve_thep=False)
    _ve_mb_dai(b, ten_2, tl, giay4[1], d, ve_thep=True)
    _ve_mc_dai(b, "MẶT CẮT 1-1", tl, giay4[2], d, phuong="x")
    _ve_mc_dai(b, "MẶT CẮT 2-2", tl, giay4[3], d, phuong="y")


# ==============================================================================
# 3. GIANG MONG / DAM CHU NHAT CO LOT
# ==============================================================================

def giang_mong(b, tl, giay, d):
    """Ve mat cat giang mong / dam chu nhat co lot."""
    _req(d, ["ten", "rong", "cao", "lot", "lot_ra", "cos_dinh", "cos_day", "bv",
             "tren", "duoi", "dai"], "giang_mong")
    _req_thep(d["tren"], ["so", "phi", "sh"], "tren")
    _req_thep(d["duoi"], ["so", "phi", "sh"], "duoi")
    _req_thep(d["dai"], ["phi", "a", "sh"], "dai")

    gia = d.get("gia")
    if gia is not None:
        _req_thep(gia, ["so", "phi", "sh"], "gia")
    thep_c = d.get("c")
    if thep_c is not None:
        _req_thep(thep_c, ["phi", "a", "sh"], "c")

    m = lambda v: v * tl
    rong_d = float(d["rong"])
    cao_d = float(d["cao"])
    lot = float(d["lot"])
    lot_ra = float(d["lot_ra"])
    bv = float(d["bv"])

    ten_hinh = "GIẰNG MÓNG %s(%gx%g)" % (d["ten"], rong_d, cao_d)

    # Danh sach chu thich ben phai sap xep theo Y
    phai_des = [
        (cao_d + m(2.5), ("tren", _thep_str(d["tren"]["so"], d["tren"]["phi"]), d["tren"]["sh"])),
    ]
    if thep_c is not None:
        phai_des.append((cao_d * 0.68, ("c", _thep_str(None, thep_c["phi"], thep_c["a"]), thep_c["sh"])))
    if gia is not None:
        phai_des.append((cao_d * 0.50, ("gia", _thep_str(gia["so"], gia["phi"]), gia["sh"])))
    phai_des.append((cao_d * 0.30, ("dai", _thep_str(None, d["dai"]["phi"], d["dai"]["a"]), d["dai"]["sh"])))
    phai_des.append((0.0, ("duoi", _thep_str(d["duoi"]["so"], d["duoi"]["phi"]), d["duoi"]["sh"])))

    phai_adj = _sap_xep_y(phai_des, m(6.2))
    max_pw = max(rong(it[1][1], 2.0) for it in phai_adj)

    s_dinh = _fmt_cos(d["cos_dinh"])
    s_day = _fmt_cos(d["cos_day"])
    max_ew = max(rong(s_dinh, 2.0), rong(s_day, 2.0))

    gay_x = rong_d / 2.0 + lot_ra + m(4.5)
    x_cd = -rong_d / 2.0 - lot_ra - m(12.5)
    y_bot_lot = -lot if lot > 0 else 0.0

    xmin = x_cd - m(max_ew + 4.0)
    xmax = gay_x + m(max_pw + 8.5)
    ymin = min(y_bot_lot - m(15.5 if lot_ra > 0 else 10.0), phai_adj[-1][0] - m(3.0))
    ymax = max(cao_d + m(5.5), phai_adj[0][0] + m(3.5))

    _mo_hinh(b, ten_hinh, tl, giay, xmin, xmax, ymin, ymax)

    # 1. Lop lot
    if lot > 0:
        b.to_mau([(-rong_d / 2.0 - lot_ra, -lot), (rong_d / 2.0 + lot_ra, -lot),
                  (rong_d / 2.0 + lot_ra, 0.0), (-rong_d / 2.0 - lot_ra, 0.0)],
                 "AR-CONC", 0.02, vien="manh")

    # 2. Vien be tong + dai
    b.cn(-rong_d / 2.0, 0.0, rong_d / 2.0, cao_d, "manh")
    dx1, dy1, dx2, dy2 = -rong_d / 2.0 + bv, bv, rong_d / 2.0 - bv, cao_d - bv
    _ve_moc_dai(b, dx1, dy1, dx2, dy2, tl)

    # 3. Thep doc tren & duoi
    def _hang_thep(so, phi, y_c):
        r_pad = max(float(d["dai"]["phi"]) / 2.0 + phi / 2.0, 10.0)
        x_a, x_b = dx1 + r_pad, dx2 - r_pad
        pts = [(x_a + x_b) / 2.0] if so <= 1 else [x_a + i * (x_b - x_a) / (so - 1) for i in range(so)]
        for xp in pts:
            b.cham(xp, y_c, phi)
        return [(xp, y_c) for xp in pts]

    r_pad_t = max(float(d["dai"]["phi"]) / 2.0 + float(d["tren"]["phi"]) / 2.0, 10.0)
    r_pad_b = max(float(d["dai"]["phi"]) / 2.0 + float(d["duoi"]["phi"]) / 2.0, 10.0)
    pts_tren = _hang_thep(int(d["tren"]["so"]), float(d["tren"]["phi"]), dy2 - r_pad_t)
    pts_duoi = _hang_thep(int(d["duoi"]["so"]), float(d["duoi"]["phi"]), dy1 + r_pad_b)

    # 4. Thep gia + thep C (neu co)
    pts_gia = []
    if gia is not None:
        so_g = int(gia["so"])
        phi_g = float(gia["phi"])
        r_g = max(float(d["dai"]["phi"]) / 2.0 + phi_g / 2.0, 10.0)
        if so_g == 1:
            b.cham(dx2 - r_g, cao_d / 2.0, phi_g)
            pts_gia.append((dx2 - r_g, cao_d / 2.0))
        else:
            n_ben = max(1, so_g // 2)
            for k in range(n_ben):
                yg = dy1 + (dy2 - dy1) * (k + 1) / (n_ben + 1)
                b.cham(dx1 + r_g, yg, phi_g)
                b.cham(dx2 - r_g, yg, phi_g)
                pts_gia.append((dx2 - r_g, yg))

    pt_c_anchor = (dx2, cao_d / 2.0)
    if thep_c is not None:
        yg = cao_d / 2.0
        hk = min(22.0, (dy2 - dy1) * 0.15)
        b.net([(dx1 + 4.0, yg - hk), (dx1 + 4.0, yg), (dx2 - 4.0, yg), (dx2 - 4.0, yg - hk)], "dai")
        pt_c_anchor = ((dx1 + dx2) / 2.0 + (dx2 - dx1) * 0.25, yg)

    # 5. Chu thich thep ben phai
    for y_ct, (tag, txt, sh_t) in phai_adj:
        if tag == "tren":
            b.ghi_thep(pts_tren[-2:] if len(pts_tren) > 1 else pts_tren, (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "duoi":
            b.ghi_thep(pts_duoi[-2:] if len(pts_duoi) > 1 else pts_duoi, (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "dai":
            b.ghi_thep([(dx2, cao_d * 0.32)], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "gia":
            b.ghi_thep(pts_gia or [(dx2, cao_d / 2.0)], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "c":
            b.ghi_thep([pt_c_anchor], (gay_x, y_ct), sh_t, txt, "P")

    # 6. Cao do ben trai & dim
    b.cao_do(x_cd, cao_d, s_dinh, "T")
    b.cao_do(x_cd, y_bot_lot, s_day, "T")

    x_d_trai = -rong_d / 2.0 - lot_ra - m(8.0)
    pts_y = [y_bot_lot, 0.0, cao_d] if (lot >= m(3.0) and lot > 0) else [0.0, cao_d]
    b.dim(pts_y, (-rong_d / 2.0 - lot_ra, x_d_trai), doc=True)

    if lot_ra >= m(3.0):
        b.dim([-rong_d / 2.0 - lot_ra, -rong_d / 2.0, rong_d / 2.0, rong_d / 2.0 + lot_ra],
              (y_bot_lot, y_bot_lot - m(8.0)), doc=False)
        b.dim([-rong_d / 2.0 - lot_ra, rong_d / 2.0 + lot_ra],
              (y_bot_lot, y_bot_lot - m(15.0)), doc=False)
    else:
        b.dim([-rong_d / 2.0, rong_d / 2.0], (y_bot_lot, y_bot_lot - m(8.0)), doc=False)


# ==============================================================================
# 4. COC KHOAN NHOI
# ==============================================================================

def _parse_doan_coc(doan):
    """Chuan hoa moi doan coc thanh tuple (so_thanh, phi, sh, dai)."""
    res = []
    for i, item in enumerate(doan):
        if isinstance(item, dict):
            _req(item, ["so", "phi", "sh", "dai"], "doan[%d]" % i)
            res.append((int(item["so"]), float(item["phi"]), str(item["sh"]), item["dai"]))
        elif isinstance(item, (tuple, list)) and len(item) == 4:
            res.append((int(item[0]), float(item[1]), str(item[2]), item[3]))
        else:
            raise ValueError("Thieu so lieu: doan[%d] phai gom (so, phi, sh, dai)" % i)
    return res


def coc_nhoi(b, giay_dung, tl_dung, giay_cat, tl_cat, d):
    """Ve mat dung coc khoan nhoi (cat ngan + so do doan thep) va 3 mat cat 1-1, 2-2, 3-3."""
    _req(d, ["ten", "D", "bv", "cos_via_he", "cos_dinh_dai", "cos_day_dai", "cos_mui",
             "ngam_coc", "neo", "doan", "noi", "dai", "con_ke"], "coc_nhoi")
    _req_thep(d["dai"], ["phi", "a", "sh"], "dai")
    if not d["doan"]:
        raise ValueError("Thieu so lieu: doan khong duoc rong")
    doan = _parse_doan_coc(d["doan"])

    D = float(d["D"])
    R = D / 2.0
    bv = float(d["bv"])
    ngam = float(d["ngam_coc"])
    neo = float(d["neo"])
    dai_info = d["dai"]
    m = lambda v: v * tl_dung

    # ---- Hinh 1: Mat dung coc + so do doan thep doc ----
    c_dinh = _cos_m(d["cos_dinh_dai"])
    c_day = _cos_m(d["cos_day_dai"])
    if c_dinh is None or c_day is None or c_dinh <= c_day:
        raise ValueError("Thieu so lieu: cos_dinh_dai, cos_day_dai cua coc")
    cap_H = round((c_dinh - c_day) * 1000.0)
    cap_W = max(D * 2.2, D + m(16.0))

    # Tinh chieu cao hien thi cua than coc cho vua khit khung giay_dung
    avail_p = (giay_dung[3] - giay_dung[1]) - 36.0
    cap_p = cap_H / tl_dung + 16.0
    pile_p = max(55.0, min(140.0, avail_p - cap_p))
    pile_vis = pile_p * tl_dung

    y_bot = -pile_vis
    y_cage_bot = -pile_vis * 0.80
    y_splice_top = -pile_vis * 0.38
    y_splice_bot = -pile_vis * 0.48
    y_11 = -pile_vis * 0.22
    y_22 = -pile_vis * 0.64
    y_33 = -pile_vis * 0.91

    c_vh = _cos_m(d["cos_via_he"])
    if c_vh is not None and c_day is not None:
        y_vh = round((c_vh - c_day) * 1000.0)
    else:
        y_vh = cap_H + m(5.0)
    y_col_top = max(cap_H + m(8.0), y_vh + m(5.0))

    # Vi tri X cua so do doan thep doc ben phai
    s_dai_txt = "đai xoắn " + _thep_str(None, dai_info["phi"], dai_info["a"])
    s_ke_txt = str(d["con_ke"])
    max_note_w = max(rong(s_dai_txt, 2.0), rong(s_ke_txt, 2.0))
    x_note_end = R + m(max_note_w + 5.5)
    x_bar_base = max(cap_W / 2.0 + m(10.0), x_note_end + m(4.0))
    bar_step_x = m(7.5)
    x_bar_last = x_bar_base + max(0, len(doan) - 1) * bar_step_x
    x_dim_bar = x_bar_last + m(10.5) + (len(doan) - 1) * m(7.0)      # moi doan thep 1 duong dim rieng

    s_vh = _fmt_cos(d["cos_via_he"])
    s_dinh = _fmt_cos(d["cos_dinh_dai"])
    s_day = _fmt_cos(d["cos_day_dai"])
    s_mui = _fmt_cos(d["cos_mui"])
    x_vh_anchor = (-cap_W / 2.0 - m(10.0)) if (y_vh is not None and y_vh < ngam + neo + m(5.0)) else (-D * 0.375 - m(2.0))
    max_lw_vh = rong(s_vh, 2.0)
    xmin_vh = x_vh_anchor - m(max_lw_vh + 4.5)
    xmin = min(-cap_W / 2.0 - m(11.0), xmin_vh, -R - m(rong(s_mui, 2.0) + 6.5))
    xmax = x_dim_bar + m(3.0)
    ymin = y_bot - m(6.0)
    ymax = max(y_col_top + m(4.0), ngam + neo + m(5.0))

    _mo_hinh(b, "CHI TIẾT CỌC %s" % d["ten"], tl_dung, giay_dung, xmin, xmax, ymin, ymax)

    # 1. Dai mong phia tren + co cot ngat + lot
    b.to_mau([(-cap_W / 2.0, -100.0), (-R, -100.0), (-R, 0.0), (-cap_W / 2.0, 0.0)], "AR-CONC", 0.02, vien="manh")
    b.to_mau([(R, -100.0), (cap_W / 2.0, -100.0), (cap_W / 2.0, 0.0), (R, 0.0)], "AR-CONC", 0.02, vien="manh")
    b.cn(-cap_W / 2.0, 0.0, cap_W / 2.0, cap_H, "manh")
    col_w = D * 0.75
    b.net([(-col_w / 2.0, cap_H), (-col_w / 2.0, y_col_top)], "manh")
    b.net([(col_w / 2.0, cap_H), (col_w / 2.0, y_col_top)], "manh")
    b.ngat((-col_w / 2.0, y_col_top), (col_w / 2.0, y_col_top))

    # 2. Than coc + net ngat (cat ngan trong long va mui be tong)
    b.net([(-R, y_bot), (-R, ngam), (R, ngam), (R, y_bot)], "manh")
    b.net([(-R, y_bot), (R, y_bot)], "manh")
    y_brk1 = -pile_vis * 0.30
    y_brk2 = -pile_vis * 0.85
    b.ngat((-R, y_brk1), (R, y_brk1))
    b.ngat((-R, y_brk2), (R, y_brk2))

    # 3. Long thep doc + dai xoan zic-zac
    r_bar = R - bv
    b.net([(-r_bar, y_cage_bot), (-r_bar, ngam + neo)], "thep")
    b.net([(r_bar, y_cage_bot), (r_bar, ngam + neo)], "thep")
    for xf in (-0.45, 0.0, 0.45):
        y_end_mid = y_cage_bot if len(doan) == 1 else y_splice_bot
        b.net([(xf * r_bar, y_end_mid), (xf * r_bar, ngam + neo)], "thep")
    if len(doan) >= 2:
        b.net([(0.0, y_cage_bot), (0.0, y_splice_top)], "thep")

    # Dai xoan zic-zac tu ngam den y_cage_bot
    step_z = m(2.6)
    y_cur = ngam
    pts_xoan = [(-r_bar, y_cur)]
    side = 1
    while y_cur - step_z > y_cage_bot:
        y_cur -= step_z
        pts_xoan.append((side * r_bar, y_cur))
        side *= -1
    pts_xoan.append((side * r_bar, y_cage_bot))
    b.net(pts_xoan, "dai")

    # 4. Con ke be tong + chu thich dai xoan & con ke
    y_ke1 = -pile_vis * 0.14
    y_ke2 = -pile_vis * 0.56
    for yk in (y_ke1, y_ke2):
        for sgn in (-1, 1):
            b.cn(sgn * R, yk - m(0.8), sgn * r_bar, yk + m(0.8), "manh")

    b.net([(r_bar, -pile_vis * 0.10), (R + m(3.0), -pile_vis * 0.10), (x_note_end, -pile_vis * 0.10)], "manh")
    b.chu(R + m(3.5), -pile_vis * 0.10 + m(1.6), s_dai_txt, 2.0, "T")
    b.net([(R, y_ke2), (R + m(3.0), y_ke2), (x_note_end, y_ke2)], "manh")
    b.chu(R + m(3.5), y_ke2 + m(1.6), s_ke_txt, 2.0, "T")

    # 5. Ky hieu cat 1-1, 2-2, 3-3
    b.ky_hieu_cat((-R - m(1.0), y_11), (R + m(1.0), y_11), "1", (0, 1))
    b.ky_hieu_cat((-R - m(1.0), y_22), (R + m(1.0), y_22), "2", (0, 1))
    b.ky_hieu_cat((-R - m(1.0), y_33), (R + m(1.0), y_33), "3", (0, 1))

    # 6. Cao do va dim tren coc
    if y_vh is not None:
        b.cao_do(x_vh_anchor, y_vh, s_vh, "T")
    b.cao_do(cap_W / 2.0 + m(2.0), cap_H, s_dinh, "P")
    b.cao_do(cap_W / 2.0 + m(2.0), 0.0, s_day, "P")
    b.cao_do(-R - m(2.0), y_bot, s_mui, "T")

    b.dim([0.0, ngam, ngam + neo], (-cap_W / 2.0, -cap_W / 2.0 - m(7.0)), doc=True)

    # 7. So do tung doan thep doc + doan noi chong ben phai
    n_seg = len(doan)
    seg_bounds = []
    if n_seg == 1:
        seg_bounds.append((y_cage_bot, ngam + neo))
    else:
        # Chia n_seg doan chong len nhau tai cac vung noi
        usable_h = (ngam + neo) - y_cage_bot
        step_seg = usable_h / n_seg
        ovl = min(pile_vis * 0.10, step_seg * 0.35)
        for i in range(n_seg):
            yt_s = (ngam + neo) if i == 0 else (ngam + neo - i * step_seg + ovl * 0.5)
            yb_s = y_cage_bot if i == n_seg - 1 else (ngam + neo - (i + 1) * step_seg - ovl * 0.5)
            seg_bounds.append((yb_s, yt_s))

    for i, ((yb_s, yt_s), (so_t, phi_t, sh_t, dai_t)) in enumerate(zip(seg_bounds, doan)):
        xb = x_bar_base + i * bar_step_x
        b.net([(xb, yb_s), (xb, yt_s)], "thep")
        b.so_hieu(xb + m(3.5), (yb_s + yt_s) / 2.0, sh_t)
        # Dim chieu dai that cua doan bang chu thay
        b.dim([yb_s, yt_s], (xb, x_bar_last + m(10.5) + i * m(7.0)), doc=True, ghi={0: str(dai_t)})
        if i > 0:
            # Dim vung noi chong giua doan i-1 va doan i
            yb_ov = seg_bounds[i - 1][0]
            yt_ov = yt_s
            if yt_ov - yb_ov >= 1.0:
                b.dim([yb_ov, yt_ov], (xb, x_bar_base - m(5.0)),
                      doc=True, ghi={0: str(d["noi"])})

    # Dim phan mui coc be tong (doan duoi long)
    b.dim([y_bot, y_cage_bot], (R, x_dim_bar), doc=True, ghi={0: "..."})

    # ---- Hinh 2: 3 mat cat 1-1, 2-2, 3-3 ----
    m_c = lambda v: v * tl_cat
    w_p = giay_cat[2] - giay_cat[0]
    h_p = giay_cat[3] - giay_cat[1]

    # Kich thuoc 1 mat cat tren giay (co dim + ghi thep)
    doan1 = doan[0]
    doan2 = doan[1] if len(doan) >= 2 else doan[0]
    s_t1 = _thep_str(doan1[0], doan1[1])
    s_t2 = _thep_str(doan2[0], doan2[1])
    s_dai_c = _thep_str(None, dai_info["phi"], dai_info["a"])

    pad_r = max(m_c(rong(s_t1, 2.0) + 11.5), m_c(rong(s_t2, 2.0) + 11.5), m_c(14.0))
    pad_l = max(m_c(rong(s_dai_c, 2.0) + 11.5), m_c(14.0))
    cell_w = D + pad_l + pad_r
    cell_h = D + m_c(32.0)

    if w_p >= h_p * 1.15 and w_p * tl_cat >= 2.2 * cell_w:
        # Xep 1 hang ngang: 1-1, 2-2, 3-3
        step_x = max(cell_w, w_p * tl_cat / 3.0)
        centers = [(-step_x, 0.0), (0.0, 0.0), (step_x, 0.0)]
    elif w_p * tl_cat < 1.85 * cell_w and h_p * tl_cat >= 2.3 * cell_h:
        # Khung hep va cao: xep 1 cot doc 1-1, 2-2, 3-3
        dy_g = max(cell_h, h_p * tl_cat / 3.2)
        centers = [(0.0, dy_g), (0.0, 0.0), (0.0, -dy_g)]
    else:
        # Xep 2 hang: 1-1 tren trai, 2-2 duoi trai, 3-3 duoi phai (nhu ban mau)
        dx_g = max(cell_w, D + m_c(28.0))
        dy_g = max(cell_h, D + m_c(32.0))
        centers = [(0.0, dy_g * 0.55), (0.0, -dy_g * 0.55), (dx_g, -dy_g * 0.55)]

    xmin_c = min(cx - R - pad_l for cx, _ in centers)
    xmax_c = max(cx + R + pad_r for cx, _ in centers)
    ymin_c = min(cy - R - m_c(23.0) for _, cy in centers)
    ymax_c = max(cy + R + m_c(10.0) for _, cy in centers)

    _mo_hinh(b, "MẶT CẮT CỌC %s" % d["ten"], tl_cat, giay_cat, xmin_c, xmax_c, ymin_c, ymax_c)

    secs = [
        (centers[0], "1 - 1", doan1, True),
        (centers[1], "2 - 2", doan2, True),
        (centers[2], "3 - 3", None, False),
    ]
    for (cx, cy), lbl, d_sec, co_thep in secs:
        if co_thep:
            so_t, phi_t, sh_t, _ = d_sec
            b.tron(cx, cy, R, "manh")
            r_dai = R - bv
            b.tron(cx, cy, r_dai, "dai")
            r_cham = r_dai - phi_t / 2.0
            pts_cham = []
            for k in range(so_t):
                ang = math.pi / 2.0 + 2.0 * math.pi * k / so_t
                px_b = cx + r_cham * math.cos(ang)
                py_b = cy + r_cham * math.sin(ang)
                b.cham(px_b, py_b, phi_t)
                pts_cham.append((px_b, py_b))
            # Ghi thep doc ben phai, dai ben trai
            pick_bar = sorted(pts_cham, key=lambda q: (-q[1], -q[0]))[:2]
            b.ghi_thep(pick_bar, (cx + R + m_c(3.0), cy + R + m_c(3.5)), sh_t, _thep_str(so_t, phi_t), "P")
            b.ghi_thep([(cx - r_dai * 0.707, cy + r_dai * 0.707)],
                       (cx - R - m_c(3.0), cy + R + m_c(3.5)), dai_info["sh"], s_dai_c, "T")
            b.dim([cy - R, cy + R], (cx - R, cx - R - m_c(8.0)), doc=True)
            pts_bx = _dedup_pts([cx - R, cx - r_dai, cx + r_dai, cx + R], tol=max(1.0, m_c(1.5)))
            b.dim(pts_bx, (cy - R, cy - R - m_c(7.5)), doc=False)
            b.dim([cx - R, cx + R], (cy - R, cy - R - m_c(14.5)), doc=False)
            y_lbl = cy - R - m_c(20.5)
        else:
            # 3-3 chi be tong
            pts_tron = [(cx + R * math.cos(2 * math.pi * i / 36), cy + R * math.sin(2 * math.pi * i / 36)) for i in range(36)]
            b.to_mau(pts_tron, "AR-CONC", 0.02)
            b.tron(cx, cy, R, "manh")
            b.dim([cx - R, cx + R], (cy - R, cy - R - m_c(8.0)), doc=False)
            y_lbl = cy - R - m_c(14.5)

        b.chu(cx, y_lbl, lbl, 3.5, "G", lop="tieude")
        bw = rong(lbl, 3.5) * tl_cat / 2.0
        b.net([(cx - bw, y_lbl - m_c(2.5)), (cx + bw, y_lbl - m_c(2.5))], "tieude")


# ==============================================================================
# 5. COT BTCT 1 TANG
# ==============================================================================

def cot(b, giay_dung, tl_dung, giay_cat, tl_cat, d):
    """Ve mat dung cot 1 tang (2 vung dai, thep cho) va mat cat 1-1, 2-2."""
    _req(d, ["ten", "b", "h", "bv", "cos_duoi", "cos_tren", "H", "h_dam", "h_san",
             "doan_noi", "nx", "ny", "phi", "sh", "phi_cho", "sh_cho",
             "dai_thuong", "dai_noi"], "cot")
    _req_thep(d["dai_thuong"], ["phi", "a", "sh"], "dai_thuong")
    _req_thep(d["dai_noi"], ["phi", "a", "sh"], "dai_noi")

    bc = float(d["b"])
    hc = float(d["h"])
    bv = float(d["bv"])
    H = float(d["H"])
    h_dam = float(d["h_dam"])
    h_san = float(d["h_san"])
    doan_noi = float(d["doan_noi"])
    nx = int(d["nx"])
    ny = int(d["ny"])
    phi = float(d["phi"])
    phi_cho = float(d["phi_cho"])
    tong_thep = 2 * nx + 2 * max(0, ny - 2)

    # ---- Hinh 1: Mat dung cot ----
    m = lambda v: v * tl_dung
    s_duoi = _fmt_cos(d["cos_duoi"])
    s_tren = _fmt_cos(d["cos_tren"])
    s_dn = _thep_str(None, d["dai_noi"]["phi"], d["dai_noi"]["a"])
    s_dt = _thep_str(None, d["dai_thuong"]["phi"], d["dai_thuong"]["a"])
    s_main = _thep_str(tong_thep, phi)
    s_cho = _thep_str(tong_thep, phi_cho)

    max_cw = max(rong(s_duoi, 2.0), rong(s_tren, 2.0))
    stub_w = max(bc * 1.1, m(10.0 + max_cw + 3.0))
    y_bot_stub = -h_dam - m(4.0)
    y_top_cho = H + doan_noi
    y_top_conc = y_top_cho + m(3.0)

    # Cac chu thich ben phai sap xep theo Y (tranh vung chu cao do o y=0 va y=H)
    phai_des = [
        (max(H + doan_noi * 0.65, H + m(8.5)), ("cho", s_cho, d["sh_cho"])),
        (min(H - h_dam - m(2.0), doan_noi + (H - h_dam - doan_noi) * 0.65), ("main", s_main, d["sh"])),
        (min(H - h_dam - m(8.5), doan_noi + (H - h_dam - doan_noi) * 0.35), ("dt", s_dt, d["dai_thuong"]["sh"])),
        (max(doan_noi * 0.55, m(8.5)), ("dn", s_dn, d["dai_noi"]["sh"])),
    ]
    phai_adj = _sap_xep_y(phai_des, m(6.2))
    gay_x = bc / 2.0 + m(4.5)
    max_pw = max(rong(it[1][1], 2.0) for it in phai_adj)

    x_dim1 = max(bc / 2.0 + stub_w, gay_x + m(max_pw + 8.5)) + m(8.0)
    x_dim2 = x_dim1 + m(7.0)

    xmin = -bc / 2.0 - m(8.0)
    xmax = x_dim2 + m(3.0)
    ymin = y_bot_stub - m(12.0)
    ymax = max(y_top_conc + m(4.0), phai_adj[0][0] + m(3.5))

    _mo_hinh(b, "CHI TIẾT CỘT %s" % d["ten"], tl_dung, giay_dung, xmin, xmax, ymin, ymax)

    # 1. Be tong cot va dam san ngat 2 dau
    b.net([(-bc / 2.0, y_bot_stub), (-bc / 2.0, y_top_conc)], "manh")
    b.ngat((-bc / 2.0, y_bot_stub), (bc / 2.0, y_bot_stub))
    b.ngat((-bc / 2.0, y_top_conc), (bc / 2.0, y_top_conc))

    x_stub = bc / 2.0 + stub_w
    # Mep phai cot va dau dam san duoi (y=0..-h_dam) & tren (y=H..H-h_dam)
    b.net([(bc / 2.0, y_bot_stub), (bc / 2.0, -h_dam), (x_stub, -h_dam)], "manh")
    b.net([(bc / 2.0, -h_san), (x_stub, -h_san)], "manh")
    b.net([(bc / 2.0, 0.0), (x_stub, 0.0)], "manh")
    b.ngat((x_stub, -h_dam), (x_stub, 0.0))

    b.net([(bc / 2.0, 0.0), (bc / 2.0, H - h_dam), (x_stub, H - h_dam)], "manh")
    b.net([(bc / 2.0, H - h_san), (x_stub, H - h_san)], "manh")
    b.net([(bc / 2.0, H), (x_stub, H)], "manh")
    b.ngat((x_stub, H - h_dam), (x_stub, H))
    b.net([(bc / 2.0, H), (bc / 2.0, y_top_conc)], "manh")

    # 2. Thep doc cot va thep cho noi chong
    bv_v = min(bv, bc * 0.25)
    x_l, x_r = -bc / 2.0 + bv_v, bc / 2.0 - bv_v
    xs_v = [0.0] if nx <= 1 else [x_l + i * (x_r - x_l) / (nx - 1) for i in range(nx)]
    off_lap = min(max(phi, m(0.4)), 15.0)
    for xv in xs_v:
        sgn = 1.0 if xv <= 0 else -1.0
        # Thep cho tu duoi len vung noi [y_bot_stub .. doan_noi]
        b.net([(xv + sgn * off_lap, y_bot_stub), (xv + sgn * off_lap, doan_noi)], "thep")
        # Thep doc tang nay len vuot san tren thanh thep cho
        b.net([(xv, 0.0), (xv, y_top_cho)], "thep")

    # 3. 2 vung dai: day o vung noi [0..doan_noi] va thua o vung giua [doan_noi..H-h_dam]
    step_dn = max(float(d["dai_noi"]["a"]), m(1.8))
    yd = step_dn * 0.5
    ys_dn = []
    while yd <= doan_noi + 1.0:
        b.net([(x_l - 4.0, yd), (x_r + 4.0, yd)], "dai")
        ys_dn.append(yd)
        yd += step_dn

    step_dt = max(float(d["dai_thuong"]["a"]), m(3.5))
    yd = doan_noi + step_dt * 0.7
    ys_dt = []
    while yd <= H - h_dam - 10.0:
        b.net([(x_l - 4.0, yd), (x_r + 4.0, yd)], "dai")
        ys_dt.append(yd)
        yd += step_dt

    # Vai dai dinh vi tren doan cho
    for k in range(2):
        yc_t = H + (k + 0.5) * min(step_dn, doan_noi * 0.35)
        b.net([(x_l - 4.0, yc_t), (x_r + 4.0, yc_t)], "dai")

    # 4. Ky hieu cat 1-1 (vung giua) va 2-2 (vung noi)
    y_11 = (doan_noi + H - h_dam) * 0.5
    y_22 = doan_noi * 0.5
    b.ky_hieu_cat((-bc / 2.0 - m(0.5), y_11), (bc / 2.0 + m(0.5), y_11), "1", (0, 1))
    b.ky_hieu_cat((-bc / 2.0 - m(0.5), y_22), (bc / 2.0 + m(0.5), y_22), "2", (0, 1))

    # 5. Cao do va chu thich thep
    b.cao_do(bc / 2.0 + m(7.5), 0.0, s_duoi, "P")
    b.cao_do(bc / 2.0 + m(7.5), H, s_tren, "P")

    for y_ct, (tag, txt, sh_t) in phai_adj:
        if tag == "cho":
            b.ghi_thep([(xs_v[-1], min(y_top_cho - m(1.0), y_ct))], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "main":
            b.ghi_thep([(xs_v[-1], y_ct)], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "dt":
            pick_dt = [(x_r + 4.0, yk) for yk in ys_dt[:2]] or [(x_r + 4.0, y_11)]
            b.ghi_thep(pick_dt, (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "dn":
            pick_dn = [(x_r + 4.0, yk) for yk in ys_dn[:2]] or [(x_r + 4.0, y_22)]
            b.ghi_thep(pick_dn, (gay_x, y_ct), sh_t, txt, "P")

    # 6. Dim phai (2 lop) va dim duoi be rong cot
    pts_v1 = _dedup_pts([0.0, doan_noi, H - h_dam, H, y_top_cho], tol=max(1.0, m(1.5)))
    b.dim(pts_v1, (bc / 2.0, x_dim1), doc=True)
    b.dim([0.0, H], (bc / 2.0, x_dim2), doc=True)
    b.dim([-bc / 2.0, bc / 2.0], (y_bot_stub, y_bot_stub - m(8.0)), doc=False)

    # ---- Hinh 2: Mat cat 1-1 (vung giua) va 2-2 (vung noi) ----
    mc = lambda v: v * tl_cat
    w_p = giay_cat[2] - giay_cat[0]
    h_p = giay_cat[3] - giay_cat[1]

    max_cat_w = max(rong(s_main, 2.0), rong(s_cho, 2.0), rong(s_dt, 2.0), rong(s_dn, 2.0))
    pad_r = mc(max_cat_w + 13.0)
    pad_l = mc(14.0)

    if w_p >= h_p * 1.15:
        step_x = max(bc + pad_l + pad_r, w_p * tl_cat / 2.0)
        c_11 = (-step_x * 0.5, 0.0)
        c_22 = (step_x * 0.5, 0.0)
    else:
        dy_g = max(hc + mc(34.0), h_p * tl_cat * 0.45)
        c_11 = (0.0, dy_g * 0.52)
        c_22 = (0.0, -dy_g * 0.52)

    xmin_c = min(c_11[0], c_22[0]) - bc / 2.0 - pad_l
    xmax_c = max(c_11[0], c_22[0]) + bc / 2.0 + pad_r
    ymin_c = min(c_11[1], c_22[1]) - hc / 2.0 - mc(18.0)
    ymax_c = max(c_11[1], c_22[1]) + hc / 2.0 + mc(8.0)

    _mo_hinh(b, "MẶT CẮT CỘT %s" % d["ten"], tl_cat, giay_cat, xmin_c, xmax_c, ymin_c, ymax_c)

    for (cx, cy), lbl, co_noi in ((c_11, "1 - 1", False), (c_22, "2 - 2", True)):
        b.cn(cx - bc / 2.0, cy - hc / 2.0, cx + bc / 2.0, cy + hc / 2.0, "manh")
        dx1, dy1 = cx - bc / 2.0 + bv, cy - hc / 2.0 + bv
        dx2, dy2 = cx + bc / 2.0 - bv, cy + hc / 2.0 - bv
        _ve_moc_dai(b, dx1, dy1, dx2, dy2, tl_cat)

        dai_inf = d["dai_noi"] if co_noi else d["dai_thuong"]
        r_pad = max(float(dai_inf["phi"]) / 2.0 + phi / 2.0, 10.0)
        x_in_l, x_in_r = dx1 + r_pad, dx2 - r_pad
        y_in_b, y_in_t = dy1 + r_pad, dy2 - r_pad

        # Sinh toa do thanh thep doc tren chu vi
        pts_bar = []
        xs_tb = [cx] if nx <= 1 else [x_in_l + i * (x_in_r - x_in_l) / (nx - 1) for i in range(nx)]
        for xb in xs_tb:
            pts_bar.append((xb, y_in_t))
            pts_bar.append((xb, y_in_b))
        if ny > 2:
            for j in range(1, ny - 1):
                yb = y_in_b + j * (y_in_t - y_in_b) / (ny - 1)
                pts_bar.append((x_in_l, yb))
                pts_bar.append((x_in_r, yb))

        pts_cho = []
        off_lap = phi / 2.0 + phi_cho / 2.0 + 3.0
        for xb, yb in pts_bar:
            b.cham(xb, yb, phi)
            if co_noi:
                vx, vy = cx - xb, cy - yb
                dist_c = math.hypot(vx, vy) or 1.0
                xc_n = xb + vx / dist_c * off_lap
                yc_n = yb + vy / dist_c * off_lap
                b.cham(xc_n, yc_n, phi_cho)
                pts_cho.append((xc_n, yc_n))

        # Chu thich thep ben phai sap xep chong de
        gay_xc = cx + bc / 2.0 + mc(4.5)
        if co_noi:
            ct_des = [
                (cy + hc / 2.0 + mc(2.0), ("main", s_main, d["sh"])),
                (cy + hc * 0.05, ("cho", s_cho, d["sh_cho"])),
                (cy - hc / 2.0, ("dai", s_dn, d["dai_noi"]["sh"])),
            ]
        else:
            ct_des = [
                (cy + hc / 2.0 + mc(2.0), ("main", s_main, d["sh"])),
                (cy - hc * 0.10, ("dai", s_dt, d["dai_thuong"]["sh"])),
            ]
        ct_adj = _sap_xep_y(ct_des, mc(6.2))
        for y_ct, (tag, txt, sh_t) in ct_adj:
            if tag == "main":
                pick = sorted(pts_bar, key=lambda q: (-q[1], -q[0]))[:2]
                b.ghi_thep(pick, (gay_xc, y_ct), sh_t, txt, "P")
            elif tag == "cho":
                pick = sorted(pts_cho, key=lambda q: (-q[0], -q[1]))[:2]
                b.ghi_thep(pick, (gay_xc, y_ct), sh_t, txt, "P")
            elif tag == "dai":
                b.ghi_thep([(dx2, cy - hc * 0.2)], (gay_xc, y_ct), sh_t, txt, "P")

        b.dim([cy - hc / 2.0, cy + hc / 2.0], (cx - bc / 2.0, cx - bc / 2.0 - mc(8.0)), doc=True)
        b.dim([cx - bc / 2.0, cx + bc / 2.0], (cy - hc / 2.0, cy - hc / 2.0 - mc(8.0)), doc=False)
        y_lbl = cy - hc / 2.0 - mc(14.5)
        b.chu(cx, y_lbl, lbl, 3.5, "G", lop="tieude")
        bw = rong(lbl, 3.5) * tl_cat / 2.0
        b.net([(cx - bw, y_lbl - mc(2.5)), (cx + bw, y_lbl - mc(2.5))], "tieude")


# ==============================================================================
# 6. DAM BTCT VA MAT CAT DAM CHU T
# ==============================================================================

def _ve_mat_cat_dam(b, tl, giay, d, ten_hinh):
    """Ham dung chung ve mat cat dam chu T cho dam() va mat_cat_dam()."""
    _req(d, ["ten", "rong", "cao", "h_san", "cos", "bv", "tren", "duoi", "dai"], "mat_cat_dam")
    _req_thep(d["tren"], ["so", "phi", "sh"], "tren")
    _req_thep(d["duoi"], ["so", "phi", "sh"], "duoi")
    _req_thep(d["dai"], ["phi", "a", "sh"], "dai")
    tren2 = d.get("tren2")
    if tren2 is not None:
        _req_thep(tren2, ["so", "phi", "sh"], "tren2")

    m = lambda v: v * tl
    rong_d = float(d["rong"])
    cao_d = float(d["cao"])
    h_san = float(d["h_san"])
    bv = float(d["bv"])
    s_cos = _fmt_cos(d["cos"])

    # Ban san 2 ben du rong de ghi cao do gon tren canh trai
    flange_w = max(rong_d * 0.9, m(rong(s_cos, 2.0) + 6.0))
    x_fl_l = -rong_d / 2.0 - flange_w
    x_fl_r = rong_d / 2.0 + flange_w

    phai_des = [
        (cao_d + m(2.5), ("tren", _thep_str(d["tren"]["so"], d["tren"]["phi"]), d["tren"]["sh"])),
    ]
    if tren2 is not None:
        phai_des.append((cao_d - bv - max(25.0, m(1.5)), ("tren2", _thep_str(tren2["so"], tren2["phi"]), tren2["sh"])))
    phai_des.append((cao_d * 0.45, ("dai", _thep_str(None, d["dai"]["phi"], d["dai"]["a"]), d["dai"]["sh"])))
    phai_des.append((0.0, ("duoi", _thep_str(d["duoi"]["so"], d["duoi"]["phi"]), d["duoi"]["sh"])))
    phai_adj = _sap_xep_y(phai_des, m(6.2))
    max_pw = max(rong(it[1][1], 2.0) for it in phai_adj)

    gay_x = x_fl_r + m(4.5)
    xmin = x_fl_l - m(19.0)
    xmax = gay_x + m(max_pw + 8.5)
    ymin = min(-m(12.0), phai_adj[-1][0] - m(3.0))
    ymax = max(cao_d + m(6.0), phai_adj[0][0] + m(3.5))

    _mo_hinh(b, ten_hinh, tl, giay, xmin, xmax, ymin, ymax)

    # 1. Mat cat chu T voi ban san 2 ben ngat zic-zac
    b.net([
        (x_fl_l, cao_d), (x_fl_r, cao_d),
    ], "manh")
    b.net([
        (x_fl_l, cao_d - h_san), (-rong_d / 2.0, cao_d - h_san),
        (-rong_d / 2.0, 0.0), (rong_d / 2.0, 0.0),
        (rong_d / 2.0, cao_d - h_san), (x_fl_r, cao_d - h_san),
    ], "manh")
    b.ngat((x_fl_l, cao_d - h_san), (x_fl_l, cao_d))
    b.ngat((x_fl_r, cao_d - h_san), (x_fl_r, cao_d))

    # 2. Dai kin + moc 135 do
    dx1, dy1, dx2, dy2 = -rong_d / 2.0 + bv, bv, rong_d / 2.0 - bv, cao_d - bv
    _ve_moc_dai(b, dx1, dy1, dx2, dy2, tl)

    # 3. Cham thep doc tren, lop 2 (neu co), va duoi
    def _cham_hang(so, phi_c, y_c):
        r_pad = max(float(d["dai"]["phi"]) / 2.0 + phi_c / 2.0, 10.0)
        xa, xb = dx1 + r_pad, dx2 - r_pad
        xs = [(xa + xb) / 2.0] if so <= 1 else [xa + i * (xb - xa) / (so - 1) for i in range(so)]
        for xp in xs:
            b.cham(xp, y_c, phi_c)
        return [(xp, y_c) for xp in xs]

    r_pt = max(float(d["dai"]["phi"]) / 2.0 + float(d["tren"]["phi"]) / 2.0, 10.0)
    r_pb = max(float(d["dai"]["phi"]) / 2.0 + float(d["duoi"]["phi"]) / 2.0, 10.0)
    pts_t1 = _cham_hang(int(d["tren"]["so"]), float(d["tren"]["phi"]), dy2 - r_pt)
    pts_b = _cham_hang(int(d["duoi"]["so"]), float(d["duoi"]["phi"]), dy1 + r_pb)
    pts_t2 = []
    if tren2 is not None:
        y_t2 = dy2 - r_pt - max(25.0, float(d["tren"]["phi"]) / 2.0 + float(tren2["phi"]) / 2.0 + 12.0, m(1.2))
        pts_t2 = _cham_hang(int(tren2["so"]), float(tren2["phi"]), y_t2)

    # 4. Chu thich thep ben phai
    for y_ct, (tag, txt, sh_t) in phai_adj:
        if tag == "tren":
            b.ghi_thep(pts_t1[-2:] if len(pts_t1) > 1 else pts_t1, (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "tren2":
            b.ghi_thep(pts_t2[-2:] if len(pts_t2) > 1 else pts_t2, (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "dai":
            b.ghi_thep([(dx2, cao_d * 0.45)], (gay_x, y_ct), sh_t, txt, "P")
        elif tag == "duoi":
            b.ghi_thep(pts_b[-2:] if len(pts_b) > 1 else pts_b, (gay_x, y_ct), sh_t, txt, "P")

    # 5. Cao do san tren canh trai & dim
    b.cao_do(x_fl_l + m(1.5), cao_d, s_cos, "P")
    pts_trai = _dedup_pts([0.0, cao_d - h_san, cao_d], tol=max(1.0, m(1.5)))
    b.dim(pts_trai, (x_fl_l, x_fl_l - m(8.0)), doc=True)
    b.dim([0.0, cao_d], (x_fl_l, x_fl_l - m(15.0)), doc=True)
    b.dim([-rong_d / 2.0, rong_d / 2.0], (0.0, -m(8.0)), doc=False)


def mat_cat_dam(b, tl, giay, d):
    """Ve chi tiet mat cat dam chu T, ten hinh = d['ten']."""
    _req(d, ["ten"], "mat_cat_dam")
    _ve_mat_cat_dam(b, tl, giay, d, str(d["ten"]))


def dam(b, giay_doc, tl_doc, giay_cat, tl_cat, d):
    """Ve mat dung dam giua 2 truc va mat cat chu T."""
    _req(d, ["ten", "rong", "cao", "h_san", "nhip", "truc", "be_rong_goi",
             "cos", "bv", "tren", "duoi", "dai"], "dam")
    _req_thep(d["tren"], ["so", "phi", "sh"], "tren")
    _req_thep(d["duoi"], ["so", "phi", "sh"], "duoi")
    _req_thep(d["dai"], ["phi", "a", "sh"], "dai")
    tren2 = d.get("tren2")
    if tren2 is not None:
        _req_thep(tren2, ["so", "phi", "sh"], "tren2")
    if not isinstance(d["truc"], (tuple, list)) or len(d["truc"]) != 2:
        raise ValueError("Thieu so lieu: truc phai gom (a, b)")

    m = lambda v: v * tl_doc
    cao_d = float(d["cao"])
    h_san = float(d["h_san"])
    nhip = float(d["nhip"])
    bv = float(d["bv"])
    truc_a, truc_b = d["truc"]
    goi = d["be_rong_goi"]
    g1, g2 = (float(goi[0]), float(goi[1])) if isinstance(goi, (tuple, list)) else (float(goi), float(goi))

    x_ll, x_lr = -g1 / 2.0, g1 / 2.0
    x_rl, x_rr = nhip - g2 / 2.0, nhip + g2 / 2.0
    y_stub = -m(5.0)
    y_dim1 = y_stub - m(8.0)
    y_dim2 = y_stub - m(15.0)
    y_truc_bot = y_stub - m(20.0)
    y_truc_top = cao_d + m(3.0)

    s_t1 = _thep_str(d["tren"]["so"], d["tren"]["phi"])
    s_b = _thep_str(d["duoi"]["so"], d["duoi"]["phi"])
    s_dai = _thep_str(None, d["dai"]["phi"], d["dai"]["a"])
    s_t2 = _thep_str(tren2["so"], tren2["phi"]) if tren2 is not None else None

    # Tinh khung bao mat dung dam
    y_note_t1 = cao_d + m(6.5)
    y_note_t2 = cao_d + m(12.5)
    y_note_dai = cao_d + m(6.5)
    ymax_doc = y_note_t2 + m(4.0) if tren2 is not None else y_note_t1 + m(4.0)

    step_d = max(float(d["dai"]["a"]), m(2.2))
    xmin_doc = min(x_ll - m(4.0), -m(4.5), nhip * 0.25 - m(rong(s_t1, 2.0) + 8.5))
    xmax_doc = max(x_rr + m(11.0),
                   nhip * 0.5 + step_d + m(3.0) + m(rong(s_dai, 2.0) + 8.5),
                   nhip * 0.58 + m(rong(s_b, 2.0) + 8.5),
                   nhip * 0.42 + m(rong(s_t2, 2.0) + 8.5) if s_t2 else 0.0)
    ymin_doc = y_truc_bot - m(8.5)

    _mo_hinh(b, "DẦM %s" % d["ten"], tl_doc, giay_doc, xmin_doc, xmax_doc, ymin_doc, ymax_doc)

    # 1. Duong truc + vong truc 2 dau
    b.truc((0.0, y_truc_bot), (0.0, y_truc_top), str(truc_a), dau="dau")
    b.truc((nhip, y_truc_bot), (nhip, y_truc_top), str(truc_b), dau="dau")

    # 2. Vien be tong dam va goi 2 dau
    b.net([(x_ll, y_stub), (x_ll, cao_d), (x_rr, cao_d), (x_rr, y_stub)], "manh")
    b.net([(x_lr, y_stub), (x_lr, 0.0), (x_rl, 0.0), (x_rl, y_stub)], "manh")
    b.ngat((x_ll, y_stub), (x_lr, y_stub))
    b.ngat((x_rl, y_stub), (x_rr, y_stub))
    # Net day san mo
    b.net([(x_lr, cao_d - h_san), (x_rl, cao_d - h_san)], "manh")

    # 3. Thep tren be moc xuong, thep lop 2 (neu co), thep duoi, 3 dai mau giua nhip
    y_t1 = cao_d - bv
    y_b = bv
    b.net([(x_ll + bv, y_b + 20.0), (x_ll + bv, y_t1), (x_rr - bv, y_t1), (x_rr - bv, y_b + 20.0)], "thep")
    hook_b = min(cao_d - 2.0 * bv, max(12.0 * float(d["duoi"]["phi"]), cao_d * 0.45))
    b.net([(x_ll + bv + 15.0, y_b + hook_b), (x_ll + bv + 15.0, y_b),
           (x_rr - bv - 15.0, y_b), (x_rr - bv - 15.0, y_b + hook_b)], "thep")
    y_t2 = y_t1 - max(25.0, m(1.2))
    if tren2 is not None:
        b.net([(x_ll + bv + 15.0, y_t2), (x_rr - bv - 15.0, y_t2)], "thep")

    # 3 dai mau o giua nhip
    xs_3dai = [nhip * 0.5 - step_d, nhip * 0.5, nhip * 0.5 + step_d]
    for xd in xs_3dai:
        b.net([(xd, y_b), (xd, y_t1)], "dai")

    # 4. Ky hieu cat 1-1
    x_cut = x_lr + (x_rl - x_lr) * 0.30
    b.ky_hieu_cat((x_cut, -m(1.0)), (x_cut, cao_d + m(1.0)), "1", (-1, 0))

    # 5. Chu thich thep (tren, tren2, dai o phia tren; duoi o phia duoi giua 2 goi)
    b.ghi_thep([(nhip * 0.25, y_t1)], (nhip * 0.25, y_note_t1), d["tren"]["sh"], s_t1, "T")
    if tren2 is not None:
        b.ghi_thep([(nhip * 0.38, y_t2)], (nhip * 0.42, y_note_t2), tren2["sh"], s_t2, "P")
    b.ghi_thep([(xd, y_t1 - (y_t1 - y_b) * 0.25) for xd in xs_3dai],
               (nhip * 0.5 + step_d + m(3.0), y_note_dai), d["dai"]["sh"], s_dai, "P")
    b.ghi_thep([(nhip * 0.55, y_b)], (nhip * 0.58, y_stub + m(0.5)), d["duoi"]["sh"], s_b, "P")

    # 6. Dim chieu cao dam ben phai, dim nhip va tong o duoi
    b.dim([0.0, cao_d], (x_rr, x_rr + m(8.0)), doc=True)
    b.dim([0.0, nhip], (y_stub, y_dim1), doc=False)
    b.dim([x_ll, x_rr], (y_stub, y_dim2), doc=False)

    # ---- Hinh 2: Mat cat chu T ----
    _ve_mat_cat_dam(b, tl_cat, giay_cat, d, "MẶT CẮT 1-1")


# ==============================================================================
# 7. BANG THONG KE THEP
# ==============================================================================

def bang_thep(b, x, y, hang):
    """Ve bang thong ke thep tai (x, y) trong hinh dang mo va tra ve tong khoi luong (kg).
    hang: danh sach dict {sh, phi, dai, so_thanh, so_ck} hoac tuple (sh, phi, dai, so_thanh, so_ck).
    """
    if b.h is None:
        raise ValueError("Thieu so lieu: phai goi b.hinh(...) truoc khi goi bang_thep")

    cot = [
        ("Số hiệu", 14),
        ("Ø", 10),
        ("Dài 1 thanh (mm)", 28),
        ("Số thanh", 16),
        ("Số cấu kiện", 20),
        ("Tổng thanh", 19),
        ("Tổng dài (m)", 20),
        ("Khối lượng (kg)", 25),
    ]
    rows = []
    tong_thanh_all = 0
    tong_dai_all = 0.0
    tong_kg_all = 0.0

    for idx, item in enumerate(hang):
        if isinstance(item, dict):
            _req(item, ["sh", "phi", "dai", "so_thanh", "so_ck"], "hang[%d]" % idx)
            sh = str(item["sh"])
            phi = float(item["phi"])
            dai_mm = float(item["dai"])
            so_thanh = int(item["so_thanh"])
            so_ck = int(item["so_ck"])
        elif isinstance(item, (tuple, list)) and len(item) == 5:
            sh = str(item[0])
            phi = float(item[1])
            dai_mm = float(item[2])
            so_thanh = int(item[3])
            so_ck = int(item[4])
        else:
            raise ValueError("Thieu so lieu: hang[%d] phai gom 5 truong (sh, phi, dai, so_thanh, so_ck)" % idx)

        tong_thanh = so_thanh * so_ck
        tong_dai_m = tong_thanh * dai_mm / 1000.0
        kg_m = math.pi * (phi ** 2) / 4.0 * 7850e-6
        kl_kg = tong_dai_m * kg_m

        tong_thanh_all += tong_thanh
        tong_dai_all += tong_dai_m
        tong_kg_all += kl_kg

        rows.append([
            sh,
            "Ø%g" % phi,
            "%g" % dai_mm,
            str(so_thanh),
            str(so_ck),
            str(tong_thanh),
            "%.2f" % tong_dai_m,
            "%.2f" % kl_kg,
        ])

    rows.append([
        "TỔNG", "", "", "", "",
        str(tong_thanh_all),
        "%.2f" % tong_dai_all,
        "%.2f" % tong_kg_all,
    ])

    b.bang(x, y, cot, rows)
    return tong_kg_all


# ==============================================================================
# VI DU MINH HOA 3 TO (MOI SO LIEU DEU LA GIA DINH)
# ==============================================================================

def vi_du():
    """Tao BanVe gom 3 to KC-01, KC-02, KC-03 voi so lieu GIA DINH de kiem tra b.soat()."""
    b = BanVe()

    # ---- TO KC-01: Mat bang mong nha 4000x8000 (tl 75) + bang thep + ghi chu GIA DINH ----
    b.to("KC-01", "Mặt bằng móng nhà 4000x8000 (GIẢ ĐỊNH)")
    # So lieu GIA DINH cho nha pho 4000x8000
    cot_gia_dinh = [
        (x - 110, y - 110, x + 110, y + 110)
        for x in (0, 4000) for y in (0, 4000, 8000)
    ]
    dai_gia_dinh = [
        (x - 450, y - 450, x + 450, y + 450, "Đ1")
        for x in (0, 4000) for y in (0, 4000, 8000)
    ]
    coc_gia_dinh = [
        (x, y, 400, "")
        for x in (0, 4000) for y in (0, 4000, 8000)
    ]
    giang_gia_dinh = [
        # Giang ngang (GIA DINH 220x500)
        (0, -110, 4000, 110, "GM1"),
        (0, 3890, 4000, 4110, "GM1"),
        (0, 7890, 4000, 8110, "GM1"),
        # Giang doc (GIA DINH 220x500)
        (-110, 0, 110, 8000, "GM2"),
        (3890, 0, 4110, 8000, "GM2"),
    ]
    mb_mong = {
        "truc_x": [("1", 0), ("2", 4000)],
        "truc_y": [("A", 0), ("B", 4000), ("C", 8000)],
        "bien": (-110, -110, 4110, 8110),
        "cot": cot_gia_dinh,
        "dai": dai_gia_dinh,
        "giang": giang_gia_dinh,
        "coc": coc_gia_dinh,
        "dim_tren": [-450, 450, 3550, 4450],
        "dim_phai": [-450, 450, 3550, 4450, 7550, 8450],
    }
    mat_bang(b, "MẶT BẰNG MÓNG (GIẢ ĐỊNH)", 75, (20, 35, 165, 285), mb_mong)

    # Bang thong ke thep GIA DINH tren KC-01 (goc tren phai)
    b.hinh("BẢNG THỐNG KÊ THÉP MẪU (GIẢ ĐỊNH)", 1, (170, 145, 348, 285), goc=(259, 215))
    bang_thep(b, 183, 275, [
        {"sh": "1", "phi": 14, "dai": 1000, "so_thanh": 7, "so_ck": 6},   # GIA DINH
        {"sh": "2", "phi": 14, "dai": 1000, "so_thanh": 7, "so_ck": 6},   # GIA DINH
        {"sh": "3", "phi": 20, "dai": 4200, "so_thanh": 6, "so_ck": 3},   # GIA DINH
        {"sh": "4", "phi": 8, "dai": 1460, "so_thanh": 26, "so_ck": 3},   # GIA DINH
    ])

    # Ghi chu GIA DINH tren KC-01 (chua y 15-30 phia phai duoi cho ten ban ve)
    b.hinh(None, 1, (170, 35, 348, 140), goc=(259, 87.5))
    b.ghi_chu(176, 130, [
        "1. MỌI SỐ LIỆU TRONG VÍ DỤ NÀY LÀ GIẢ ĐỊNH.",
        "2. BÊ TÔNG MÓNG, DẦM, CỘT B20 (GIẢ ĐỊNH).",
        "3. BÊ TÔNG LÓT B7.5 DÀY 100 (GIẢ ĐỊNH).",
        "4. THÉP CB400-V CHO Ø>=10, CB240-T CHO Ø<10 (GIẢ ĐỊNH).",
    ])

    # ---- TO KC-02: Dai mong + giang mong (tl 25) ----
    b.to("KC-02", "Chi tiết đài và giằng móng (GIẢ ĐỊNH)")
    dai_gd = {
        "ten": "Đ1",
        "sl": 6,                 # GIA DINH
        "A": 900,                # GIA DINH
        "B": 900,                # GIA DINH
        "lot": 100,              # GIA DINH
        "lot_ra": 100,           # GIA DINH
        "coc": [(0, 0, 400)],    # GIA DINH
        "cot": (-110, -110, 110, 110),  # GIA DINH
        "cos_dinh": -0.600,      # GIA DINH (m)
        "cos_day": -1.300,       # GIA DINH (m)
        "cos_0": 0.000,          # GIA DINH (m)
        "cos_phu": [-0.200],     # GIA DINH (m)
        "bv": 50,                # GIA DINH
        "ngam_coc": 100,         # GIA DINH
        "neo_coc": {"so_ve": 5, "bv": 50, "dai": 500},    # GIA DINH
        "thep_duoi_x": {"phi": 14, "a": 150, "sh": "1"},  # GIA DINH
        "thep_duoi_y": {"phi": 14, "a": 150, "sh": "2"},  # GIA DINH
        "thep_tren_x": {"phi": 12, "a": 150, "sh": "3"},  # GIA DINH
        "thep_tren_y": {"phi": 12, "a": 150, "sh": "4"},  # GIA DINH
        "thep_giua": {"so": 2, "phi": 12, "sh": "5"},     # GIA DINH
        "cot_doc": {"so_moi_mat_x": 2, "so_moi_mat_y": 2, "tong": 4, "phi": 18, "sh": "6", "be": 200, "cho": 600},
        "dai_cot": {"phi": 8, "a": 100, "sh": "7"},       # GIA DINH
    }
    dai_mong(b, 25, [
        (20, 155, 132, 285),     # MB kich thuoc
        (136, 155, 260, 285),    # MB bo tri thep
        (20, 20, 136, 150),      # MC 1-1
        (140, 32, 256, 150),     # MC 2-2
    ], dai_gd)

    gm_gd = {
        "ten": "GM1",
        "rong": 300,             # GIA DINH
        "cao": 500,              # GIA DINH
        "lot": 100,              # GIA DINH
        "lot_ra": 100,           # GIA DINH
        "cos_dinh": -0.600,      # GIA DINH (m)
        "cos_day": -1.200,       # GIA DINH (m)
        "bv": 35,                # GIA DINH
        "tren": {"so": 3, "phi": 20, "sh": "1"},   # GIA DINH
        "duoi": {"so": 3, "phi": 20, "sh": "2"},   # GIA DINH
        "dai": {"phi": 8, "a": 150, "sh": "3"},    # GIA DINH
        "gia": {"so": 2, "phi": 12, "sh": "4"},    # GIA DINH
        "c": {"phi": 8, "a": 400, "sh": "5"},      # GIA DINH
    }
    giang_mong(b, 25, (264, 145, 350, 285), gm_gd)

    b.hinh(None, 1, (264, 35, 350, 140), goc=(307, 87.5))
    b.ghi_chu(267, 130, [
        "- MỌI SỐ LIỆU MÓNG LÀ GIẢ ĐỊNH.",
        "- CHIỀU DÀI NEO NỐI >= 30D.",
    ], h=2.0)

    # ---- TO KC-03: Dam + Cot (mat dung tl 50, cat tl 20) ----
    b.to("KC-03", "Chi tiết dầm và cột (GIẢ ĐỊNH)")
    cot_gd = {
        "ten": "C1",
        "b": 220,                # GIA DINH
        "h": 400,                # GIA DINH
        "bv": 25,                # GIA DINH
        "cos_duoi": "±0.000",    # GIA DINH
        "cos_tren": "+3.600",    # GIA DINH
        "H": 3600,               # GIA DINH
        "h_dam": 400,            # GIA DINH
        "h_san": 120,            # GIA DINH
        "doan_noi": 800,         # GIA DINH
        "nx": 2,                 # GIA DINH
        "ny": 3,                 # GIA DINH
        "phi": 18,               # GIA DINH
        "sh": "1",               # GIA DINH
        "phi_cho": 18,           # GIA DINH
        "sh_cho": "1a",          # GIA DINH
        "dai_thuong": {"phi": 8, "a": 200, "sh": "2"},  # GIA DINH
        "dai_noi": {"phi": 8, "a": 100, "sh": "3"},     # GIA DINH
    }
    cot(b, (20, 130, 108, 285), 50, (112, 130, 195, 285), 20, cot_gd)

    dam_gd = {
        "ten": "D1",
        "rong": 220,             # GIA DINH
        "cao": 400,              # GIA DINH
        "h_san": 120,            # GIA DINH
        "nhip": 4000,            # GIA DINH
        "truc": ("1", "2"),      # GIA DINH
        "be_rong_goi": 220,      # GIA DINH
        "cos": "+3.600",         # GIA DINH
        "bv": 25,                # GIA DINH
        "tren": {"so": 3, "phi": 18, "sh": "1"},   # GIA DINH
        "tren2": {"so": 2, "phi": 16, "sh": "2"},  # GIA DINH
        "duoi": {"so": 3, "phi": 18, "sh": "3"},   # GIA DINH
        "dai": {"phi": 8, "a": 150, "sh": "4"},    # GIA DINH
    }
    dam(b, (20, 20, 175, 125), 50, (180, 32, 275, 125), 20, dam_gd)

    # Ghi chu GIA DINH cho to KC-03 (ben phai tren)
    b.hinh(None, 1, (200, 130, 350, 285), goc=(275, 207.5))
    b.ghi_chu(205, 270, [
        "1. MỌI SỐ LIỆU DẦM, CỘT LÀ GIẢ ĐỊNH.",
        "2. BÊ TÔNG B20, CỐT THÉP CB400-V / CB240-T (GIẢ ĐỊNH).",
        "3. LỚP BẢO VỆ CỘT VÀ DẦM 25 MM (GIẢ ĐỊNH).",
        "4. ĐOẠN NỐI CHỒNG THÉP CỘT 800 MM (GIẢ ĐỊNH).",
    ])

    # ---- TO KC-04: coc khoan nhoi ----
    b.to("KC-04", "Chi tiết cọc khoan nhồi D400 (GIẢ ĐỊNH)")
    coc_nhoi(b, (20, 20, 160, 285), 25, (163, 150, 350, 285), 20, {
        "ten": "D400", "D": 400, "bv": 50, "cos_via_he": -0.200, "cos_dinh_dai": -0.600, "cos_day_dai": -1.300,
        "cos_mui": "CHỜ SỐ LIỆU ĐỊA CHẤT", "ngam_coc": 100, "neo": 500, "noi": "≥30D", "con_ke": "CON KÊ BÊ TÔNG a1500",
        "doan": [(8, 16, "1", 11700), (4, 16, "2", 11700)], "dai": {"phi": 8, "a": 150, "sh": "3"}})
    b.hinh(None, 1, (175, 40, 350, 145), goc=(262.5, 92.5))
    b.bang(180, 138, [("KÝ HIỆU", 25), ("Đ.KÍNH (mm)", 28), ("SỐ LƯỢNG", 25), ("CỐT ĐỈNH (m)", 30), ("CỐT MŨI (m)", 30)], [["C400", "400", "6", "-1.200", "CHỜ SỐ LIỆU"]])
    b.ghi_chu(180, 115, ["- MỌI SỐ LIỆU CỌC LÀ GIẢ ĐỊNH."])

    # ---- TO KC-05: mat bang dam san + cac loai dam ----
    b.to("KC-05", "Mặt bằng dầm sàn tầng 2 (GIẢ ĐỊNH)")
    mat_bang(b, "MẶT BẰNG DẦM SÀN TẦNG 2", 75, (20, 15, 175, 285), {
        "truc_x": [("1", 0), ("2", 4000)], "truc_y": [("A", 0), ("B", 4000), ("C", 8000)], "bien": (-110, -1110, 4110, 8110),
        "cot": cot_gia_dinh,
        "dam": [(-110, -1110, 110, 8110, "DẦM DỌC"), (3890, -1110, 4110, 8110, "DẦM DỌC")] +
               [(-110, y - 110, 4110, y + 110, "DẦM NGANG") for y in (0, 4000, 8000)] +
               [(-110, -1110, 4110, -890, "DẦM BIÊN"), (1890, 4110, 2110, 7890, "DẦM PHỤ")],
        "o_trong": [(110, 4110, 1890, 7890)], "ha_cos": [(2110, 4110, 3890, 5600)],
        "san": (2900, 1900, 600, ["SÀN DÀY 120", "THÉP Ø10a200, 2 LỚP"]),
        "dim_tren": [-110, 110, 1890, 2110, 3890, 4110], "dim_phai": [-1110, -890, -110, 110, 3890, 4110, 7890, 8110]})
    for i, (t, n) in enumerate((("DẦM DỌC", 2), ("DẦM NGANG", 3), ("DẦM PHỤ", 2))):
        g = [(180, 165, 264, 285), (266, 165, 350, 285), (180, 45, 264, 163)][i]
        mat_cat_dam(b, 20, g, {"ten": t, "rong": 220, "cao": 350, "h_san": 120, "cos": "SÀN", "bv": 25,
            "tren": {"so": n, "phi": 18, "sh": "1"}, "duoi": {"so": n, "phi": 18, "sh": "2"}, "dai": {"phi": 6, "a": 150, "sh": "3"}})
    return b


if __name__ == "__main__":
    bv_vd = vi_du()
    print(bv_vd.soat())
