---
name: skill_san_dam_thep
description: Vẽ bố trí cốt thép sàn và dầm trong AutoCAD theo kết quả tính: mặt bằng thép lớp trên/dưới sàn, trải thép dầm, mặt cắt dầm, đánh số hiệu thép, bảng thống kê thép (chiều dài cắt, số thanh, kg — Excel công thức) nối sang bóc tách. Dùng khi anh Phúc hoặc học viên gọi /skill_san_dam_thep, hoặc nói "thép sàn", "thép dầm", "bố trí cốt thép", "trải thép dầm", "bảng thống kê thép", kể cả khi không nhắc tên skill.
---

# Bố trí thép sàn, dầm

Ngày viết: 10/12/2026. Ngành: Kết cấu. Trạng thái: **đã vẽ thử và in kiểm chứng 10/12/2026 với số liệu GIẢ ĐỊNH** — bản vẽ mẫu: `vi_du/` (PDF), chạy lại: `scripts/ban_ve_mau.py` (thư viện chung ở `skill_shop_drawing_chung/scripts/thu_vien/`). Khi có bộ mẫu duyệt của dự án: thay số liệu, quy ước layer/khung tên theo mẫu và chạy lại.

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
| Kết quả tính thép | kỹ sư | Có |
| Mặt bằng kết cấu, kích thước tiết diện |  | Có |
| Quy định neo, nối, lớp bảo vệ | theo thiết kế | Có |

## 2. Nguồn mẫu
- Hồ sơ kết cấu mẫu đã duyệt; số liệu tính toán do kỹ sư kết cấu cấp (skill không tính kết cấu).
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

- Quy ước trình bày học từ bộ hồ sơ TKTC thật (tỷ lệ, chữ, kích thước, hatch, thứ tự tờ theo bộ môn): `skill_shop_drawing_chung/references/quy_uoc_bo_mau_tktc.md`. Đọc trước khi dàn trang để bản vẽ ra giống hồ sơ thực tế.
- **Dầm sàn nhà nhiều nhịp**: thứ tự tờ, chi tiết phải có, lỗi cần tránh, tự kiểm, rút từ hồ sơ thi công đã thẩm tra: `references/ho_so_mau_cong_cong.md`. Đọc khi làm công trình nhiều khối, nhiều tầng.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Mặt bằng thép sàn lớp dưới/trên | 1/50 | KC-THEPSAN |
| 2 | Trải thép dầm từng trục | 1/50 | KC-THEPDAM |
| 3 | Mặt cắt dầm | 1/20 | KC-MATCAT |
| 4 | Bảng thống kê thép (kg) Excel | — | KC-BANG |

## 3b. Yêu cầu thể hiện bản vẽ kỹ thuật — nhóm Kết cấu

### Nét
- Nét cắt (vật bị mặt cắt đi qua): liền đậm — layer cắt riêng, nét in đậm nhất.
- Nét thấy (vật phía sau mặt cắt / hình chiếu): liền mảnh.
- Nét khuất: `HIDDEN`/`DASHED`; nét trục, tâm: `CENTER`/`DASHDOT`; nét ngắt: zig-zag tay ở chỗ cắt ngắn.
- Mỗi loại nét một layer; độ dày nét in lấy theo file CTB của dự án (không gán cứng trên đối tượng).
- Cốt thép: nét đậm (thanh dọc), đai mảnh hơn; bê tông bao: nét mảnh; trục định vị `CENTER`.

### Hatch vật liệu
- Mặt cắt BTCT: thường để trắng khi thể hiện cốt thép (chỉ viền) hoặc `ANSI31`+`AR-CONC` nhạt theo mẫu; bê tông lót: `AR-CONC`; đất: `EARTH`; cát: `AR-SAND`.

### Ký hiệu bắt buộc
- Số hiệu thép (vòng tròn/khung có số), trục, cao độ, ký hiệu mặt cắt, ký hiệu cấu kiện (C1, D1, S1…), ký hiệu nối/neo.

### Chú thích, bảng bắt buộc
- Bảng thống kê cốt thép (số hiệu, hình dạng, Ø, chiều dài cắt, số thanh, tổng kg — Excel công thức)
- Ghi chú vật liệu (cấp bê tông, nhóm thép), lớp bảo vệ: LẤY TỪ HỒ SƠ KẾT CẤU
- Tên hình + tỷ lệ

### Kích thước
- Định vị cấu kiện theo trục; tiết diện b x h; khoảng cách thép @; chiều dài neo/nối theo thiết kế; cao độ đáy/đỉnh.

Tên mẫu hatch/nét là mẫu có sẵn trong AutoCAD; tỷ lệ hatch chỉnh theo tỷ lệ in. Dự án/bản mẫu có quy ước riêng thì theo bản mẫu.

## 4. Dàn trang
- Mỗi tầng 1–2 tờ.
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
- Số hiệu thép trùng
- Chiều dài cắt không trừ móc

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Kết cấu BTCT – thiết kế, cấu tạo cốt thép

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Sàn tầng điển hình nhà phố (thép giảng viên cấp).

**Tiêu chí chấm:**
- Số hiệu khớp bảng
- kg đúng công thức

## 7b. Tính năng đã kiểm thử thật (10/12/2026)
- Xuất Excel CÓ CÔNG THỨC (openpyxl) và kiểm bằng Excel thật chạy ẩn: `skill_shop_drawing_chung/scripts/thu_vien/xuat_excel.py` + `kiem_excel.ps1` — mẫu: `vi_du/*.xlsx`. kg/m = 0.00617×Ø² (thép 7850 kg/m³).

## 8. Skill liên quan
- `skill_mong_coc`
- `hp-ket-cau`
- `skill_do_boc_khoi_luong_tu_cad`
