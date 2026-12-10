---
name: skill_trong_cay
description: Vẽ mặt bằng bố trí cây trong AutoCAD (cây bóng mát, cây bụi, thảm cỏ), ký hiệu từng loại, tự đếm số lượng và lập bảng thống kê cây theo chủng loại, quy cách; xuất Excel; dàn A3. Dùng khi anh Phúc hoặc học viên gọi /skill_trong_cay, hoặc nói "bố trí cây", "trồng cây", "thống kê cây", "bảng cây xanh", "mặt bằng cây xanh", kể cả khi không nhắc tên skill.
---

# Bố trí và thống kê cây trồng

Ngày viết: 10/12/2026. Ngành: Cảnh quan. Trạng thái: **khung quy trình, chưa vẽ thử trên bộ mẫu duyệt** (skill_cau_thang đã chạy thử ngầm 10/12/2026 với số liệu giả định) — khi có bộ mẫu, chạy thử và bổ sung bài học vào mục 3.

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
| Mặt bằng sân vườn | từ skill_san_vuon | Có |
| Danh mục cây | tên, quy cách cao, đường kính tán, bầu | Có |
| Mật độ trồng thảm/bụi | theo đơn vị cung cấp cây | Có |

## 2. Nguồn mẫu
- Thư viện block ký hiệu cây đã thống nhất (mỗi loại 1 block, có thuộc tính tên/quy cách).
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Tạo/nạp block cây có thuộc tính | — | CQ-CAY |
| 2 | Đặt cây bóng mát, cây bụi; hatch thảm cỏ, thảm hoa | 1/100 | CQ-CAY, CQ-THAM |
| 3 | Đếm block theo tên + đo diện tích thảm | — | — |
| 4 | Bảng thống kê: ký hiệu, tên, quy cách, đơn vị, số lượng (Excel công thức) | A3 | CQ-BANG |

Lưu ý kỹ thuật:
- Đếm bằng LISP theo tên block; diện tích thảm lấy từ hatch, làm tròn 2 số lẻ.

## 4. Dàn trang
- Mặt bằng 1/100 + bảng thống kê cùng tờ nếu đủ chỗ.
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
- Cây đặt đè đường ống/móng
- Bảng đếm sai vì block bị explode

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Khoảng cách cây với công trình ngầm, đường dây (theo quy định địa phương)

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Trồng cây cho sân bài tập skill_san_vuon, ít nhất 5 loại cây, 1 thảm cỏ.

**Tiêu chí chấm:**
- Ký hiệu rõ
- Số lượng khớp bản vẽ
- Quy cách đủ

## 8. Skill liên quan
- `skill_san_vuon`
- `skill_tuoi_cay`
