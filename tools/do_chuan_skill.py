# -*- coding: utf-8 -*-
"""Do skill co dat chuan xuat ban ve ky thuat khong. python do_chuan.py <thu_muc_skills>
Ngay viet: 10/12/2026"""
import sys, os, re
TIEU_CHI = [
 ("Hỏi đầu vào",            r"## 1\. Hỏi trước khi vẽ|Hỏi trước khi vẽ"),
 ("Quy trình có tỷ lệ in",  r"Tỷ lệ in|1/\d+"),
 ("Quy định NÉT riêng ngành",  r"### Nét"),
 ("HATCH vật liệu riêng ngành", r"### Hatch"),
 ("KÝ HIỆU bắt buộc",        r"### Ký hiệu"),
 ("CHÚ THÍCH / bảng bắt buộc", r"### Chú thích"),
 ("Quy tắc KÍCH THƯỚC",      r"### Kích thước"),
 ("Chuẩn trình bày chung",   r"Chuẩn trình bày bản vẽ kỹ thuật"),
 ("In thử kiểm chứng",       r"-PLOT"),
 ("Khung tên do người dùng", r"người dùng tự chèn"),
 ("Không bịa số liệu",       r"Không bịa|không bịa"),
]
def do(d):
    md = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
    ck = os.path.join(d, "references", "checklist.md")
    n_ck = open(ck, encoding="utf-8").read().count("- [ ]") if os.path.exists(ck) else 0
    thieu = [t for t, r in TIEU_CHI if not re.search(r, md)]
    if n_ck < 12: thieu.append(f"Checklist chỉ {n_ck} mục (<12)")
    return thieu
goc = sys.argv[1]; dat = 0; tong = 0
for ten in sorted(os.listdir(goc)):
    if not ten.startswith("skill_") or not os.path.exists(os.path.join(goc, ten, "SKILL.md")): continue
    tong += 1; t = do(os.path.join(goc, ten))
    if t: print(f"CHƯA ĐẠT  {ten}: " + "; ".join(t))
    else: dat += 1
print(f"== ĐẠT {dat}/{tong}")
