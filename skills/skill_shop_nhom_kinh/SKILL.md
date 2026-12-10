---
name: skill_shop_nhom_kinh
description: Vẽ bản vẽ shop cửa nhôm kính (cửa đi / cửa sổ / vách kính, mở quay 1-2 cánh, có ô fix) trực tiếp trong AutoCAD đang mở của anh Phúc qua MCP hp-mcp-autocad — mặt đứng 1/25 theo đúng kích thước profile thật, mặt cắt đứng 1-1 và mặt cắt ngang 2-2 tỷ lệ 1/5 ghép từ PROFILE THẬT lấy trong bản shop đã duyệt (vd bản shop mẫu, Xingfa 55), dàn 1 trang Layout A3 có Page Setup DWG To PDF + HP-KT-A3.ctb, in thử PDF để kiểm chứng. Dùng khi anh Phúc gọi /skill_shop_nhom_kinh, hoặc nói "vẽ cửa nhôm kính", "vẽ bộ cửa đi 2 cánh", "vẽ shop cửa", "vẽ profile vào mặt cắt", "chi tiết profile nhôm", "dàn layout cửa", kể cả khi không nhắc tên skill.
---

# Skill vẽ shop nhôm kính

Ngày viết: 10/12/2026. Rút ra từ phiên vẽ cửa Đ1 (1400x2400, Xingfa 55).

## 0. Nguyên tắc
- Vẽ realtime trong AutoCAD anh đang mở **chỉ khi anh cho phép trong phiên đó**. Không chiếm chuột/bàn phím; dùng MCP `hp-mcp-autocad` (ToolSearch "autocad" để nạp). File .dwg khác (bản shop mẫu) đọc bằng `accoreconsole` trên **bản sao**.
- **Không tự bịa profile.** Hình mặt cắt profile phải lấy từ bản shop đã duyệt của dự án. Chưa có nguồn → hỏi anh. Số giả định phải ghi rõ và báo anh.
- Hỏi trước khi vẽ: kích thước phủ bì ô cửa (rộng x cao), số cánh, kiểu mở, có ô fix không, hệ nhôm + độ dày, loại kính, phụ kiện, chiều dày tường, có khung tên chưa.
- Không tự lưu đè Drawing; nhắc anh lưu tên `YYMMDD - Tên dự án - Địa chỉ`.
- Chữ có dấu Unicode (Arial/Times). Lời nhắc AutoCAD không dấu.

## 1. Lấy profile thật từ bản shop đã duyệt
1. Chép file shop (file .dwg shop đã được duyệt của dự án) sang scratchpad.
2. Khảo sát block + text: `scripts/khao_sat_dwg.lsp` (nhúng vào .scr). **Chạy accoreconsole bằng PowerShell** (`scripts/chay_accore.ps1`), KHÔNG gọi từ Bash (Bash làm hỏng tham số `/s`). Cần `dangerouslyDisableSandbox`.
3. Block mặt cắt hay gặp trong bản shop mẫu (Xingfa 55):
   | Block | Nội dung | Dùng cho |
   |---|---|---|
   | `CAT T-FIX` | đầu cửa: lanh tô + khung bao fix 50 | mặt cắt đứng, trên cùng |
   | `CAT FIX-3310-CUA` | khung fix 50 + thanh nối 30 + khung bao 66 + cánh 87 | mặt cắt đứng, đố ngang |
   | `CAT CHAN CUA` | chân cửa: khung 68, cánh 87, khe 8, nền 20 | mặt cắt đứng, dưới cùng |
   | `BANG T-CUA` | tường + khung bao 66 + cánh (bên bản lề) | mặt cắt ngang, 2 bên (lật đối xứng bên phải) |
   | `BANG C-K-C` | giao 2 cánh 87 + tay nắm khóa | mặt cắt ngang, giữa |
   | `BANG T-FIX`, `BANG FIX-NK-CUA`, `BANG CANH - CANH` | vách fix / fix-cửa | khi có vách |
4. Tách block ra file: `scripts/tach_block.ps1` (-WBLOCK). In từng file ra PDF rồi render PNG (pymupdf) để xem trước, ghép thành 1 ảnh lưới.
5. **Bẫy tỷ lệ:** các chi tiết trong bản shop mẫu vẽ **phóng 10 lần** (dim có LinearScaleFactor 0.1). Kiểm tra bằng `vla-get-LinearScaleFactor` trên dim trong block. KHÔNG scale block về 0.1 (dim sẽ đọc sai). Giữ nguyên, đặt viewport 1/50 → in ra thật 1/5.

## 2. Chèn và căn chỉnh profile
- Chèn bằng `(command "_.-INSERT" "path.dwg" pt 1 1 0)` — `vla-InsertBlock` từ file báo "Key not found".
- Lấy điểm căn từ dim trong block (`scripts/doc_dim_block.lsp` ghi ra file: Measurement + điểm 13/14). Ví dụ bản shop mẫu (tọa độ local, đơn vị x10):
  - Mặt cắt đứng: tim chiều sâu profile 55 ở x=-274 (CHAN CUA, FIX-3310-CUA), x=0 (T-FIX).
  - Cốt ±0 = y -512 của CAT CHAN CUA; mép trên khung bao 66 = y -7.5 của FIX-3310-CUA (= cao độ 2000); đỉnh ô chờ = y 152 của CAT T-FIX (= 2400).
  - Mặt cắt ngang: mặt profile y=0; mặt tường = x -380 của BANG T-CUA; tim giao 2 cánh = x 0 của BANG C-K-C.
- Xếp chồng có **cắt ngắn** (khe ~400 đv x10), vẽ ký hiệu cắt ngắn zig-zag, dim ghi **số thật bằng TextOverride** (2400 / 2000 / 400; 700 / 700 / 1400).
- Dim tự tạo: `vla-put-ScaleFactor 1`, TextHeight = 2.5mm × mẫu số tỷ lệ (1/50 → 125; 1/25 → 62.5). Không set thì DIMSCALE của file làm chữ to đùng.

## 3. Mặt đứng theo profile thật (Xingfa 55, cửa đi 2 cánh + fix trên)
Từ mặt cắt suy ra (đơn vị mm, gốc = mép tường trái, cốt ±0):
- Khe tường 5; khung bao 66 (5→71 và 1329→1395); khung trên 2345→2395.
- Dải đố ngang: 1934 (đáy khung bao 66) → 2000 → 2030 (nối khung 30) → 2080 (khung fix 50).
- Cánh: 71→697.5 và 702.5→1329, cao 8→1929 (khe 5 giao cánh).
- Kính cánh: bên bản lề cách khung 63, giao cánh 87; đáy 95, đỉnh 1872. Kính fix 2080→2295, cách khung 50.
- Dim chuỗi: 71/629/629/71 = 1400; 1934/146/320 = 2400; tay nắm 1050.
- Ghi chú: dùng `vla-AddText` (căn trái chắc chắn), dòng dẫn kết thúc trước chữ, đặt chữ hẳn ra ngoài hình cửa. `create-text` của MCP và `InsertionPoint` của text đã căn lề có thể lệch vị trí.
- Cẩn thận: không đặt tên hàm LISP trùng ký hiệu `T` hoặc dùng `T` làm biến; nếu text không hiện, kiểm tra lại bằng ssget rồi chèn riêng.

## 4. Dàn 1 trang Layout A3
- Layout có khung giới hạn 10..410 x 10..287. 3 viewport:
  | Viewport | Tâm giấy | Kích thước | Scale | Nội dung |
  |---|---|---|---|---|
  | Mặt đứng | (105,192) | 190x180 | 0.04 (1/25) | mặt đứng + ghi chú |
  | Mặt cắt 1-1 | (305,192) | 190x180 | 0.02 | in ra 1/5 (đv x10) |
  | Mặt cắt 2-2 | (210,57) | 390x90 | 0.02 | in ra 1/5 + ghi chú chung |
- Cách đặt viewport chạy được: tạo `vla-AddPViewport` → `ZOOM E` ở PSPACE → `vla-put-MSpace :vlax-true` → `vla-put-ActivePViewport` → `vla-ZoomCenter` → `vla-put-CustomScale` → về PSPACE → `DisplayLocked`. (setvar CVPORT/entmod nhóm 12,45 hay thất bại; viewport ngoài màn hình báo "no active modelspace viewport" nếu chưa ZOOM E.)
- Page Setup: `DWG To PDF.pc3`, `ISO_full_bleed_A3_(420.00_x_297.00_MM)`, PlotType Layout, 1:1, mm, `HP-KT-A3.ctb`, **CenterPlot = true** (không thì lệch ~10mm, mất mép trái).
- Khung tên: dùng khung của anh/khách khi có; chưa có → hỏi, không tự vẽ.

## 5. Kiểm chứng (bắt buộc)
- In thử bằng `-PLOT` trong AutoCAD (`scripts/in_thu_layout.lsp`), render PNG bằng pymupdf, tự nhìn: chữ bị lẹm, dim to bất thường, ghi chú đè hình, hình cũ sót.
- `drawing plot_pdf` của MCP in Model extents, KHÔNG phản ánh Layout — đừng dùng để kiểm tra Layout.
- Báo anh: nguồn profile, mục giả định, ghi chú mang theo từ bản mẫu cần xác nhận (vd "kính solar xám khói"), file chưa lưu.
