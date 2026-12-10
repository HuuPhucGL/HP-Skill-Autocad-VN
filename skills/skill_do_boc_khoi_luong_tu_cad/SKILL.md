---
name: skill_do_boc_khoi_luong_tu_cad
description: Đo bóc khối lượng từ bản vẽ AutoCAD bằng LISP/MCP: đếm block, đo chiều dài polyline theo layer, diện tích hatch/polyline kín, trừ ô cửa; xuất Excel có công thức, diễn giải từng dòng, làm tròn 2 số lẻ; hỏi định mức trước khi tính. Dùng khi anh Phúc hoặc học viên gọi /skill_do_boc_khoi_luong_tu_cad, hoặc nói "bóc khối lượng từ cad", "đo bóc khối lượng", "đếm block", "tính diện tích từ bản vẽ", "xuất khối lượng excel", kể cả khi không nhắc tên skill.
---

# Đo bóc khối lượng trực tiếp từ bản vẽ

Ngày viết: 10/12/2026. Ngành: Dự toán. Trạng thái: **đã vẽ thử và in kiểm chứng 10/12/2026 với số liệu GIẢ ĐỊNH** — bản vẽ mẫu: `vi_du/` (PDF), chạy lại: `scripts/ban_ve_mau.py` (thư viện chung ở `skill_shop_drawing_chung/scripts/thu_vien/`). Khi có bộ mẫu duyệt của dự án: thay số liệu, quy ước layer/khung tên theo mẫu và chạy lại.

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
| Bản vẽ (bản sao) + quy ước layer |  | Có |
| Phạm vi bóc, hạng mục |  | Có |
| Định mức áp dụng | hỏi anh, không tự giả định | Có |

## 2. Nguồn mẫu
- Mẫu Excel dự toán của anh (khi có); skill `hp-du-toan`, `hp-revit-boc-khoi-luong` để đối chiếu cách trình bày.
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

- Quy ước trình bày học từ bộ hồ sơ TKTC thật (tỷ lệ, chữ, kích thước, hatch, thứ tự tờ theo bộ môn): `skill_shop_drawing_chung/references/quy_uoc_bo_mau_tktc.md`. Đọc trước khi dàn trang để bản vẽ ra giống hồ sơ thực tế.
## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Khảo sát layer, block (khao_sat_dwg.lsp) | — | — |
| 2 | Đếm/đo theo layer, xuất CSV | — | — |
| 3 | Excel: mỗi hạng mục có diễn giải, phần trừ, công thức | — | — |
| 4 | Đánh dấu trên bản vẽ vùng đã bóc (màu tạm, layer riêng) | — | BT-DANHDAU |

## 3b. Yêu cầu thể hiện bản vẽ kỹ thuật — nhóm Thi công – hồ sơ – dự toán

### Nét
- Nét cắt (vật bị mặt cắt đi qua): liền đậm — layer cắt riêng, nét in đậm nhất.
- Nét thấy (vật phía sau mặt cắt / hình chiếu): liền mảnh.
- Nét khuất: `HIDDEN`/`DASHED`; nét trục, tâm: `CENTER`/`DASHDOT`; nét ngắt: zig-zag tay ở chỗ cắt ngắn.
- Mỗi loại nét một layer; độ dày nét in lấy theo file CTB của dự án (không gán cứng trên đối tượng).
- Công trình chính: nét đậm; thiết bị/biện pháp tạm: nét + màu riêng; vùng nguy hiểm/bán kính cẩu: `DASHED`.

### Hatch vật liệu
- Bãi vật liệu, khu lán trại, vùng nguy hiểm: hatch nhạt khác nhau + chú thích; đám mây sửa đổi (hoàn công) không hatch.

### Ký hiệu bắt buộc
- Biển báo an toàn, lối ra vào, hướng xe, vị trí cẩu + bán kính, ký hiệu sửa đổi (tam giác số), cao độ, trục.

### Chú thích, bảng bắt buộc
- Bảng chú giải khu vực/thiết bị
- Bảng sửa đổi (số, nội dung, ngày, căn cứ)
- Excel khối lượng: diễn giải + phần trừ + công thức

### Kích thước
- Định vị thiết bị tạm theo trục công trình; bán kính, khoảng cách an toàn theo thông số thiết bị (không tự đặt).

Tên mẫu hatch/nét là mẫu có sẵn trong AutoCAD; tỷ lệ hatch chỉnh theo tỷ lệ in. Dự án/bản mẫu có quy ước riêng thì theo bản mẫu.

## 4. Dàn trang
- Không cần dàn trang; xuất Excel + PDF đánh dấu vùng bóc.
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
- Đếm block lồng sai
- Polyline không kín → diện tích sai

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Đo bóc khối lượng xây dựng (cần kiểm tra văn bản hướng dẫn hiện hành)

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Bóc tường xây + diện tích trát cho tầng 1 nhà phố bài tập.

**Tiêu chí chấm:**
- Có diễn giải + phần trừ
- Công thức, không số cứng
- Kiểm chứng ngẫu nhiên bằng số đo độc lập

## 7b. Tính năng đã kiểm thử thật (10/12/2026)
- Xuất Excel CÓ CÔNG THỨC (openpyxl) và kiểm bằng Excel thật chạy ẩn: `skill_shop_drawing_chung/scripts/thu_vien/xuat_excel.py` + `kiem_excel.ps1` — mẫu: `vi_du/*.xlsx`. Có diễn giải, phần trừ (SL âm), làm tròn 2 số lẻ.
- Đo/đếm trực tiếp trên file .dwg (bản sao) bằng `skill_shop_drawing_chung/scripts/thu_vien/do_dem.lsp` + `chay_do_dem.py` (diện tích polyline kín, đếm circle/block, diện tích hatch) rồi đối chiếu bảng.

## 8. Skill liên quan
- `hp-du-toan`
- `skill_hoan_cong`
