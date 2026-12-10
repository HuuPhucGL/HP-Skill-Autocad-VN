---
name: skill_tu_bep_tu_ao
description: Vẽ bản vẽ sản xuất và lắp đặt tủ bếp, tủ áo, kệ trong AutoCAD: mặt bằng tủ, mặt đứng, mặt cắt, chi tiết cánh/ngăn kéo, bảng cắt ván trừ chỉ dán cạnh, bảng phụ kiện; dàn A3 và in thử. Dùng khi anh Phúc hoặc học viên gọi /skill_tu_bep_tu_ao, hoặc nói "vẽ tủ bếp", "vẽ tủ áo", "bản vẽ sản xuất tủ", "bảng cắt ván", "chi tiết tủ gỗ công nghiệp", "triển khai đồ gỗ", kể cả khi không nhắc tên skill.
---

# Bản vẽ sản xuất tủ bếp, tủ áo

Ngày viết: 10/12/2026. Ngành: Nội thất – đồ gỗ. Trạng thái: **khung quy trình, chưa vẽ thử trên bộ mẫu duyệt** (skill_cau_thang đã chạy thử ngầm 10/12/2026 với số liệu giả định) — khi có bộ mẫu, chạy thử và bổ sung bài học vào mục 3.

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
| Kích thước hốc tủ đo thực tế | dài x sâu x cao, vị trí ống nước, ổ cắm | Có |
| Loại ván + độ dày | MDF chống ẩm 17mm, Melamine… (theo xưởng) | Có |
| Chỉ dán cạnh | loại, độ dày (theo xưởng) | Có |
| Phụ kiện | bản lề, ray, tay nắm: hãng + mã | Có |
| Ảnh mẫu / phong cách |  | Nên có |
| Thiết bị bếp | bếp, hút mùi, chậu: kích thước theo catalogue | Có |

## 2. Nguồn mẫu
- Bản vẽ sản xuất tủ đã duyệt của xưởng (quy cách hèm, khoan, trừ chỉ).
- Catalogue phụ kiện và thiết bị bếp đúng mã. Mô hình SketchUp từ skill `hp-sketchup-noi-that` nếu có.
- Chưa có mẫu duyệt → vẽ dạng sơ đồ, ghi rõ "CHƯA CÓ MẪU DUYỆT" trên bản vẽ.

## 3. Quy trình vẽ
| Bước | Hình / nội dung | Tỷ lệ in | Layer đề xuất |
|---|---|---|---|
| 1 | Mặt bằng tủ trong phòng, đánh số module | 1/20 | DG-MATBANG |
| 2 | Mặt đứng từng mảng tủ, chia module, cánh, ngăn kéo | 1/20 | DG-MATDUNG |
| 3 | Mặt cắt dọc/ngang qua tủ trên, tủ dưới, mặt đá | 1/10 | DG-MATCAT |
| 4 | Chi tiết liên kết, chân tủ, len chân, nẹp | 1/5 | DG-CHITIET |
| 5 | Bảng cắt ván (dài, rộng, dày, số lượng, cạnh dán) và bảng phụ kiện — Excel công thức | — | DG-TEXT |

Lưu ý kỹ thuật:
- Kích thước tấm cắt = kích thước hoàn thiện trừ độ dày chỉ theo quy định của xưởng; không tự đặt số trừ.
- Đánh số tấm trùng giữa bản vẽ và bảng cắt.

## 4. Dàn trang
- Tờ 1: mặt bằng + mặt đứng 1/20; tờ 2: mặt cắt 1/10 + chi tiết 1/5; tờ 3: bảng cắt ván.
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
- Cánh mở va tường/thiết bị
- Ngăn kéo vướng tay nắm cánh bên cạnh
- Bảng cắt không khớp số tấm trên bản vẽ

## 6. Tiêu chuẩn tham khảo (chủ đề)
- An toàn thiết bị bếp, khoảng hở hút mùi (theo catalogue hãng)

**Cần kiểm tra số hiệu và hiệu lực văn bản trước khi đưa vào hồ sơ.** Skill không tự ghi số hiệu hay con số trích từ tiêu chuẩn.

## 7. Bài tập cho học viên
**Đề (số liệu GIẢ ĐỊNH để luyện tập):** Tủ bếp chữ L 3000 + 1800, cao trần 2800 (GIẢ ĐỊNH). Vẽ đủ 3 tờ và bảng cắt ván.

**Tiêu chí chấm:**
- Module hợp lý, không cánh quá rộng
- Mặt cắt thể hiện đủ lớp
- Bảng cắt khớp bản vẽ
- Phụ kiện đúng mã

## 8. Skill liên quan
- `hp-sketchup-noi-that`
- `skill_noi_that_mat_bang`
