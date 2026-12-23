---
name: skill_shop_drawing_chung
description: Quy trình chung để làm mọi loại shop drawing trong AutoCAD (rút từ skill nhôm kính): lấy mẫu từ bản đã duyệt, tách block, đọc điểm căn từ dim, xử lý bản vẽ phóng tỷ lệ, ghép vào hình, dim số thật, dàn 1 trang A3 nhiều viewport, in thử kiểm chứng. Dùng khi anh Phúc hoặc học viên gọi /skill_shop_drawing_chung, hoặc nói "shop drawing", "bản vẽ shop", "quy trình shop", "triển khai shop", "làm shop theo mẫu", kể cả khi không nhắc tên skill.
---

# Khung quy trình shop drawing chung

Ngày viết: 10/12/2026. Ngành: Hồ sơ – dạy học. Trạng thái: **đã vẽ thử và in kiểm chứng 10/12/2026 với số liệu GIẢ ĐỊNH** — bản vẽ mẫu: `vi_du/` (PDF), chạy lại: `scripts/ban_ve_mau.py` (thư viện chung ở `skill_shop_drawing_chung/scripts/thu_vien/`). Khi có bộ mẫu duyệt của dự án: thay số liệu, quy ước layer/khung tên theo mẫu và chạy lại.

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
| Bản shop mẫu đã duyệt |  | Có |
| Hạng mục cần làm |  | Có |

## 2. Nguồn mẫu
- Toàn bộ script của `skill_shop_nhom_kinh/scripts`.
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

- Quy ước trình bày học từ bộ hồ sơ TKTC thật (tỷ lệ, chữ, kích thước, hatch, thứ tự tờ theo bộ môn): `skill_shop_drawing_chung/references/quy_uoc_bo_mau_tktc.md`. Đọc trước khi dàn trang để bản vẽ ra giống hồ sơ thực tế.
- **Tổ chức trọn bộ hồ sơ công trình công cộng nhiều khối**: thứ tự tờ, chi tiết phải có, lỗi cần tránh, tự kiểm, rút từ hồ sơ thi công đã thẩm tra: `references/ho_so_mau_cong_cong.md`. Đọc khi làm công trình nhiều khối, nhiều tầng.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Khảo sát mẫu (khao_sat_dwg.lsp) | — | — |
| 2 | Tách block, xem trước (tach_block.ps1) | — | — |
| 3 | Kiểm tra DIMLFAC/LinearScaleFactor | — | — |
| 4 | Đọc điểm căn (doc_dim_block.lsp), ghép hình | — | — |
| 5 | Dàn trang + in thử (in_thu_layout.lsp) | — | — |

## 3b. Yêu cầu thể hiện bản vẽ kỹ thuật — nhóm Hồ sơ – dạy học

### Nét
- Nét cắt (vật bị mặt cắt đi qua): liền đậm — layer cắt riêng, nét in đậm nhất.
- Nét thấy (vật phía sau mặt cắt / hình chiếu): liền mảnh.
- Nét khuất: `HIDDEN`/`DASHED`; nét trục, tâm: `CENTER`/`DASHDOT`; nét ngắt: zig-zag tay ở chỗ cắt ngắn.
- Mỗi loại nét một layer; độ dày nét in lấy theo file CTB của dự án (không gán cứng trên đối tượng).

### Hatch vật liệu
- Theo skill ngành của bài/hạng mục; soát đúng mẫu hatch vật liệu từng ngành (mục 3b của skill tương ứng).

### Ký hiệu bắt buộc
- Theo skill ngành tương ứng; soát ký hiệu mặt cắt, cao độ, trục, chi tiết trích.

### Chú thích, bảng bắt buộc
- Phiếu nhận xét/danh sách vấn đề: số, vị trí (ảnh), tiêu chí, đề xuất

### Kích thước
- Theo skill ngành tương ứng.

Tên mẫu hatch/nét là mẫu có sẵn trong AutoCAD; tỷ lệ hatch chỉnh theo tỷ lệ in. Dự án/bản mẫu có quy ước riêng thì theo bản mẫu.

## 4. Dàn trang
- Theo skill_shop_nhom_kinh mục 4.
- Page Setup: `DWG To PDF.pc3`, khổ `ISO_full_bleed_A3_(420.00_x_297.00_MM)` (khổ khác ghi rõ), PlotType Layout, 1:1, mm, CTB của dự án, **CenterPlot = true**.
- Đặt viewport: `vla-AddPViewport` → `ZOOM E` ở PSPACE → `MSpace = true` → `ActivePViewport` → `ZoomCenter` → `CustomScale` → về PSPACE → `DisplayLocked = true`.
- Khung tên: để trống vùng khung tên theo khổ giấy; người dùng tự chèn khung tên của mình sau (không tự vẽ khung, không hỏi chặn việc vẽ).
- **Khi vẽ ngầm bằng accoreconsole (đã chạy thử 10/12/2026):** không có ActiveX nên mọi lệnh `vla-*` (gán Page Setup, AddPViewport…) KHÔNG có tác dụng. Dùng lệnh thuần: `LAYOUT _N`, `MVIEW`, `MSPACE` + `CVPORT` + `ZOOM _C <tâm> <1/25xp>`.
- In Layout ngầm bằng `-PLOT` chi tiết, mỗi câu trả lời 1 dòng trong .scr, đúng thứ tự: `Y` · tên layout · `DWG To PDF.pc3` · khổ giấy · `M` · `L` · `N` · `L` · `1:1` · `0,0` (layout KHÔNG có tùy chọn Center) · `Y` · `monochrome.ctb` · `Y` · `N` · `N` · `N` · đường dẫn pdf · `Y` (lưu page setup) · `Y`.
- Chữ có dấu trong .scr: mã hóa `\U+XXXX`, lưu .scr dạng ASCII. Chạy accoreconsole có giới hạn thời gian (WaitForExit) để không treo khi script sai câu trả lời.
- Kích thước trong file mẫu Annotative: hình tỷ lệ khác (1/5) bị chữ dim to — đổi tỷ lệ chú thích hoặc ghi chữ thường.

### Trình bày cả Model và Layout (mặc định của anh Phúc từ 23/12/2026, không hỏi lại)
- **Một hình gốc, hai cách in.** Hình vẽ 1:1 trong Model đúng một lần. Mỗi tờ có một **vùng in A3** trong Model (rộng 420 x tỷ lệ, cao 297 x tỷ lệ); hình đặt trong vùng in đúng vị trí như trên giấy. Khung nhìn của Layout nhìn vào chính vùng in đó, nên sửa hình trong Model thì Layout đổi theo.
- Đường bao vùng in nằm trên layer `DefPoints` (không in ra giấy), chỉ để định vị, **không phải khung tên**. Vùng khung tên để trống ở cả hai nơi.
- **Tờ có nhiều tỷ lệ:** mỗi tỷ lệ một vùng in, cùng số tờ, đặt cạnh nhau. Không phóng hình để ép về một tỷ lệ. In từ Model bằng tay thì mỗi vùng ra một trang; script `khung_ve.py` tự chồng các trang đó thành một tờ hoàn chỉnh.
- Trước khi in từ Model phải đặt tỷ lệ chú thích (`CANNOSCALE`) bằng tỷ lệ vùng in, nếu không chữ và kích thước Annotative ra sai cỡ.
- Vẽ bằng script: `skill-hp-ket-cau-xd/scripts/khung_ve.py`, hàm `xuat()` tự ra PDF từ Layout và từ Model.
- Vẽ tay: `APPLOAD` file `scripts/hp_model_layout.lsp`, có 3 lệnh:

| Lệnh | Công dụng |
|---|---|
| `HPVUNG` | Đặt vùng in trong Model: nhập số tờ, tỷ lệ, bấm góc dưới trái |
| `HPVUNGLAY` | Sinh Layout có khung nhìn khóa tỷ lệ từ các vùng in; Layout đã có thì bỏ qua |
| `HPVUNGIN` | In mọi vùng in trong Model ra PDF A3, đặt cạnh file .dwg |

- Kiểm: in cả hai cách rồi so từng tờ; phải trùng hình, cỡ chữ, tỷ lệ. Đã thử ngầm trên AutoCAD 2023 với 11 tờ kết cấu số liệu giả định; chưa thử trên AutoCAD có giao diện.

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
- Thu nhỏ block phóng 10x làm dim sai
- Kiểm Layout bằng plot_pdf của MCP

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Theo bộ môn của hạng mục

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Làm lại skill nhôm kính cho 1 cửa sổ 2 cánh.

**Tiêu chí chấm:**
- Đúng 5 bước
- Có in thử

## 8. Skill liên quan
- `skill_shop_nhom_kinh`
- `skill_cua_go_cua_thep`
