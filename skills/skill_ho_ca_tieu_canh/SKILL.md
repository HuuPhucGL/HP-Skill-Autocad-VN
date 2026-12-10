---
name: skill_ho_ca_tieu_canh
description: Vẽ mặt bằng, mặt cắt, chi tiết hồ cá/hồ Koi/tiểu cảnh nước trong AutoCAD: kết cấu thành và đáy, lớp chống thấm, ngăn lọc, đường ống cấp/thoát/tràn, bơm; dàn A3 và in thử. Dùng khi anh Phúc hoặc học viên gọi /skill_ho_ca_tieu_canh, hoặc nói "vẽ hồ cá", "hồ koi", "tiểu cảnh nước", "thác nước", "bể lọc hồ cá", kể cả khi không nhắc tên skill.
---

# Hồ cá, tiểu cảnh nước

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
| Kích thước, hình dạng, độ sâu hồ |  | Có |
| Loại lọc + thể tích ngăn lọc | theo nhà cung cấp | Có |
| Bơm: lưu lượng, cột áp | theo catalogue | Có |
| Kết cấu thành/đáy | do kỹ sư kết cấu cung cấp | Có |

## 2. Nguồn mẫu
- Bản vẽ hồ cá đã thi công/duyệt; catalogue bơm, lọc.
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Mặt bằng hồ, ngăn lọc, vị trí bơm, đường ống | 1/50 | CQ-HO, CQ-ONG |
| 2 | Mặt cắt qua hồ + ngăn lọc: lớp kết cấu, chống thấm, cao độ mực nước, tràn | 1/20 | CQ-MATCAT |
| 3 | Sơ đồ đường ống lọc | — | CQ-ONG |
| 4 | Chi tiết miệng tràn, đáy thu, đá viền | 1/10 | CQ-CHITIET |

Lưu ý kỹ thuật:
- Chiều dày thành/đáy và thép: lấy từ kỹ sư kết cấu, không tự đặt.

## 4. Dàn trang
- Tờ 1: mặt bằng + sơ đồ ống; tờ 2: mặt cắt + chi tiết.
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
- Thiếu ống tràn/xả đáy
- Cao độ mực nước cao hơn mép hồ

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Chống thấm công trình chứa nước
- An toàn điện thiết bị dưới nước

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Hồ Koi 3x5 m sâu 1.2 m, lọc 3 ngăn (GIẢ ĐỊNH). Vẽ 2 tờ.

**Tiêu chí chấm:**
- Đủ cấp/thoát/tràn
- Mặt cắt đủ lớp
- Cao độ khớp

## 8. Skill liên quan
- `skill_san_vuon`
- `skill_ho_boi`
