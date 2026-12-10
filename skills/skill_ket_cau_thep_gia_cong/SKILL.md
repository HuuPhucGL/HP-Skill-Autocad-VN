---
name: skill_ket_cau_thep_gia_cong
description: Vẽ bản vẽ shop gia công kết cấu thép nhỏ trong AutoCAD: mặt đứng, mặt cắt, đánh mã cấu kiện, chi tiết liên kết, ký hiệu hàn, bản mã, lỗ bu lông, bảng thống kê thép (kg tính từ khối lượng riêng/kg/m theo catalogue thép hình); dàn A3 và in thử. Dùng khi anh Phúc hoặc học viên gọi /skill_ket_cau_thep_gia_cong, hoặc nói "shop thép", "bản vẽ gia công sắt", "lan can sắt", "cầu thang sắt", "khung kèo thép", "thống kê thép hình", kể cả khi không nhắc tên skill.
---

# Shop thép gia công (lan can, cầu thang sắt, mái, khung kèo nhỏ)

Ngày viết: 10/12/2026. Ngành: Cơ khí – kết cấu thép. Trạng thái: **đã vẽ thử và in kiểm chứng 10/12/2026 với số liệu GIẢ ĐỊNH** — bản vẽ mẫu: `vi_du/` (PDF), chạy lại: `scripts/ban_ve_mau.py` (thư viện chung ở `skill_shop_drawing_chung/scripts/thu_vien/`). Khi có bộ mẫu duyệt của dự án: thay số liệu, quy ước layer/khung tên theo mẫu và chạy lại.

## 0. Nguyên tắc
- Vẽ trong AutoCAD đang mở **chỉ khi anh/học viên cho phép trong phiên đó**, qua MCP `hp-mcp-autocad` (ToolSearch "autocad" để nạp). Không điều khiển chuột/bàn phím.
- File .dwg khác (bản mẫu, bản cũ) chỉ đọc bằng `accoreconsole` trên **bản sao**, gọi từ PowerShell (không gọi từ Bash). Có sẵn script: `skill_shop_nhom_kinh/scripts/khao_sat_dwg.lsp`, `tach_block.ps1`, `chay_accore.ps1`.
- **Không bịa** số hiệu tiêu chuẩn, điều khoản, khoảng cách bố trí, định mức, đơn giá, tiết diện, thông số thiết bị. Thiếu thì hỏi; số giả định phải ghi rõ "GIẢ ĐỊNH" trên bản vẽ và trong báo cáo.
- Không lưu đè, không xóa bản vẽ gốc; nhắc lưu tên `YYMMDD - Tên dự án - Địa chỉ`.
- Đơn vị mm, vẽ 1:1 trong Model. Chữ font Unicode (Arial/Times New Roman), có dấu đầy đủ. Lời nhắc AutoCAD không dấu.
- Kích thước tự thêm: `ScaleFactor = 1`, cao chữ = 2.5 mm × mẫu số tỷ lệ viewport. Ghi chú dùng `vla-AddText` (căn trái), đặt ngoài hình.

## 1. Hỏi trước khi vẽ
| Mục | Ví dụ / ghi chú | Bắt buộc |
|---|---|---|
| Kích thước tổng thể, vị trí lắp | đo thực tế | Có |
| Tiết diện thép hình/hộp | kỹ sư kết cấu chọn | Có |
| Bảng kg/m từng tiết diện | catalogue nhà sản xuất | Có |
| Sơn/mạ, hoàn thiện |  | Nên có |

## 2. Nguồn mẫu
- Shop thép mẫu đã duyệt của xưởng.
- Catalogue thép hình (không tự đặt kg/m).
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

- Quy ước trình bày học từ bộ hồ sơ TKTC thật (tỷ lệ, chữ, kích thước, hatch, thứ tự tờ theo bộ môn): `skill_shop_drawing_chung/references/quy_uoc_bo_mau_tktc.md`. Đọc trước khi dàn trang để bản vẽ ra giống hồ sơ thực tế.
## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Mặt bằng/mặt đứng bố trí, đánh mã cấu kiện | 1/20–1/50 | KT-BOTRI |
| 2 | Bản vẽ từng cấu kiện: chiều dài cắt, lỗ, bản mã | 1/10 | KT-CAUKIEN |
| 3 | Chi tiết liên kết, ký hiệu hàn | 1/5 | KT-CHITIET |
| 4 | Bảng thống kê: mã, tiết diện, dài, số lượng, kg/m, tổng kg (Excel công thức) | — | KT-BANG |

## 3b. Yêu cầu thể hiện bản vẽ kỹ thuật — nhóm Cơ khí – kết cấu thép gia công

### Nét
- Nét cắt (vật bị mặt cắt đi qua): liền đậm — layer cắt riêng, nét in đậm nhất.
- Nét thấy (vật phía sau mặt cắt / hình chiếu): liền mảnh.
- Nét khuất: `HIDDEN`/`DASHED`; nét trục, tâm: `CENTER`/`DASHDOT`; nét ngắt: zig-zag tay ở chỗ cắt ngắn.
- Mỗi loại nét một layer; độ dày nét in lấy theo file CTB của dự án (không gán cứng trên đối tượng).
- Nét cơ bản đậm, nét kích thước/gạch mặt cắt mảnh, đường tâm `CENTER` cho lỗ và trục đối xứng.

### Hatch vật liệu
- Mặt cắt kim loại: `ANSI31` (thép), chi tiết kề nhau gạch nghiêng ngược chiều hoặc khác khoảng cách; vật liệu phi kim theo mẫu chú thích; tôn mỏng: tô đặc.

### Ký hiệu bắt buộc
- Ký hiệu hàn đầy đủ (kiểu mối, kích thước, phía), độ nhám, dung sai hình học, số vị trí chi tiết (balloon), mã cấu kiện, ký hiệu lỗ bu lông.

### Chú thích, bảng bắt buộc
- Khung tên/bảng kê: vật liệu, số lượng, khối lượng
- Yêu cầu kỹ thuật (xử lý bề mặt, sơn/mạ, nhiệt luyện)
- Bảng thống kê thép/bu lông (Excel công thức)

### Kích thước
- Đủ để chế tạo, không thừa khép kín; kích thước lỗ (n-Ø), khoảng cách lỗ đến mép; chiều dài cắt từng thanh; dung sai khi có yêu cầu lắp ghép.

Tên mẫu hatch/nét là mẫu có sẵn trong AutoCAD; tỷ lệ hatch chỉnh theo tỷ lệ in. Dự án/bản mẫu có quy ước riêng thì theo bản mẫu.

## 4. Dàn trang
- Tờ bố trí riêng, mỗi cấu kiện chính 1 khung.
- Page Setup: `DWG To PDF.pc3`, khổ `ISO_full_bleed_A3_(420.00_x_297.00_MM)` (khổ khác ghi rõ), PlotType Layout, 1:1, mm, CTB của dự án, **CenterPlot = true**.
- Đặt viewport: `vla-AddPViewport` → `ZOOM E` ở PSPACE → `MSpace = true` → `ActivePViewport` → `ZoomCenter` → `CustomScale` → về PSPACE → `DisplayLocked = true`.
- Khung tên: để trống vùng khung tên theo khổ giấy; người dùng tự chèn khung tên của mình sau (không tự vẽ khung, không hỏi chặn việc vẽ).
- **Khi vẽ ngầm bằng accoreconsole (đã chạy thử 10/12/2026):** không có ActiveX nên mọi lệnh `vla-*` (gán Page Setup, AddPViewport…) KHÔNG có tác dụng. Dùng lệnh thuần: `LAYOUT _N`, `MVIEW`, `MSPACE` + `CVPORT` + `ZOOM _C <tâm> <1/25xp>`.
- In Layout ngầm bằng `-PLOT` chi tiết, mỗi câu trả lời 1 dòng trong .scr, đúng thứ tự: `Y` · tên layout · `DWG To PDF.pc3` · khổ giấy · `M` · `L` · `N` · `L` · `1:1` · `0,0` (layout KHÔNG có tùy chọn Center) · `Y` · `monochrome.ctb` · `Y` · `N` · `N` · `N` · đường dẫn pdf · `Y` (lưu page setup) · `Y`.
- Chữ có dấu trong .scr: mã hóa `\U+XXXX`, lưu .scr dạng ASCII. Chạy accoreconsole có giới hạn thời gian (WaitForExit) để không treo khi script sai câu trả lời.
- Kích thước trong file mẫu Annotative: hình tỷ lệ khác (1/5) bị chữ dim to — đổi tỷ lệ chú thích hoặc ghi chữ thường.

## 5. Kiểm chứng
- In thử Layout bằng `-PLOT` (hàm `hp-in-thu` trong `skill_shop_nhom_kinh/scripts/in_thu_layout.lsp`), render PNG bằng pymupdf rồi tự xem. Lệnh `plot_pdf` của MCP chỉ in Model, không dùng để kiểm Layout.
- Soát theo `references/checklist.md`. Báo cáo: đã vẽ gì, số liệu nào là GIẢ ĐỊNH, mục nào cần anh xác nhận, file chưa lưu.

**Chuẩn trình bày bản vẽ kỹ thuật (rút từ chạy thử skill_cau_thang 10/12/2026 — áp dụng cho mọi skill):**
- Mặt cắt phải thể hiện đủ: nét cắt đậm (vật cắt qua), nét thấy mảnh (vật phía sau), cấu tạo từng lớp, dầm/sàn/tường bị cắt, nét ngắt ở chỗ cắt ngắn.
- Hatch vật liệu: BTCT = `ANSI31` (tỷ lệ ~8) chồng `AR-CONC` (~0.6); gạch = `ANSI31` (~15); vữa/cát = `AR-SAND` (~0.6); đá ốp = `ANSI37`. Vẽ biên kín bằng polyline rồi `-HATCH _P <mẫu> <tỷ lệ> <góc> _S <biên>`; `HPASSOC 0`.
- Ghi chú cấu tạo: kiểu gạch chân dòng CUỐI, đường dẫn nối vào đầu gạch chân gần đối tượng, không cắt qua chữ; đặt chữ ở vùng trống sát đối tượng, không kéo đường dẫn chéo qua hình hay qua đường kích thước.
- Cao độ dùng ký hiệu tam giác + đường gạch + số (±0.000, +1.800…). Có ký hiệu mặt cắt (1-1) trên mặt bằng, khớp tên hình cắt.
- Kích thước: chuỗi chi tiết + tổng; số lặp ghi dạng `11x260=2860`. Chi tiết tỷ lệ lớn: vẽ phóng K lần, đặt `DIMLFAC = 1/K` khi ghi dim, cùng viewport với hình 1/25.
- Các hình cách xa nhau trong Model (≥ 1 khung nhìn) để viewport không lọt hình bên cạnh; không đủ chỗ đúng tỷ lệ thì tách thêm tờ (đánh số tờ XX/YY), không thu nhỏ tỷ lệ.
- Ghi rõ dầm/bản/lớp hoàn thiện là GIẢ ĐỊNH khi chưa có hồ sơ kết cấu, vật liệu.
- Script mẫu chạy được hoàn chỉnh: `skill_cau_thang/scripts/vi_du_ve_thang_chu_U.py` (sinh .scr cho accoreconsole: mặt cắt đủ cấu tạo + mặt bằng + chi tiết, 2 tờ A3, in PDF).

Lỗi hay gặp của ngành:
- Chiều dài cắt không trừ khe hàn/bản mã
- Ký hiệu hàn thiếu kích thước mối hàn

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Kết cấu thép – gia công, lắp dựng, nghiệm thu
- Ký hiệu hàn trên bản vẽ

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Cầu thang sắt 1 vế 14 bậc, lan can hộp (tiết diện giảng viên cấp).

**Tiêu chí chấm:**
- Mã cấu kiện thống nhất
- Thống kê kg có công thức
- Chi tiết hàn rõ

## 7b. Tính năng đã kiểm thử thật (10/12/2026)
- Xuất Excel CÓ CÔNG THỨC (openpyxl) và kiểm bằng Excel thật chạy ẩn: `skill_shop_drawing_chung/scripts/thu_vien/xuat_excel.py` + `kiem_excel.ps1` — mẫu: `vi_du/*.xlsx`. kg/m lấy theo catalogue (ô nhập tay).

## 8. Skill liên quan
- `skill_ban_ma_bu_long`
- `skill_ket_cau_thep`
- `skill_cau_thang`
