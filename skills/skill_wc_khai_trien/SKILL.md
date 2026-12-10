---
name: skill_wc_khai_trien
description: Vẽ chi tiết WC trong AutoCAD: mặt bằng thiết bị (theo kích thước catalogue), mặt bằng lát sàn có hướng dốc và phễu thu, khai triển 4 vách ốp gạch (chia viên từ điểm chuẩn), cao độ lắp thiết bị, chống thấm; dàn A3. Dùng khi anh Phúc hoặc học viên gọi /skill_wc_khai_trien, hoặc nói "chi tiết WC", "khai triển WC", "lát ốp nhà vệ sinh", "bố trí thiết bị vệ sinh", "phòng tắm", kể cả khi không nhắc tên skill.
---

# Chi tiết WC: mặt bằng, khai triển, lát ốp

Ngày viết: 10/12/2026. Ngành: Kiến trúc chi tiết. Trạng thái: **khung quy trình, chưa vẽ thử trên bộ mẫu duyệt** (skill_cau_thang đã chạy thử ngầm 10/12/2026 với số liệu giả định) — khi có bộ mẫu, chạy thử và bổ sung bài học vào mục 3.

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
| Kích thước phòng, cao trần |  | Có |
| Thiết bị: catalogue |  | Có |
| Khổ gạch sàn/tường, điểm bắt đầu |  | Có |

## 2. Nguồn mẫu
- Bộ bản vẽ mẫu đã duyệt của anh; file mẫu `261106 - Mau KT A3 150.dwt` (Layout A3, style Annotative, khung tên GH.A3).
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Mặt bằng thiết bị + kích thước lắp | 1/25 | KT-WC |
| 2 | Mặt bằng lát sàn: dốc, phễu, chia viên | 1/25 | KT-LATSAN |
| 3 | Khai triển 4 vách ốp, cao độ thiết bị | 1/25 | KT-KHAITRIEN |
| 4 | Chi tiết chống thấm cổ ống, chân tường | 1/5 | KT-CHITIET |

## 4. Dàn trang
- 1 phòng / 1 tờ A3.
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
- Dốc sàn hướng ra cửa
- Viên gạch lẻ quá nhỏ ở chỗ nhìn thấy

## 6. Tiêu chuẩn tham khảo (chủ đề)
- Chống thấm khu vệ sinh
- Lắp đặt thiết bị vệ sinh

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** WC 1800x2400, gạch 300x600 (giả định).

**Tiêu chí chấm:**
- Chia viên hợp lý
- Dốc đúng

## 8. Skill liên quan
- `skill_khai_trien_tuong`
- `skill_cap_thoat_nuoc`
