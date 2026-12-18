# Quy cách rút từ bản vẽ kết cấu mẫu

Nguồn: `D:\ONLINE BUSINESS\DỰ ÁN TOOLS AUTOCAD\BV KẾT CẤU MẪU.dwg` (104 MB, lưu 17/12/2026), khảo sát ngày 17/12/2026 trên bản sao.
Công trình trong mẫu: nhà phố 5 tầng + tum, 4150 x 20600 mm, móng cọc khoan nhồi, khung BTCT, có thang máy.
Mọi dòng dưới đây là **số liệu gốc đo/đọc từ mẫu**, trừ chỗ ghi **[ĐỀ XUẤT]**. Số liệu kết cấu của mẫu chỉ là ví dụ, KHÔNG chép sang công trình khác.

## 1. Cách tổ chức file
- Vẽ hết trong **Model**, mỗi tờ là một khung tên phóng to; Layout1 trống. 98 tờ: kiến trúc, kết cấu (44 tờ), điện, điều hòa, chống sét, nước.
- Mỗi phân đoạn mở đầu bằng 1 tờ bìa chữ lớn ("PHẦN KẾT CẤU / MÓNG").
- Kết cấu đặt theo thứ tự thi công: móng → cột → dầm chống thấm tầng 1 → dầm sàn từng tầng → mái tum.
- Tỷ lệ thật = bề rộng khung / 420. Ô "TỶ LỆ" trong khung tên ghi **1/50 ở mọi tờ nhưng không đúng** với tỷ lệ thật.
- Số bản vẽ đều để trống "KT-....", tên bản vẽ để trống "....": **mẫu không có cách đánh số KC**.

| TT | Tờ | Góc trái dưới (Model) | Góc phải trên | Tỷ lệ thật A3 |
|---|---|---|---|---|
| 1 | Bìa phân đoạn "PHẦN KẾT CẤU – MÓNG" | 79360,290519 | 115892,316352 | 1/87 |
| 2 | Mặt bằng tầng 1 (nền kiến trúc để đối chiếu) | 79020,262253 | 115552,288086 | 1/87 |
| 3 | **Mặt bằng móng** | 79020,234329 | 115552,260162 | 1/87 |
| 4 | **Mặt bằng định vị cọc khoan nhồi** | 79020,206097 | 115552,231930 | 1/87 |
| 5 | **Chi tiết đài Đ1 (SL-03) + giằng GM** | 79121,194163 | 89340,201390 | 1/24 |
| 6 | **Chi tiết đài Đ2 (SL-05) + giằng GM** | 79121,186260 | 89340,193486 | 1/24 |
| 7 | **Đài hố thang máy + 2 loại giằng** | 79121,178362 | 89340,185588 | 1/24 |
| 8 | **Cọc nhồi D500** | 78500,164743 | 96485,177461 | 1/43 |
| 9 | **Cọc nhồi D400 + bảng cọc** | 78119,145358 | 105249,164543 | 1/65 |
| 10 | **Bể phốt** | 78412,128443 | 99994,143704 | 1/51 |
| 11 | Bìa "CỘT" | 131061,290519 | 167593,316352 | 1/87 |
| 12 | Mặt bằng tầng 1 (đối chiếu) | 131117,262253 | 167649,288086 | 1/87 |
| 13 | **Mặt bằng định vị cột** | 131117,234678 | 167649,260512 | 1/87 |
| 14 | **Cột 220x440** | 130889,205163 | 167421,230996 | 1/87 |
| 15 | **Cột 220x220** | 130889,175944 | 167421,201777 | 1/87 |
| 16 | Bìa "DẦM CHỐNG THẤM TẦNG 1" | 183006,293270 | 219538,319103 | 1/87 |
| 17 | Mặt bằng tầng 1 (đối chiếu) | 183115,262253 | 219647,288086 | 1/87 |
| 18 | **Mặt bằng dầm chống thấm tầng 1** | 183115,234545 | 219647,260379 | 1/87 |
| 19 | Bìa "DẦM SÀN TẦNG 2" | 183006,206055 | 219538,231888 | 1/87 |
| 20 | Mặt bằng tầng 2 (đối chiếu) | 183115,176656 | 219647,202489 | 1/87 |
| 21 | **Mặt bằng dầm sàn tầng 2** | 183115,148707 | 219647,174541 | 1/87 |
| 22 | **Chi tiết dầm** | 183753,135065 | 202018,147982 | 1/43 |
| 23 | **Mặt bằng dầm sàn mái tum** | 183115,-346523 | 219647,-320690 | 1/87 |

Tầng 3, 4, 5, tum lặp lại bộ 4 tờ như tầng 2. Muốn xem lại một tờ: chép file mẫu ra bản sao, dùng `-PLOT` kiểu Window với 2 góc trong bảng.

## 2. Tỷ lệ
| Loại hình | Mẫu (tỷ lệ thật của hình) | **[ĐỀ XUẤT]** khi dàn Layout |
|---|---|---|
| Mặt bằng móng, cọc, cột, dầm sàn | 1/87 | 1/50 nếu vừa giấy; không vừa thì **1/75** (anh Phúc đã duyệt ngày 18/12/2026) |
| Đài, giằng, hố thang máy | 1/24 | 1/25 |
| Cột (mặt đứng + mặt cắt) | vẽ phóng 5 lần, tương đương 1/17 | 1/20 (mặt đứng có thể 1/25) |
| Dầm | mặt đứng 1/22, mặt cắt 1/16 (vẽ phóng rồi sửa số dim) | mặt đứng 1/50 hoặc 1/25, mặt cắt 1/20 |
| Cọc nhồi | không theo tỷ lệ dọc; mặt cắt khoảng 1/27 | mặt cắt 1/20; mặt đứng cắt ngắn |
| Bể phốt | 1/51 của khung, block phóng 2,29 lần → khoảng 1/22 | 1/25 |

Mẫu hay vẽ phóng rồi **gõ đè số kích thước** (vd đo 400 ghi 500, đo 977 ghi 350). Skill KHÔNG làm theo: vẽ đúng 1:1, tỷ lệ do viewport.

## 3. Layer, màu, nét
| Đối tượng | Layer trong mẫu (màu ACI, nét mm) | Layer chuẩn HP dùng khi vẽ |
|---|---|---|
| Thép (chi tiết móng) | SHAC thep (1, 0.40), SHAC- thep (1, 0.35) | 1 - Thep chu HP (1, 0.40) |
| Thép chủ cột, dầm | thchu (147, 0.40) | 1 - Thep chu HP |
| Thép đai | thdai (2, 0.30) | 1 - Thep dai HP (3, 0.25) |
| Thép cọc | thep (6, 0.50) | 1 - Thep chu HP |
| Cạnh đài, giằng, dầm trên mặt bằng | SHAC - TUONG (3, 0.30) | 1 - Net thay HP |
| Viền bê tông trên mặt cắt | SHAC - Net Manh (8, 0.13) | 1 - Net manh HP |
| Hatch | SHAC - HATCH (5, 0.05) | 1 - Hatch HP |
| Trục | SHAC - TIM TRUC (9, CENTER, 0.09) | 2 - Truc HP |
| Kích thước | DIM (163, 0.13), SHAC NET MANH (251, 0.09) | 1 - Dim HP (4, 0.13) |
| Chữ, số hiệu | SHAC - Text (253, 0.15) | 2 - Text-ghichu HP (2, 0.20) |
| Tên bản vẽ | GH - Text (7, 0.15) | 2 - Text-tieude HP (77, 0.20) |

Nguyên tắc giữ theo mẫu: **thép đậm nhất, bê tông mảnh, hatch mờ nhất**. Đối tượng đều ByLayer.

Màu, nét layer HP lấy theo file `261208 - Mau HP A3 150.dwt` (đọc 17/12/2026): Thep chu 1/0.40, Thep dai 3/0.25, Net thay 9/0.15, Net manh 35/0.00, Hatch 250/0.00, Truc 249/0.00. `Bang layer chuan HP.csv` ghi khác ở 4 layer cuối (Net thay 3/0.25, Net manh 8/0.13, Hatch 8/0.09, Truc 1/0.13): **theo file .dwt** (anh Phúc đã duyệt ngày 18/12/2026).

## 4. Chữ, kích thước
- Cao chữ in ra giấy trong mẫu: ghi thép 2,2 mm; ghi chú 1,9–2,9; tên hình 3,6; tên bản vẽ 6,5. Skill dùng 2,0 / 2,5 / 3,5 / 5,0 **[ĐỀ XUẤT]** cho gọn.
- Font mẫu là TCVN3 (.VnAvant, .VnHelvetInsH...) và SHX: **không dùng**, thay bằng Arial Unicode, Annotative.
- Dim mẫu `V1-25`: chữ 2,5; gạch xiên (ARCHTICK) 1,0; chữ nằm trên đường; không số lẻ. `DIM100`: chữ 1,45 x 100.
- Mặt bằng: dưới và trái có 2 lớp dim (khoảng trục; tổng), trên và phải có dim chi tiết cấu kiện. Vòng trục số ở dưới (1,2,3...), trục chữ ở trái (A,B).
- Tên hình chữ hoa, gạch chân, canh giữa dưới hình. Tên bản vẽ lớn, gạch chân, góc dưới phải sát khung tên.

## 5. Cách thể hiện từng cấu kiện
**Ghi thép chung:** `3Ø22` (số thanh), `Ø14A150` (bước), số hiệu trong vòng tròn (bán kính 1,65 mm trên giấy ở tờ móng, 3,3 mm ở tờ cột, dầm); đường dẫn mảnh từ từng thanh gom về một điểm, kéo ngang ra vòng số. Thanh bị cắt là chấm tròn đặc.

**Mặt bằng móng:** đài + giằng nét layer tường; cọc là vòng tròn chia 4, tô đặc 2 góc đối nhau, ghi D400/D500 gạch chân; cột tô đặc.
**Mặt bằng định vị cọc:** chỉ cọc + trục + cột, dim từ trục/mép nhà đến tim cọc.
**Đài móng, 4 hình/tờ:** mặt bằng kích thước (ghi SL), mặt bằng bố trí thép (chỉ vẽ một góc lưới, cắt bằng đường cong lượn), mặt cắt 1-1, 2-2. Kèm mặt cắt giằng và GHI CHÚ ở góc phải.
 Số hiệu: ①② lưới dưới, ③④ lưới trên, ⑤ thép giữa thành đài, ⑥ thép chờ cột, ⑦ đai cổ cột. Cao độ bên trái: ±0.000, -0.200, -0.600, -1.300. Lót dày 100, nhô 100.
**Giằng móng:** 330x600 và 220x600; ① thép trên, ② thép dưới, ③ đai, ④ thép giá, ⑤ thép C giằng ngang.
**Hố thang máy:** mặt bằng + mặt cắt qua hố: bản đáy 2 lưới Ø14A150, vách ⑥⑦ Ø10A150 2 lớp, ⑧ thép C Ø6A300x300, giằng ôm vách.
**Cọc nhồi:** mặt đứng + lồng thép, đoạn thép từng thanh 11,7 m vẽ cạnh, mặt cắt 1-1 (đủ thép), 2-2 (nửa số thép), đoạn mũi chỉ có bê tông; chi tiết nối thép chồng ≥30D, con kê bê tông a1500, thép cọc neo vào đài; bảng cọc (đường kính, ký hiệu, số lượng, cốt mũi, cốt đỉnh, sức chịu tải).
**Cột:** 3 mặt đứng (T1; T2–T5; T6) + mặt cắt. Đoạn nối thép 600 ngay trên sàn đai dày Ø6a110, phần còn lại Ø6a150. Mặt cắt 1-1 cho tầng dưới, 2-2 cho tầng trên cùng (thép nhỏ hơn). Lớp bê tông ngoài đai 25.
**Dầm chống thấm tầng 1:** tô đặc vị trí trên mặt bằng tường, 1 dòng chú thích: kích thước, thép, đai.
**Dầm sàn từng tầng:** mặt bằng dầm 2 nét, ghi **tên loại dầm** (DẦM DỌC, DẦM NGANG, DẦM PHỤ, DẦM VỊ TRÍ CON SƠN), ô trống gạch chéo (thang máy, thang bộ), vòng tròn lưới thép + dòng "SÀN DÀY 120 MAC BT 250 / THÉP D10 A200, 2 LỚP SOLE". Góc trái dưới: ký hiệu hạ cos sàn (hatch chéo), ký hiệu sàn mở, "CHÚ Ý: THÉP CẦU THANG D10A100, 1 LỚP".
**Chi tiết dầm:** 1 mặt đứng tiêu biểu (nhịp ghi X, Y) + 1 mặt cắt tiêu biểu; hàng dưới là mặt cắt từng loại dầm. ① thép trên, ①a lớp thứ 2 (dầm con sơn), ② thép dưới, ③ đai.
**Bể phốt:** mặt bằng thép đáy, mặt bằng bể (ngăn chứa, lắng, lọc), mặt cắt 1-1, mặt bằng tấm đan, chi tiết tấm đan Đ1, Đ2 kèm SL, ghi chú.

**[ĐỀ XUẤT] – mẫu không có, skill tự đặt cách vẽ (17/12/2026):**
- Thang bộ: mặt cắt từng vế (bậc, bản thang, 2 dầm gối, chiếu nghỉ), thép dọc sát mặt dưới, thép ngang chấm theo bước, thép mũ 2 đầu nếu kỹ sư cho; dim bậc ghi "n x b = L". Mặt bằng kết cấu thang có mũi tên LÊN, 1 thanh tiêu biểu.
- Lanh tô: mặt đứng trong tường gạch (gác 2 đầu), thép trên/dưới, đai rải đủ theo bước từ 50 mm cách mép; mặt cắt 1-1; tên kèm SL.
- Thép sàn: mặt bằng mỗi ô 1 thanh lớp dưới mỗi phương, thép mũ trên gối có dim vươn từ mép dầm; mặt cắt 1-1 có thép cấu tạo dưới thép mũ.
- Dầm nhiều nhịp: thép gia cường gối vẽ ở lớp 2 (giống lớp 2 dầm con sơn của mẫu), dim vươn từ mép gối; đai ghi theo vùng "Ø8a100/800"; mặt cắt 1-1 tại gối, 2-2 giữa nhịp.

**Hatch:** bê tông lót AR-CONC; riêng lót đài trên mặt cắt Đ1, Đ2 là ANSI32; gạch ANSI31; cột SOLID.

## 6. Ghi chú vật liệu nguyên văn (chuyển sang Unicode)
- Móng: bê tông móng mác 300 đá 2x4; lót mác 100 đá 4x6; thép Ø<10 nhóm AI, Rs = 2250 kg/cm2; Ø>10 nhóm AII, Rs = 2800 kg/cm2; cắt nối cốt thép theo quy phạm; kết hợp bản vẽ cấp thoát nước để chờ lỗ đặt ống.
- Cọc D500: bê tông B22.5 (300#), độ sụt 16–18 cm, lót B7,5 (100#), sức chịu tải 85 tấn, sâu đến tầng cát hạt trung (giả định 45 m); "do không có số liệu địa chất nên chiều dài đoạn cọc xác định chính xác sau khi thi công cọc đầu tiên".
- Sàn: dày 120, mác 250. Bể phốt: tấm đan mác 200 (B15) đá 1x2.

## 7. Điểm mẫu KHÔNG có hoặc mâu thuẫn – phải hỏi, không chép
| Vấn đề | Chỗ thấy |
|---|---|
| Không ghi số hiệu tiêu chuẩn nào ("theo quy phạm hiện hành") | mọi tờ |
| Mác bê tông cột, dầm, giằng phần thân: không ghi | tờ cột, dầm |
| Ø = 10 ở móng thuộc nhóm thép nào: bỏ ngỏ (ghi <10 và >10) | tờ đài |
| Cường độ thép ghi khác nhau: 2250/2800 kg/cm2 và 2300/2700 kg/m2 (sai cả đơn vị) | tờ đài – tờ cọc D400 |
| Đai cọc: mặt đứng ghi Ø6a150, mặt cắt ghi Ø8a150 | cọc D400, D500 |
| Sức chịu tải D400: ghi chú 68 T, bảng ghi 65 (vật liệu), 60 (đất nền) | cọc D400 |
| Chi tiết đài Đ1 (SL 03) + Đ2 (SL 05) = 8 đài, khớp 8 cọc D500; **4 đài cọc D400 không có chi tiết** | tờ đài – mặt bằng móng |
| Cọc: có mặt cắt 4-4 (hoặc vết cắt 4) nhưng thiếu 3-3 tương ứng | cọc D500, D400 |
| Tên tờ chi tiết dầm luôn là "TẦNG 2,3,4"; bìa tầng tum, mái vẫn ghi "TẦNG 5" | tờ dầm |
| Không có: bảng thống kê thép, ghi chú chung KC, chi tiết thang bộ, lanh tô, thép sàn chi tiết (chỉ 1 dòng), vách thang máy phần thân, chiều dài neo | cả bộ |

Nhóm thép AI/AII và "mác bê tông" là cách ghi cũ. **Cần kiểm tra** với tiêu chuẩn đang hiệu lực (thiết kế BTCT, thép cốt bê tông, móng cọc, khoan nhồi) trước khi đưa vào hồ sơ; hỏi kỹ sư kết cấu cách ghi.
