---
name: skill-hp-ket-cau-xd
description: Triển khai hồ sơ bản vẽ kết cấu bê tông cốt thép nhà phố / nhà ở trong AutoCAD theo quy cách bản vẽ kết cấu mẫu của anh Phúc (BV KẾT CẤU MẪU.dwg) - mặt bằng móng, móng băng, định vị cọc, chi tiết đài, giằng, cọc khoan nhồi, hố thang máy, mặt bằng và chi tiết cột, dầm chống thấm, dầm sàn từng tầng, chi tiết dầm, bể phốt, ghi chú vật liệu, thống kê thép; vẽ ngầm bằng accoreconsole, dàn Layout A3, in PDF, tự kiểm. Chỉ vẽ theo kết quả tính của kỹ sư, không tự tính. Dùng khi anh Phúc gọi /skill-hp-ket-cau-xd, hoặc nói "triển khai kết cấu", "vẽ hồ sơ kết cấu", "bản vẽ kết cấu nhà phố", "bộ KC", "vẽ theo mẫu kết cấu", "chi tiết móng cột dầm sàn", "móng băng", "thống kê thép", "bản vẽ lanh tô", kể cả khi không nhắc tên skill.
---

# Hồ sơ kết cấu BTCT nhà phố theo bản mẫu

Ngày viết: 17/12/2026. Nguồn quy cách: `D:\ONLINE BUSINESS\DỰ ÁN TOOLS AUTOCAD\BV KẾT CẤU MẪU.dwg`.

| Cần gì | Đọc file |
|---|---|
| **Công trình công cộng, nhiều khối**: kết cấu khung BTCT nhiều tầng, móng cọc ép | `references/ho_so_mau_cong_cong.md` |
| Quy cách rút từ mẫu: tờ, tỷ lệ, layer, chữ, cách vẽ từng cấu kiện, lỗi của mẫu | `references/quy_cach_mau.md` |
| Mẫu 2: **móng băng**, thép sàn 2 lớp, dầm dài cắt đoạn, lanh tô, thang, **bảng thống kê thép**, khung ghi chú chung, block HP-LIB | `references/quy_cach_mau_2.md` |
| Số liệu phải hỏi trước khi vẽ | `references/so_lieu_dau_vao.md` |
| Danh sách tự kiểm | `references/tu_kiem.md` |
| Vẽ bằng script | `scripts/khung_ve.py` (lõi), `scripts/hinh_ket_cau.py` (móng, cọc, cột, dầm), `scripts/hinh_bo_sung.py` (hố thang máy, bể phốt, thang, lanh tô, thép sàn, dầm gia cường gối) |
| Bộ vẽ thử số liệu GIẢ ĐỊNH (11 tờ) | chạy `scripts/ve_thu.py` để vẽ lại (PDF không đưa lên repo) |

## 0. Nguyên tắc
- **Không tự tính, không tự chọn thép.** Thiếu số liệu thì hỏi; chưa có thì làm tờ "CHỜ SỐ LIỆU". Số liệu trong bản mẫu là của công trình khác, không chép sang.
- Không chép lỗi của mẫu (mục 7 trong `quy_cach_mau.md`): gõ đè kích thước, đai cọc lệch, thiếu chi tiết đài, tên tờ sai tầng.
- Mẫu không ghi số hiệu tiêu chuẩn: ghi theo kỹ sư kết cấu cung cấp, nhắc anh kiểm tra hiệu lực.
- Không mở, không ghi đè file gốc; làm trên bản sao bằng accoreconsole, gọi từ **PowerShell**. Không chiếm AutoCAD, chuột của anh.
- Không vẽ khung tên, không dùng block `GH.A3`; chừa trống dải phải A3 (từ 350 đến 420 mm).
- Không đăng bản vẽ, file mẫu, CTB lên mạng.

## 1. Quy trình
1. **Nhận hồ sơ:** bản kiến trúc + kết quả tính kết cấu. Rà theo `so_lieu_dau_vao.md`, hỏi gộp một lần phần thiếu. Trình bày mặc định **cả Model và Layout**, không hỏi lại.
2. **Lập danh mục tờ** (mục 2), báo anh duyệt. Việc lớn: kiểm tra Antigravity theo CLAUDE.md, giao phần nhập dữ liệu lặp, tự kiểm lại.
3. **Lập bảng thông số** mỗi cấu kiện kèm nguồn (file, trang). Trục, cao độ lấy từ kiến trúc, đọc trên bản sao.
4. **Viết file vẽ của dự án** `ve_<du an>.py` trong thư mục dự án, gọi các hàm ở mục 3. Không sửa script của skill cho riêng một dự án.
5. **Chạy, sửa** đến khi danh sách lỗi trả về rỗng.
6. **Kiểm bằng mắt:** đổi từng PDF ra PNG, xem từng tờ, đối chiếu `tu_kiem.md` và tờ mẫu cùng loại (tọa độ in lại ở `quy_cach_mau.md` mục 1).
7. **Giao:** .dwg vào `02-Ban ve CAD`, PDF vào `03-PDF xuat ban`, tên `YYMMDD - Tên dự án - Địa chỉ`. Báo rõ phần giả định, phần chờ, mục cần kiểm tra.

## 2. Danh mục tờ
Thứ tự nhóm theo mẫu. Đánh số KC-xx và các tờ đánh dấu (*) là **đề xuất**, mẫu không có.

| Số | Tờ | Hàm vẽ |
|---|---|---|
| KC-01 | Danh mục + ghi chú chung kết cấu (*) | `b.ghi_chu`, `b.bang` |
| KC-02 | Mặt bằng định vị cọc + bảng cọc | `mat_bang`, `b.bang` |
| KC-03 | Mặt bằng móng (đài, giằng) | `mat_bang` |
| KC-04.. | Chi tiết từng loại đài + giằng | `dai_mong`, `giang_mong` |
| | Hố thang máy; bể phốt | `ho_thang_may`; `be_phot` |
| | Chi tiết cọc từng loại | `coc_nhoi` |
| | Mặt bằng định vị cột | `mat_bang` |
| | Chi tiết cột từng loại, từng đoạn tầng | `cot` |
| | Mặt bằng dầm chống thấm tầng 1 | `mat_bang` |
| | Mặt bằng dầm sàn từng tầng, mái, tum | `mat_bang` (có `san`, `o_trong`, `ha_cos`) |
| | Mặt bằng thép sàn (*) | `thep_san` |
| | Chi tiết dầm từng tầng | `dam`, `mat_cat_dam`; dầm liên tục có thép gia cường gối, đai dày (*): `dam_goi` |
| | Chi tiết thang bộ, lanh tô (*) | `thang_bo` (mỗi vế 1 lần), `mb_thang`; `lanh_to` |
| cuối | Bảng thống kê thép (*) | `bang_thep` |

Mỗi nhóm mở đầu bằng tờ mặt bằng, theo sau là chi tiết. **Chọn mẫu:** cọc nhồi, thang máy, bể phốt theo mẫu 1; móng băng, thép sàn, lanh tô, thống kê thép theo mẫu 2 (thứ tự tờ, cách đặt tên dầm `D1-1` ở `quy_cach_mau_2.md` mục 1, 3). Script chưa có hàm vẽ móng băng và thép sàn tách 2 lớp: vẽ bằng hàm lõi. Cọc ép: giữ cách trình bày, nội dung theo kỹ sư.

## 3. Dùng script
```python
import sys; sys.path.insert(0, r"C:\Users\ADMIN\.claude\skills\skill-hp-ket-cau-xd\scripts")
from khung_ve import BanVe; from hinh_ket_cau import *; from hinh_bo_sung import *
b = BanVe()
b.to("KC-03", "Mặt bằng móng")
mat_bang(b, "MẶT BẰNG MÓNG", 75, (20, 30, 350, 285), {...})      # mẫu dữ liệu: vi_du() và vi_du_bo_sung()
dwg, pdf, loi = b.xuat(r"<dự án>\02-Ban ve CAD", "261217 - Ten - Dia chi")
```
- Vẽ 1:1 trong Model từ file mẫu `11-Chuan-HP/261208 - Mau HP A3 150.dwt`; chữ, dim Annotative Arial; mỗi hình một viewport khóa tỷ lệ; in bằng `HP-KT-A3.ctb`.
- **Cả Model và Layout:** `xuat()` ra `<tên> - KC-xx.pdf` (in Layout) và `<tên> - Model - KC-xx.pdf` (in Model), hai bản phải giống nhau. Trong Model mỗi tờ, mỗi tỷ lệ là một vùng in A3 không in ra giấy; ghi chú, bảng vẽ ở tỷ lệ 1:1 cũng là một vùng riêng. Chỉ cần Layout: `in_model=False`. In lại bằng tay: lệnh `HPVUNGIN` (`skill_shop_drawing_chung/scripts/hp_model_layout.lsp`).
- Máy khác: đặt biến môi trường `HP_DWT` trỏ tới file mẫu `.dwt` của mình; chồng tờ nhiều tỷ lệ cần `pip install pymupdf`.
- Đã duyệt (anh Phúc, 18/12/2026): mặt bằng 1/50, không vừa A3 thì 1/75; màu, nét layer theo file `.dwt` (không theo `Bang layer chuan HP.csv`).
- `loi` gồm: chữ chồng, hình tràn khung nhìn, khung chồng nhau, lỗi AutoCAD. Rỗng **chưa có nghĩa là đúng**: vẫn phải xem ảnh (máy không bắt được chữ đè nét).
- Hình chưa có hàm: dùng `b.net, b.cn, b.tron, b.cham, b.to_mau, b.ghi_thep, b.dim, b.cao_do, b.truc, b.ky_hieu_cat, b.ngat`.
- Không ghi đè: tên file đã có thì script dừng, đổi ngày ở đầu tên.
- Bố cục A3: vùng vẽ 20–350 x 15–285 mm; tên bản vẽ lớn ở góc dưới phải vùng vẽ.

## 4. Quy ước nhớ nhanh
- Thép đậm nhất, bê tông mảnh, hatch mờ. Mặt cắt: thép cắt là chấm đặc; bê tông không hatch; lót AR-CONC.
- Ghi thép `3Ø22`, `Ø8a150`, số hiệu trong vòng tròn. Cột tô đặc. Cọc: vòng tròn tô 2 góc đối.
- Mặt bằng: trục số dưới, trục chữ trái; dim trục + tổng ở dưới/trái, chi tiết trên/phải.
- Dầm đặt theo tên trên mặt bằng, mỗi tên có một mặt cắt.

## 5. Giới hạn của script (vẽ thử 17–18/12/2026, 11 tờ, số liệu giả định)
- Hàm có trong mẫu: `ho_thang_may`, `be_phot` (bám tờ mẫu). Hàm **[ĐỀ XUẤT]** vì mẫu không có chi tiết: `thang_bo`, `mb_thang`, `lanh_to`, `thep_san`, `dam_goi`. Khi giao bản vẽ, báo anh là cách vẽ đề xuất.
- `thang_bo`: bản thang trơn, gối 2 dầm; kiểm số bậc x cao bậc = chênh cao độ. Thang cốn, thang xương cá, thang 3 vế chưa có.
- `be_phot`: 3 ngăn chữ nhật; bể tròn, bể nhiều ngăn hơn phải vẽ bằng hàm lõi.
- `thep_san`: mỗi ô 1 thanh tiêu biểu mỗi phương; ô hạ cos, ô trống, thép gia cường lỗ mở chưa có.
- `ho_thang_may`: thép ngang vách không vẽ trong đoạn giằng (giống mẫu).
- `cot`: mặt cắt 1-1 ở giữa cột, 2-2 ở đoạn nối thép. Mẫu dùng 1-1 và 2-2 cho **hai đoạn tầng có thép khác nhau**: mỗi đoạn tầng gọi `cot` một lần với tên riêng.
- `dam`: 1 nhịp, thép lớp 2 suốt nhịp. Dầm nhiều nhịp có thép gia cường gối, đai dày: dùng `dam_goi`.
- `mat_bang`: đường dẫn ghi thép sàn đi thẳng lên trên, chọn vị trí vòng tròn để không cắt qua ô khác.
- Kích thước hẹp (100, 110, 220 ở tỷ lệ nhỏ): số có thể chạm đường gióng, kéo tay hoặc bỏ bớt lớp dim.

## 6. Skill liên quan
`skill-hp-kien-truc-xd` (bộ kiến trúc cùng công trình: trục, cao độ, chiều dày bản thang phải khớp) · `skill_mong_coc`, `skill_san_dam_thep` (bản chung, có thống kê thép Excel; khác nhau thì **theo skill này** vì có mẫu của anh) · `skill_cau_thang` · `skill_be_nuoc_ham` · `hp-kct-nha-xuong`, `skill_ket_cau_thep` (kết cấu thép, không dùng cho BTCT) · `hp-cad-tach-bo-mon` (tách phần KC từ file tổng) · `hp-gia-long` (khi anh yêu cầu chuẩn Gia Long thì theo skill đó).
