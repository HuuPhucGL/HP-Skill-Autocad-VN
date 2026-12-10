# -*- coding: utf-8 -*-
"""Xuat bang Excel CO CONG THUC cho cac skill (so lieu GIA DINH) + kiem tra bang Excel that (COM, chay an).
Cach dung: python xuat_excel.py  -> ban_ve_thu/<skill>/<skill>.xlsx + bao cao kiem tra. Ngay viet: 10/12/2026"""
import os, json, subprocess, math
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
G = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(G, "ban_ve_thu")
VIEN = Border(*(Side(style="thin"),) * 4); DAU = PatternFill("solid", fgColor="DDEBF7")

def so(ws, tieu_de, cot, hang, ghi_chu=(), dinh_dang=None):
    """cot: [(ten, rong)]; hang: list cac dong (gia tri hoac '=cong thuc', {r} = so dong hien tai)."""
    ws["A1"] = tieu_de; ws["A1"].font = Font(bold=True, size=13, name="Times New Roman")
    for j, (t, w) in enumerate(cot, 1):
        c = ws.cell(3, j, t); c.font = Font(bold=True, name="Times New Roman"); c.fill = DAU; c.border = VIEN; c.alignment = Alignment(horizontal="center", wrap_text=True)
        ws.column_dimensions[c.column_letter].width = w
    for i, r in enumerate(hang, 4):
        for j, v in enumerate(r, 1):
            if isinstance(v, str) and v.startswith("="): v = v.replace("{r}", str(i)).replace("{p}", str(i - 1))
            c = ws.cell(i, j, v); c.border = VIEN; c.font = Font(name="Times New Roman")
            if isinstance(v, (int, float)) or (isinstance(v, str) and v.startswith("=")): c.number_format = (dinh_dang or {}).get(j, "0.00")
    y = 4 + len(hang) + 1
    for k, g in enumerate(ghi_chu): ws.cell(y + k, 1, g).font = Font(italic=True, name="Times New Roman")
    return 4, 3 + len(hang)

def tu_bep(wb):
    ws = wb.active; ws.title = "BANG CAT VAN"
    so(ws, "BẢNG CẮT VÁN TỦ BẾP (SỐ LIỆU GIẢ ĐỊNH)", [("MÃ", 8), ("TÊN TẤM", 22), ("DÀI HT (mm)", 12), ("RỘNG HT (mm)", 12), ("TRỪ CHỈ (mm)", 12), ("DÀI CẮT", 10), ("RỘNG CẮT", 10), ("DÀY", 7), ("SL", 6), ("DIỆN TÍCH (m²)", 14)],
       [["T1", "HÔNG TỦ DƯỚI", 720, 600, 1, "=C{r}-E{r}", "=D{r}-E{r}", 17, 8, "=ROUND(F{r}*G{r}*I{r}/1e6,2)"],
        ["T2", "ĐÁY TỦ DƯỚI", 566, 566, 0, "=C{r}-E{r}", "=D{r}-E{r}", 17, 4, "=ROUND(F{r}*G{r}*I{r}/1e6,2)"],
        ["T3", "HÔNG TỦ TRÊN", 700, 333, 0, "=C{r}-E{r}", "=D{r}-E{r}", 17, 8, "=ROUND(F{r}*G{r}*I{r}/1e6,2)"],
        ["T4", "CÁNH TỦ DƯỚI", 718, 598, 2, "=C{r}-E{r}", "=D{r}-E{r}", 17, 6, "=ROUND(F{r}*G{r}*I{r}/1e6,2)"],
        ["", "TỔNG", "", "", "", "", "", "", "=SUM(I4:I7)", "=SUM(J4:J7)"]],
       ["Trừ chỉ dán cạnh theo quy định xưởng (ô E nhập tay, GIẢ ĐỊNH)."], {1: "@", 3: "0", 4: "0", 5: "0", 6: "0", 7: "0", 8: "0", 9: "0"})
    return {"BANG CAT VAN!F4": 719, "BANG CAT VAN!J4": round(719 * 599 * 8 / 1e6, 2), "BANG CAT VAN!I8": 26}

def phu_tai(wb):
    ws = wb.active; ws.title = "PHU TAI"
    so(ws, "BẢNG PHỤ TẢI TĐ-T1 (SỐ LIỆU GIẢ ĐỊNH)", [("LỘ", 6), ("TÊN PHỤ TẢI", 24), ("P (kW)", 9), ("Ks", 7), ("Ptt (kW)", 10), ("cosφ", 7), ("Itt (A)", 10), ("MCB", 12)],
       [["L1", "CHIẾU SÁNG KHÁCH", 0.2, 1, "=ROUND(C{r}*D{r},2)", 0.9, "=ROUND(E{r}*1000/(220*F{r}),2)", "THEO KỸ SƯ"],
        ["L2", "CHIẾU SÁNG NGỦ/WC", 0.15, 1, "=ROUND(C{r}*D{r},2)", 0.9, "=ROUND(E{r}*1000/(220*F{r}),2)", "THEO KỸ SƯ"],
        ["L3", "Ổ CẮM", 2.0, 0.6, "=ROUND(C{r}*D{r},2)", 0.85, "=ROUND(E{r}*1000/(220*F{r}),2)", "THEO KỸ SƯ"],
        ["L4", "BÌNH NÓNG LẠNH", 2.5, 1, "=ROUND(C{r}*D{r},2)", 1, "=ROUND(E{r}*1000/(220*F{r}),2)", "THEO KỸ SƯ"],
        ["", "TỔNG", "=SUM(C4:C7)", "", "=SUM(E4:E7)", "", "=SUM(G4:G7)", ""]],
       ["Hệ số Ks, cosφ là GIẢ ĐỊNH; MCB, tiết diện dây do kỹ sư điện chọn."])
    return {"PHU TAI!E6": 1.2, "PHU TAI!E8": 4.05, "PHU TAI!G7": round(2500 / 220, 2)}

def thep_dam(wb):
    ws = wb.active; ws.title = "THEP DAM D1"
    so(ws, "THỐNG KÊ CỐT THÉP DẦM D1 (SỐ LIỆU GIẢ ĐỊNH)", [("SH", 5), ("HÌNH DẠNG", 12), ("Ø (mm)", 8), ("DÀI CẮT (mm)", 13), ("SỐ THANH", 10), ("TỔNG DÀI (m)", 13), ("KG/M", 9), ("KG", 10)],
       [[1, "THẲNG", 16, 4900, 2, "=ROUND(D{r}*E{r}/1000,2)", "=ROUND(0.00617*C{r}^2,3)", "=ROUND(F{r}*G{r},2)"],
        [2, "THẲNG", 14, 4900, 2, "=ROUND(D{r}*E{r}/1000,2)", "=ROUND(0.00617*C{r}^2,3)", "=ROUND(F{r}*G{r},2)"],
        [3, "ĐAI KÍN", 6, 1100, 30, "=ROUND(D{r}*E{r}/1000,2)", "=ROUND(0.00617*C{r}^2,3)", "=ROUND(F{r}*G{r},2)"],
        ["", "TỔNG", "", "", "", "", "", "=SUM(H4:H6)"]],
       ["kg/m = 0.00617 x Ø² (khối lượng riêng thép 7850 kg/m³). Thép theo hồ sơ kết cấu."], {1: "0", 3: "0", 4: "0", 5: "0", 7: "0.000"})
    kg = lambda d, L, n: round(round(L * n / 1000, 2) * round(0.00617 * d * d, 3), 2)
    return {"THEP DAM D1!G4": 1.58, "THEP DAM D1!H7": round(kg(16, 4900, 2) + kg(14, 4900, 2) + kg(6, 1100, 30), 2)}

def thep_gc(wb):
    ws = wb.active; ws.title = "THEP LC1"
    so(ws, "THỐNG KÊ THÉP LAN CAN LC1 (SỐ LIỆU GIẢ ĐỊNH)", [("MÃ", 6), ("TIẾT DIỆN", 18), ("DÀI (mm)", 10), ("SL", 6), ("KG/M (CATALOGUE)", 16), ("TỔNG KG", 10)],
       [["T1", "HỘP 50x50x1.4", 1100, 2, 2.14, "=ROUND(C{r}*D{r}/1000*E{r},2)"], ["TV", "HỘP 50x50x1.4", 3000, 1, 2.14, "=ROUND(C{r}*D{r}/1000*E{r},2)"],
        ["N", "HỘP 20x20x1.0", 1000, 24, 0.6, "=ROUND(C{r}*D{r}/1000*E{r},2)"], ["", "TỔNG", "", "", "", "=SUM(F4:F6)"]],
       ["kg/m lấy theo catalogue nhà sản xuất (ô E nhập tay, GIẢ ĐỊNH)."], {3: "0", 4: "0"})
    return {"THEP LC1!F9": None, "THEP LC1!F7": round(1.1 * 2 * 2.14 + 3 * 2.14 + 24 * 0.6, 2)}

def dao_dap(wb):
    ws = wb.active; ws.title = "DAO DAP"
    z = [[5.2, 5.4, 5.7, 5.9], [5.1, 5.3, 5.6, 5.8], [4.9, 5.2, 5.4, 5.6]]
    ws["A1"] = "KHỐI LƯỢNG ĐÀO ĐẮP - LƯỚI Ô VUÔNG 10M (SỐ LIỆU GIẢ ĐỊNH)"; ws["A1"].font = Font(bold=True, size=13, name="Times New Roman")
    ws["A2"] = "CAO ĐỘ THIẾT KẾ"; ws["C2"] = 5.40; ws["E2"] = "CẠNH Ô (m)"; ws["F2"] = 10
    hang = []
    for j in range(2):
        for i in range(3):
            pts = [z[j][i], z[j][i + 1], z[j + 1][i], z[j + 1][i + 1]]
            hang.append(["Ô %d" % (j * 3 + i + 1)] + pts + ["=$F$2^2", "=ROUND($C$2-AVERAGE(B{r}:E{r}),3)", "=ROUND(MAX(G{r},0)*F{r},2)", "=ROUND(MAX(-G{r},0)*F{r},2)"])
    hang.append(["TỔNG", "", "", "", "", "=SUM(F4:F9)", "", "=SUM(H4:H9)", "=SUM(I4:I9)"])
    so(ws, ws["A1"].value, [("Ô", 8), ("Z1", 8), ("Z2", 8), ("Z3", 8), ("Z4", 8), ("DIỆN TÍCH (m²)", 14), ("H TB THI CÔNG (m)", 16), ("ĐẮP (m³)", 11), ("ĐÀO (m³)", 11)], hang,
       ["Phương pháp lưới ô vuông, cao độ thi công TB = Ztk - TB 4 đỉnh (gần đúng cho ô vừa đào vừa đắp)."], {7: "0.000"})
    ws["A2"] = "CAO ĐỘ THIẾT KẾ"; ws["C2"] = 5.40; ws["E2"] = "CẠNH Ô (m)"; ws["F2"] = 10
    dap = dao = 0
    for j in range(2):
        for i in range(3):
            h = round(5.40 - (z[j][i] + z[j][i + 1] + z[j + 1][i] + z[j + 1][i + 1]) / 4, 3); dap += round(max(h, 0) * 100, 2); dao += round(max(-h, 0) * 100, 2)
    return {"DAO DAP!H10": round(dap, 2), "DAO DAP!I10": round(dao, 2), "DAO DAP!F10": 600}

def boc_tuong(wb):
    ws = wb.active; ws.title = "KHOI LUONG"
    so(ws, "KHỐI LƯỢNG TƯỜNG XÂY TẦNG 1 (SỐ LIỆU GIẢ ĐỊNH - ĐỊNH MỨC HỎI ANH)", [("STT", 5), ("HẠNG MỤC", 22), ("DIỄN GIẢI", 30), ("DÀI (m)", 9), ("CAO (m)", 9), ("DÀY (m)", 9), ("SL", 6), ("KL (m³)", 10)],
       [[1, "TƯỜNG 220 TRỤC A", "9.00 x 3.60 x 0.22", 9, 3.6, 0.22, 1, "=ROUND(D{r}*E{r}*F{r}*G{r},2)"],
        [2, "TƯỜNG 220 TRỤC 1", "5.00 x 3.60 x 0.22", 5, 3.6, 0.22, 1, "=ROUND(D{r}*E{r}*F{r}*G{r},2)"],
        ["", "TRỪ CỬA Đ1", "-1.80 x 2.40 x 0.22", 1.8, 2.4, 0.22, -1, "=ROUND(D{r}*E{r}*F{r}*G{r},2)"],
        ["", "TỔNG", "", "", "", "", "", "=SUM(H4:H6)"]], ["Có diễn giải, phần trừ ghi riêng, làm tròn 2 số lẻ."], {1: "0", 7: "0"})
    return {"KHOI LUONG!H6": -0.95, "KHOI LUONG!H7": round(7.13 + 3.96 - 0.95, 2)}

def gauss(wb):
    ws = wb.active; ws.title = "GAUSS"
    P = [(0, 0), (12, 0), (12.5, 8), (12.2, 20), (0, 20.5), (-0.3, 9)]
    hang = [[i + 1, x, y, "=B{r}*C%d-B%d*C{r}" % ((5 + i) if i < len(P) - 1 else 4, (5 + i) if i < len(P) - 1 else 4)] for i, (x, y) in enumerate(P)]
    hang.append(["", "", "DIỆN TÍCH (m²)", "=ROUND(ABS(SUM(D4:D9))/2,2)"])
    so(ws, "DIỆN TÍCH THỬA TỪ TỌA ĐỘ - CÔNG THỨC GAUSS (SỐ LIỆU GIẢ ĐỊNH)", [("ĐỈNH", 6), ("X (m)", 10), ("Y (m)", 16), ("Xi*Yi+1 - Xi+1*Yi", 18)], hang,
       ["Đối chiếu với diện tích polyline trong AutoCAD (lệnh AREA / LISP)."], {1: "0", 2: "0.000", 3: "0.000"})
    A = abs(sum(P[i][0] * P[(i + 1) % 6][1] - P[(i + 1) % 6][0] * P[i][1] for i in range(6))) / 2
    return {"GAUSS!D10": 252.33}

def co_cau(wb):
    ws = wb.active; ws.title = "CO CAU"
    so(ws, "BẢNG CƠ CẤU SỬ DỤNG ĐẤT (SỐ LIỆU GIẢ ĐỊNH)", [("LOẠI ĐẤT", 22), ("DIỆN TÍCH (m²)", 14), ("TỶ LỆ (%)", 10)],
       [["ĐẤT Ở (40 LÔ x 100)", "=40*100", "=ROUND(B{r}/B$7*100,2)"], ["ĐẤT GIAO THÔNG", 1300, "=ROUND(B{r}/B$7*100,2)"], ["ĐẤT CÂY XANH", 700, "=ROUND(B{r}/B$7*100,2)"], ["TỔNG", "=SUM(B4:B6)", "=SUM(C4:C6)"]])
    return {"CO CAU!B7": 6000, "CO CAU!C4": 66.67}

def cay(wb):
    ws = wb.active; ws.title = "THONG KE CAY"
    so(ws, "THỐNG KÊ CÂY XANH (SỐ LIỆU GIẢ ĐỊNH)", [("KÝ HIỆU", 9), ("TÊN CÂY", 18), ("QUY CÁCH", 26), ("ĐƠN VỊ", 8), ("SỐ LƯỢNG", 10)],
       [["C1", "CÂY BÓNG MÁT", "H=3-4M", "CÂY", 3], ["C2", "CÂY BỤI", "H=0.6M", "CÂY", 6], ["TC", "THẢM CỎ", "CỎ LÁ GỪNG", "M²", "=ROUND(2.8*3.5,2)"]],
       ["Số lượng lấy từ đếm block trong bản vẽ; diện tích thảm từ hatch."], {5: "0.00"})
    return {"THONG KE CAY!E6": 9.8}

SPECS = {"skill_tu_bep_tu_ao": tu_bep, "skill_dien_o_cam_tu_dien": phu_tai, "skill_san_dam_thep": thep_dam, "skill_ket_cau_thep_gia_cong": thep_gc,
         "skill_san_nen": dao_dap, "skill_do_boc_khoi_luong_tu_cad": boc_tuong, "skill_trich_do_thua_dat": gauss, "skill_quy_hoach_phan_lo": co_cau, "skill_trong_cay": cay}

if __name__ == "__main__":
    kq = {}
    for ten, f in SPECS.items():
        wb = Workbook(); mong = {k: v for k, v in f(wb).items() if v is not None}
        p = os.path.join(OUT, ten, ten + ".xlsx"); os.makedirs(os.path.dirname(p), exist_ok=True); wb.save(p); kq[p] = mong
    json.dump(kq, open(os.path.join(OUT, "excel_mong_doi.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("da tao", len(kq), "file")
