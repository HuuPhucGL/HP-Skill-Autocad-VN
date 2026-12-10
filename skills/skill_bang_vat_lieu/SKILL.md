---
name: skill_bang_vat_lieu
description: Lập bảng mã vật liệu hoàn thiện (sàn, tường, trần, đồ gỗ, thiết bị) và gắn ký hiệu vật liệu lên các mặt bằng/khai triển trong AutoCAD; xuất bảng ra Excel có công thức; kèm ảnh mẫu vật liệu nếu có. Dùng khi anh Phúc hoặc học viên gọi /skill_bang_vat_lieu, hoặc nói "bảng vật liệu", "mã vật liệu hoàn thiện", "finish schedule", "ký hiệu vật liệu", "bảng hoàn thiện phòng", kể cả khi không nhắc tên skill.
---

# Bảng vật liệu hoàn thiện và ký hiệu phòng

Ngày viết: 10/12/2026. Ngành: Nội thất. Trạng thái: **đã vẽ thử và in kiểm chứng 10/12/2026 với số liệu GIẢ ĐỊNH** — bản vẽ mẫu: `vi_du/` (PDF), chạy lại: `scripts/ban_ve_mau.py` (thư viện chung ở `skill_shop_drawing_chung/scripts/thu_vien/`). Khi có bộ mẫu duyệt của dự án: thay số liệu, quy ước layer/khung tên theo mẫu và chạy lại.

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
| Danh sách vật liệu | tên, mã nhà cung cấp, màu, quy cách | Có |
| Danh sách phòng + bề mặt | sàn/tường/trần từng phòng | Có |
| Ảnh mẫu vật liệu |  | Nên có |

## 2. Nguồn mẫu
- Bảng vật liệu mẫu đã duyệt của anh (cột, cách đặt mã).
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

- Quy ước trình bày học từ bộ hồ sơ TKTC thật (tỷ lệ, chữ, kích thước, hatch, thứ tự tờ theo bộ môn): `skill_shop_drawing_chung/references/quy_uoc_bo_mau_tktc.md`. Đọc trước khi dàn trang để bản vẽ ra giống hồ sơ thực tế.
## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Đặt quy tắc mã: SÀN-01, TƯỜNG-01, GỖ-01… | — | — |
| 2 | Bảng vật liệu: mã, tên, quy cách, màu, nhà cung cấp, vị trí | A3 | NT-BANG |
| 3 | Bảng hoàn thiện phòng: phòng × sàn/tường/trần/phào | A3 | NT-BANG |
| 4 | Gắn tag mã lên mặt bằng/khai triển | 1/50 | NT-TAG |
| 5 | Xuất Excel có công thức đếm số lần dùng mỗi mã | — | — |

## 3b. Yêu cầu thể hiện bản vẽ kỹ thuật — nhóm Kiến trúc – nội thất – công trình phụ

### Nét
- Nét cắt (vật bị mặt cắt đi qua): liền đậm — layer cắt riêng, nét in đậm nhất.
- Nét thấy (vật phía sau mặt cắt / hình chiếu): liền mảnh.
- Nét khuất: `HIDDEN`/`DASHED`; nét trục, tâm: `CENTER`/`DASHDOT`; nét ngắt: zig-zag tay ở chỗ cắt ngắn.
- Mỗi loại nét một layer; độ dày nét in lấy theo file CTB của dự án (không gán cứng trên đối tượng).
- Tường, cột, sàn bị cắt: nét cắt; đồ đạc, thiết bị, mũi bậc: nét thấy.

### Hatch vật liệu
- BTCT bị cắt: `ANSI31` (≈8) chồng `AR-CONC` (≈0.6).
- Tường gạch bị cắt: `ANSI31` (≈15); tường nhẹ/vách: theo chú thích.
- Vữa, cát, lớp lót: `AR-SAND`; đất tự nhiên: `EARTH`; đá ốp/granite: `ANSI37`; gỗ: `ANSI36` hoặc vân gỗ theo mẫu.
- Kính trên mặt cắt: 2 nét song song không hatch; cách nhiệt/foam: `INSUL` hoặc theo mẫu.
- Mặt bằng lát sàn: hatch lưới theo khổ viên thật, điểm bắt đầu lát ghi rõ.

### Ký hiệu bắt buộc
- Trục định vị (vòng tròn + số/chữ), cao độ tam giác (±0.000), ký hiệu mặt cắt (đường cắt + mũi tên + số hiệu) khớp tên hình cắt.
- Ký hiệu chi tiết trích (vòng tròn + số chi tiết/số tờ), mũi tên lên/xuống thang, hướng mở cửa, ký hiệu vật liệu (tag mã).
- Ký hiệu hướng Bắc trên mặt bằng tổng/mặt bằng tầng 1.

### Chú thích, bảng bắt buộc
- Tên hình + tỷ lệ dưới mỗi hình (VD: MẶT CẮT 1-1 - TL 1/25).
- Ghi chú cấu tạo các lớp (từ trên xuống), vật liệu + độ dày; số GIẢ ĐỊNH ghi rõ.
- Tên phòng + diện tích (mặt bằng); bảng ký hiệu/vật liệu nếu dùng tag.
- Ghi chú chung cuối tờ: căn cứ, mục cần xác nhận.

### Kích thước
- Mặt bằng: 3 tầng kích thước ngoài (chi tiết – trục – tổng), kích thước trong phòng khi cần.
- Mặt cắt/mặt đứng: kích thước cao độ chuỗi + tổng; cao độ các điểm chính.
- Số lặp ghi `n x a = tổng`; dim khép kín, không thừa/thiếu.

Tên mẫu hatch/nét là mẫu có sẵn trong AutoCAD; tỷ lệ hatch chỉnh theo tỷ lệ in. Dự án/bản mẫu có quy ước riêng thì theo bản mẫu.

## 4. Dàn trang
- Bảng đặt trực tiếp trong Layout (paper space), chữ 2.5 mm.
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
- Mã trên bản vẽ không có trong bảng
- Một vật liệu hai mã

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Không có tiêu chuẩn bắt buộc; theo quy ước công ty

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Lập bảng vật liệu cho căn hộ bài tập skill_noi_that_mat_bang, tối thiểu 12 mã.

**Tiêu chí chấm:**
- Mã thống nhất
- Mọi bề mặt có mã
- Excel đếm đúng

## 8. Skill liên quan
- `skill_noi_that_mat_bang`
- `skill_khai_trien_tuong`
