---
name: hp-kct-nha-xuong
description: Triển khai hồ sơ bản vẽ kết cấu thép + bao che nhà xưởng / nhà kho tiền chế trong AutoCAD cho anh Phúc theo quy cách một bộ hồ sơ nhà xưởng mẫu — danh mục và thứ tự tờ (GCC, STR, BC, ARC), đánh số, tên bản vẽ song ngữ Việt–Anh, tỷ lệ, gọi chi tiết từ thư viện block KCT-* (bulông neo, chân cột, cột–kèo, nối kèo, giằng, xà gồ, canopy, cửa trời, thang, tôn, cửa đẩy) bằng lệnh KCTCHEN, bảng khối lượng thép theo mẫu dự toán. Dùng khi anh Phúc gọi /hp-kct-nha-xuong, hoặc nói "triển khai kết cấu thép nhà xưởng", "hồ sơ nhà xưởng theo mẫu", "bản vẽ STR", "bản vẽ bao che", "chèn chi tiết thư viện KCT", "KCTCHEN", "thư viện kết cấu thép", kể cả khi không nhắc tên skill. Không tự tính kết cấu.
---

# Triển khai hồ sơ kết cấu thép nhà xưởng theo chuẩn dự án mẫu

Ngày viết: 11/12/2026. Cập nhật: 22/12/2026. Quy cách rút từ một bộ hồ sơ nhà xưởng mẫu (đã lược tên dự án).

**Thư viện chi tiết là gói riêng** (`HP-KCT-THU-VIEN.zip`, 2075 chi tiết), học viên nhận từ người hướng dẫn. Skill kèm
sẵn lệnh chèn `scripts/KCTCHEN.lsp` và bộ cài `scripts/cai_dat.ps1`.

Đầu phiên kiểm tra `%USERPROFILE%\HP-KCT\KCT-MA.txt` (ký hiệu thư mục này là `<THU_VIEN_KCT>`):
- Có: dùng luôn.
- Chưa có: hỏi người dùng đường dẫn gói zip rồi chạy
  `powershell -ExecutionPolicy Bypass -File scripts/cai_dat.ps1 -Goi "<đường dẫn zip>"`.
- Không có gói: vẫn dùng được mục 1, 2, 4; chi tiết liên kết vẽ theo kết quả tính, không bịa mã block.

`<THU_VIEN_KCT>` gồm: `CHI TIET\` (mỗi chi tiết một file), `KCT-MA.txt` (danh sách mã), `KCTCHEN.lsp`,
`DANH MUC THU VIEN KCT.xlsx`.

## 0. Nguyên tắc (bắt buộc)
- Không tự tính kết cấu: tiết diện, bản mã, bulông, khoảng cách giằng/xà gồ lấy từ **kết quả tính của kỹ sư**
  (file SAP2000 .sdb, thuyết minh) hoặc từ anh. Thiếu thì hỏi, không đoán.
- Thư viện KCT chép từ thư viện gốc 2017 (REV1–REV6): kích thước **cần kiểm tra** lại theo tiêu chuẩn hiện hành
  trước khi đưa vào hồ sơ. Không bịa số hiệu tiêu chuẩn.
- AutoCAD chạy ngầm bằng `accoreconsole` trên **bản sao**; không điều khiển chuột/bàn phím, không mở cửa sổ AutoCAD.
  Chỉ dùng AutoCAD đang mở (MCP `hp-mcp-autocad`) khi anh cho phép trong phiên.
- Không ghi đè/xóa bản vẽ gốc; bản gốc chép vào `_backup/YYMMDD/`; tên file `YYMMDD - Tên dự án - Địa chỉ`.
- **Khung tên**: không chép khung tên của dự án mẫu hay của đơn vị khác, không tự vẽ khung. Để trống vùng khung tên cho anh chèn.
- Chữ Unicode Arial (kiểu `KCT-ARIAL`), không dùng font TCVN3/VNI như dự án mẫu.
- Phối hợp Antigravity theo CLAUDE.md: script dài giao Antigravity, Claude kiểm chứng bằng số đo độc lập.

## 1. Đã chốt với anh Phúc (11/12/2026) — áp dụng cho mọi dự án nhà xưởng, không hỏi lại
- **Khổ giấy A2** như dự án mẫu (ngoại lệ so với chuẩn A3 chung của anh). Cách dàn: Layout A2 + Viewport theo tỷ lệ
  từng hình (chữ, kích thước Annotative nên đổi tỷ lệ viewport không phải sửa chữ).
- **Đánh số theo kiểu mẫu**: `GCC-01…` (ghi chú chung), `STR-(HẠNG MỤC)-01…` (kết cấu thép),
  `[DỰ ÁN]-[HẠNG MỤC]-BC-00…` (bao che), `ARC-(HẠNG MỤC)-01…` (kiến trúc), `KC-01…` (thiết kế sơ bộ).
- **Layer**: `KC-NET` (nét chính), `KC-NET-KHUAT` (nét khuất, HIDDEN), `KC-TRUC` (trục, CENTER), `KC-DIM`,
  `KC-TEXT`, `KC-HATCH`; màu nét giữ theo màu gốc để in CTB.
- Khung tên: để trống (quy định chung).

## 1b. Hỏi anh trước khi làm (mỗi dự án)
| Mục | Ghi chú |
|---|---|
| Hạng mục | Tên nhà (vd NX1, NX2…), kích thước, bước khung, cao độ |
| Kết quả tính | Tiết diện cột/kèo, liên kết, bulông neo, giằng, xà gồ (file .sdb / bảng) |
| Vật liệu | Mác thép (mẫu ghi Q355B/A572Gr50 cho khung, Q235B/SS400 cho thép phụ, G450 mạ kẽm cho xà gồ — **chỉ là số liệu dự án mẫu**, phải hỏi lại) |
| Tôn, bao che | Loại tôn (5/6/7/9/11 sóng, Clip-lock, Seam-lock, V-lock), máng, diềm |

## 2. Danh mục và thứ tự tờ (rút từ dự án mẫu)
Chi tiết đầy đủ + ví dụ tên: `references/danh_muc_to_mau.md`.

**TKKT kết cấu thép** (`STR-(HẠNG MỤC)-xx`): GCC ghi chú chung → mặt bằng chân cột → chi tiết chân cột → chi tiết
bulông neo → mặt bằng khung → mặt cắt khung (K1, K1A, K2E, KH1…) → chi tiết nút → canopy → mặt bằng giằng mái →
chi tiết giằng mái → mặt đứng giằng vách → chi tiết giằng vách → giằng cổng PT → mặt bằng xà gồ mái → mặt đứng
xà gồ vách các trục → giằng xà gồ vách → liên kết xà gồ với tường → vách (ALC…) → giá đỡ quạt / thang.

**TKKT bao che** (`…-BC-xx`): mục lục → vật liệu đầu vào → tổng mặt bằng mái → mặt bằng mái → mặt đứng các trục →
mặt cắt → úp đỉnh → máng nước, diềm hồi → canopy (mặt bằng, chi tiết, máng, diềm) → diềm vá tôn → cửa chớp →
quạt hút khói → ke diềm cửa cuốn / cửa đi → diềm chân tôn → diềm góc → đỡ ống xối → chi tiết chung → kẹp chống bão.

**TKSB (sơ bộ)** (`KC-xx`): GCC → mặt bằng cột → mặt bằng khung chính → mặt cắt khung → giằng mái → giằng cột →
xà gồ mái → xà gồ vách.

Tên bản vẽ **song ngữ**: dòng Việt (hoa) + dòng Anh, vd `MẶT BẰNG GIẰNG MÁI / ROOF BRACING PLAN`.
Tỷ lệ mẫu: mặt bằng 1/400–1/500, mặt đứng/mặt cắt khung 1/200–1/300, chi tiết 1/10–1/20, chi tiết bản mã 1/5.

## 3. Thư viện chi tiết KCT
- Tên block: `KCT-[NHÓM]-[LOẠI]-[THÔNG SỐ]`. Nhóm: NEO (bulông neo), CC (chân cột), CK (cột–kèo), KK (nối kèo),
  GC (giằng cột), GM (giằng mái), GX (giằng xà gồ), XV (xà gồ vách, khung cửa), XM (xà gồ mái, chống lật),
  CN (canopy, máng, diềm), CT (cửa trời), TB (thang bộ), TL (thang leo), TON (tôn, deck), CD (cửa đẩy).
- Riêng CC, CK, KK: `KCT-[NHÓM]-H[cao]x[rộng]-PL[dày bản mã]-[số bulông]M[đường kính]-[số thứ tự]`; mỗi block gồm đủ
  hình chính và mặt cắt A-A.
- Tra mã: `DANH MUC THU VIEN KCT.xlsx` (cột "Tỷ lệ in gốc" = tỷ lệ chi tiết gốc, nên đặt viewport gần tỷ lệ này).
- Chữ và kích thước trong block là **Annotative** (bộ tỷ lệ có sẵn: 1:1, 1:2, 1:3, 1:5, 1:7, 1:10, 1:15, 1:20, 1:25, 1:40, 1:50): đặt viewport ở tỷ lệ nằm trong bộ này thì chữ in ra đúng cỡ.
- Chèn: `APPLOAD` → `KCTCHEN.lsp` → `KCTCHEN` → nhập mã (vd `NEO-DUNG-M24x750`); `KCTTIM` tìm theo từ khóa.
- Block vẽ 1:1 mm; điểm chèn nhóm NEO = cao độ mặt bê tông; các nhóm khác = góc dưới trái.
- Layer: `KC-NET`, `KC-NET-KHUAT`, `KC-TRUC`, `KC-DIM`, `KC-TEXT`, `KC-HATCH`; màu giữ theo gốc (in CTB).
- Chọn chi tiết theo kết quả tính: vd chân cột H300 cánh 150 → `KCT-CC-H300x150-PL*`; bulông M24×750 đặt đứng →
  `KCT-NEO-DUNG-M24x750`. Sau khi chèn phải sửa ghi chú "grade: ..." theo cấp bền anh cung cấp.

## 4. Quy trình
1. Khảo sát: đọc hồ sơ đầu vào (kiến trúc .dwg, kết quả tính), lập bảng thông số → anh duyệt.
2. Lập danh mục tờ theo mục 2 (Excel, có cột số hiệu, tên Việt, tên Anh, tỷ lệ) → anh duyệt.
3. Vẽ lưới trục, mặt bằng, mặt đứng, mặt cắt khung theo số liệu (script giao Antigravity, chạy ngầm trên bản sao).
4. Gọi chi tiết từ thư viện KCT theo bảng liên kết; sửa ghi chú vật liệu theo dự án.
5. Dàn tờ Layout A2, để trống khung tên; in PDF bằng `DWG To PDF.pc3` + file CTB người dùng chỉ định để kiểm tra.
6. Khối lượng thép: theo mẫu bảng dự toán người dùng cung cấp (sheet Báo giá chi tiết, Tổng hợp thép theo
   chiều dày tấm và thép hình, Hao phôi). Excel dùng công thức; đơn giá/định mức hỏi anh (chưa có nguồn).
7. Kiểm chứng: đo độc lập một số kích thước (bước khung, chiều dài neo, tổng kg) so với số liệu gốc; báo anh,
   tách rõ số liệu gốc và đề xuất.

## 5. Kinh nghiệm khi dựng / sửa thư viện block
- Xuất DXF bằng `_.SAVEAS _DXF`; `DXFOUT` có thể cắt cụt file lớn.
- Quy về 1:1 theo DIMLFAC của kích thước trong chi tiết gốc, không đoán tỷ lệ theo tiêu đề.
- Xếp lưới theo khung bao đo **sau** khi quy 1:1; xếp theo kích thước cũ thì chi tiết chồng nhau.
- ZOOM Extents bị xa: tìm hatch lỗi biên nằm trong block lồng nhau (lớn gấp nhiều lần phần còn lại của block).
- `entdel` không xóa được đối tượng trong định nghĩa block; chuyển sang layer đóng băng bằng `entmod`, rồi REGENALL.
- Chữ Annotative trong block phải có đủ tỷ lệ gốc của chi tiết. `-OBJECTSCALE` thiếu tỷ lệ này thì chữ in nhỏ đi đúng
  bằng hệ số tỷ lệ. Kiểm: đặt `CANNOSCALE` = tỷ lệ gốc, đọc mã 40 của chữ, phải bằng cỡ chữ giấy × hệ số tỷ lệ.
- So số đối tượng từng block với danh sách nguồn: hai ô kề nhau cùng nhận một nhóm nét thì block tạo sau bị thiếu.
- Trước khi giao: AUDIT, đếm block, tìm block rỗng / xref / style SHX / chữ TCVN3, đối chiếu tên với danh mục,
  chèn thử mỗi nhóm một chi tiết.

## 6. Kinh nghiệm từ bộ vẽ thử 6 tờ A2 (22/12/2026)
- Lập trang bằng script: mỗi tờ một vùng riêng trong Model, tọa độ khung nhìn cộng gốc của vùng đó. Sau khi sửa phải
  xem lại **mọi** tờ, kiểm chi tiết chèn nằm trong khung nhìn đúng tờ.
- `PSLTSCALE`=1 ở từng Layout; vòng tròn trục vẽ layer nét liền; `CANNOSCALE` chỉ đặt được trong Model.
- Nền bắt đầu từ `acadiso.dwt` để không lẫn block của file mẫu.
- Bản vẽ đầu vào hay lệch giữa hình và số ghi: theo số ghi, và ghi "CẦN KIỂM TRA" lên tờ.
- Số liệu không có (dày bản đế, bulông, bản mã nút) ghi "CHỜ SỐ LIỆU"; chi tiết thư viện chèn kèm chữ "THAM KHẢO, CHƯA CHỌN".
- Đo kiểm: xuất DXF, đọc lại vị trí bản đế, giá trị kích thước, tỷ lệ khung nhìn, chữ Annotative.
- Gộp thư viện lớn: AUDIT từng phần rồi mới gộp, PURGE một lần cuối. AUDIT/PURGE cả file to có thể treo.
- Block con trùng tên khác hình giữa các nhóm: AutoCAD giữ bản có trước, chi tiết chèn sau sai hình. Phải đổi tên theo nhóm.
- Đơn vị ghi trong block (BLOCK_RECORD mã 70) phải là mm (4). Ghi inch thì `-INSERT` vào bản vẽ mm bị phóng 25,4 lần;
  lệnh chèn nên ép tỷ lệ 1 sau khi chèn. Phải chạy thật lệnh và đọc mã 41 của INSERT, so hình trong block không thấy lỗi này.
- Lệnh chèn lấy file lẻ `CHI TIET\<mã>.dwg` + danh sách `KCT-MA.txt`; nạp cả file nhóm làm bản vẽ phình trăm MB.
- Block con đặt tiền tố riêng (`KCTS-`) để không đụng block cùng tên trong bản vẽ của người dùng (đã gặp `TENTRUC`).
- Gạch vật liệu liên kết biên tự tính lại khi chèn sang bản vẽ khác, có cái văng ra rất xa: bỏ liên kết (mã 71=0, 97=0) trước khi giao.
- So thư viện bằng hình học đệ quy (cả block lồng nhau), đếm đối tượng cấp ngoài không đủ. File lớn: SAVEAS DXF rồi đọc bằng Python.
- Thư viện dạng ô lưới: gom nét theo khung bao của từng ô, không theo cửa sổ quanh tiêu đề mặt cắt.

## 7. Giới hạn
- Mới vẽ thử 6 tờ (ghi chú, mặt bằng chân cột, chi tiết chân cột, mặt cắt khung, giằng mái); chưa thử phần bao che, xà gồ.
- Không thay tính toán kết cấu và chữ ký của người có chứng chỉ hành nghề.
