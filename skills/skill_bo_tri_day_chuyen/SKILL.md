---
name: skill_bo_tri_day_chuyen
description: Vẽ mặt bằng bố trí công nghệ nhà xưởng trong AutoCAD: lưới trục, máy móc (block theo kích thước catalogue), luồng vật liệu, lối đi, khu kho, vị trí cấp điện/khí/nước cho từng máy, bảng danh mục thiết bị; dàn A3/A1. Dùng khi anh Phúc hoặc học viên gọi /skill_bo_tri_day_chuyen, hoặc nói "bố trí dây chuyền", "layout nhà xưởng", "mặt bằng máy móc", "bố trí thiết bị sản xuất", "luồng sản xuất", kể cả khi không nhắc tên skill.
---

# Mặt bằng bố trí dây chuyền, máy móc

Ngày viết: 10/12/2026. Ngành: Công nghiệp. Trạng thái: **khung quy trình, chưa vẽ thử trên bộ mẫu duyệt** (skill_cau_thang đã chạy thử ngầm 10/12/2026 với số liệu giả định) — khi có bộ mẫu, chạy thử và bổ sung bài học vào mục 3.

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
| Danh mục máy + kích thước + nhu cầu điện/khí/nước | catalogue | Có |
| Quy trình sản xuất (thứ tự công đoạn) |  | Có |
| Mặt bằng nhà xưởng |  | Có |
| Yêu cầu lối đi, xe nâng |  | Nên có |

## 2. Nguồn mẫu
- Layout xưởng mẫu; block máy từ catalogue hãng.
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Lưới trục, cột, cửa xưởng | 1/100–1/200 | CN-NEN |
| 2 | Đặt máy theo luồng công đoạn, đánh số thiết bị | — | CN-MAY |
| 3 | Lối đi, vạch sơn, khu kho, mũi tên luồng vật liệu | — | CN-LOIDI |
| 4 | Điểm cấp năng lượng từng máy | — | CN-DIEMCAP |
| 5 | Bảng danh mục thiết bị (đếm block) | — | CN-BANG |

## 4. Dàn trang
- A1 cho xưởng lớn; học viên luyện A3.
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
- Máy đè cột/lối thoát nạn
- Luồng vật liệu chéo nhau

## 6. Tiêu chuẩn tham khảo (chủ đề)
- An toàn lao động nhà xưởng
- PCCC nhà công nghiệp (lối thoát nạn)

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Xưởng 24x60 m, 10 máy (danh mục giảng viên cấp).

**Tiêu chí chấm:**
- Luồng hợp lý
- Không đè cột, lối thoát nạn
- Bảng khớp

## 8. Skill liên quan
- `skill_duong_ong_cong_nghe`
- `skill_khi_nen_hoi`
- `skill_pccc_thoat_nan`
