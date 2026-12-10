---
name: skill_kenh_muong
description: Vẽ hồ sơ kênh mương trong AutoCAD: bình đồ tuyến kênh, trắc dọc (cao độ đáy, mực nước, bờ), mặt cắt ngang điển hình và từng cọc, chi tiết cống điều tiết, bậc nước; dàn khổ theo mẫu và in thử. Dùng khi anh Phúc hoặc học viên gọi /skill_kenh_muong, hoặc nói "vẽ kênh mương", "trắc dọc kênh", "mặt cắt kênh", "cống điều tiết", "thủy lợi nội đồng", kể cả khi không nhắc tên skill.
---

# Kênh mương, cống điều tiết

Ngày viết: 10/12/2026. Ngành: Thủy lợi. Trạng thái: **khung quy trình, chưa vẽ thử trên bộ mẫu duyệt** (skill_cau_thang đã chạy thử ngầm 10/12/2026 với số liệu giả định) — khi có bộ mẫu, chạy thử và bổ sung bài học vào mục 3.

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
| Số liệu khảo sát địa hình (điểm đo X, Y, Z dạng .csv/.txt hoặc .dwg) | hệ tọa độ VN-2000, kinh tuyến trục | Có |
| Mặt cắt kênh thiết kế | bề rộng đáy, hệ số mái, kết cấu lót (kỹ sư cấp) | Có |
| Cao độ đáy, mực nước thiết kế |  | Có |
| Vị trí công trình trên kênh | cống, cầu máng, bậc nước | Có |

## 2. Nguồn mẫu
- Hồ sơ kênh mẫu đã duyệt.
- Phần mềm chuyên dụng (Civil 3D, Nova…) nếu dự án dùng: skill chỉ vẽ/trình bày trong AutoCAD, tính toán thiết kế lấy từ kỹ sư phụ trách.
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Bình đồ tuyến kênh, cọc, công trình | 1/1000 | TL-BINHDO |
| 2 | Trắc dọc: đáy, mực nước, bờ kênh, đất tự nhiên | theo mẫu | TL-TRACDOC |
| 3 | Mặt cắt ngang điển hình + từng cọc | 1/100 | TL-MATCAT |
| 4 | Chi tiết cống điều tiết/bậc nước | 1/50 | TL-CHITIET |

## 4. Dàn trang
- Như hồ sơ tuyến: bình đồ, trắc dọc, trắc ngang, chi tiết.
- Page Setup: `DWG To PDF.pc3`, khổ `ISO_full_bleed_A3_(420.00_x_297.00_MM)` (khổ khác ghi rõ), PlotType Layout, 1:1, mm, CTB của dự án, **CenterPlot = true**.
- Đặt viewport: `vla-AddPViewport` → `ZOOM E` ở PSPACE → `MSpace = true` → `ActivePViewport` → `ZoomCenter` → `CustomScale` → về PSPACE → `DisplayLocked = true`.
- Khung tên: dùng khung của anh/khách khi có; chưa có thì hỏi, không tự vẽ khung mới.
- **Khi vẽ ngầm bằng accoreconsole (đã chạy thử 10/12/2026):** không có ActiveX nên mọi lệnh `vla-*` (gán Page Setup, AddPViewport…) KHÔNG có tác dụng. Dùng lệnh thuần: `LAYOUT _N`, `MVIEW`, `MSPACE` + `CVPORT` + `ZOOM _C <tâm> <1/25xp>`.
- In Layout ngầm bằng `-PLOT` chi tiết, mỗi câu trả lời 1 dòng trong .scr, đúng thứ tự: `Y` · tên layout · `DWG To PDF.pc3` · khổ giấy · `M` · `L` · `N` · `L` · `1:1` · `0,0` (layout KHÔNG có tùy chọn Center) · `Y` · `monochrome.ctb` · `Y` · `N` · `N` · `N` · đường dẫn pdf · `Y` (lưu page setup) · `Y`.
- Chữ có dấu trong .scr: mã hóa `\U+XXXX`, lưu .scr dạng ASCII. Chạy accoreconsole có giới hạn thời gian (WaitForExit) để không treo khi script sai câu trả lời.
- Kích thước trong file mẫu Annotative: hình tỷ lệ khác (1/5) bị chữ dim to — đổi tỷ lệ chú thích hoặc ghi chữ thường.

## 5. Kiểm chứng
- In thử Layout bằng `-PLOT` (hàm `hp-in-thu` trong `skill_shop_nhom_kinh/scripts/in_thu_layout.lsp`), render PNG bằng pymupdf rồi tự xem. Lệnh `plot_pdf` của MCP chỉ in Model, không dùng để kiểm Layout.
- Soát theo `references/checklist.md`. Báo cáo: đã vẽ gì, số liệu nào là GIẢ ĐỊNH, mục nào cần anh xác nhận, file chưa lưu.

Lỗi hay gặp của ngành:
- Mực nước cao hơn bờ kênh
- Dốc đáy ngược chiều chảy

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Thiết kế kênh tưới tiêu, công trình thủy lợi

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Kênh 300 m, 1 cống điều tiết (số liệu giảng viên cấp).

**Tiêu chí chấm:**
- Trắc dọc đúng chiều chảy
- Mặt cắt khớp
- Chi tiết cống rõ

## 8. Skill liên quan
- `skill_tuyen_duong`
- `skill_tram_bom`
