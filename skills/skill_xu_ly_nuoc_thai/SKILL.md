---
name: skill_xu_ly_nuoc_thai
description: Vẽ bản vẽ trạm xử lý nước thải quy mô nhỏ trong AutoCAD theo thuyết minh công nghệ đã duyệt: sơ đồ công nghệ, mặt bằng các bể, mặt cắt bể, đường ống, thiết bị (bơm, máy thổi khí, đĩa phân phối khí); không tự chọn công nghệ hay tính thể tích bể. Dùng khi anh Phúc hoặc học viên gọi /skill_xu_ly_nuoc_thai, hoặc nói "xử lý nước thải", "bể xử lý", "trạm xử lý nước thải", "sơ đồ công nghệ nước thải", "bể tự hoại cải tiến", kể cả khi không nhắc tên skill.
---

# Trạm xử lý nước thải (bể xử lý)

Ngày viết: 10/12/2026. Ngành: Môi trường – nước thải. Trạng thái: **khung quy trình, chưa vẽ thử trên bộ mẫu duyệt** (skill_cau_thang đã chạy thử ngầm 10/12/2026 với số liệu giả định) — khi có bộ mẫu, chạy thử và bổ sung bài học vào mục 3.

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
| Thuyết minh công nghệ + kích thước các bể | kỹ sư môi trường cấp | Có |
| Thiết bị: bơm, máy thổi khí, catalogue |  | Có |
| Cao độ đầu vào/ra |  | Có |

## 2. Nguồn mẫu
- Hồ sơ trạm xử lý mẫu đã duyệt.
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Sơ đồ công nghệ (dòng nước, bùn, khí) | — | XL-SODO |
| 2 | Mặt bằng các bể + thiết bị + ống | 1/50 | XL-MATBANG |
| 3 | Mặt cắt dọc qua chuỗi bể, cao độ mực nước | 1/50 | XL-MATCAT |
| 4 | Chi tiết lắp thiết bị, đường ống | 1/20 | XL-CHITIET |

## 4. Dàn trang
- Sơ đồ công nghệ 1 tờ; mặt bằng + mặt cắt 1 tờ.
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
- Cao độ mực nước các bể không tự chảy được
- Thiếu đường hồi bùn/xả cặn

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Nước thải – yêu cầu xả thải (quy chuẩn môi trường)
- Thoát nước – thiết kế công trình xử lý

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Trạm 20 m³/ngày theo thuyết minh giảng viên cấp.

**Tiêu chí chấm:**
- Sơ đồ đúng thuyết minh
- Cao độ tự chảy hợp lý

## 8. Skill liên quan
- `skill_thoat_nuoc_ha_tang`
- `skill_cap_thoat_nuoc`
