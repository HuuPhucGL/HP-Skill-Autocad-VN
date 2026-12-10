# Quy ước trình bày học từ bộ hồ sơ TKTC mẫu (công trình trường học, đã thẩm tra)

Ngày học: 10/12/2026. Nguồn: 34 file .dwg (KT 14, KC 7, Điện 3, Nước 6, TBA 2), khảo sát trên bản sao, in thử 118 tờ.
Số liệu dưới đây là **thống kê thực tế từ bộ mẫu**, không phải trích tiêu chuẩn. Tên dự án, khung tên, đơn vị thiết kế không chép vào skill.

## 1. Cách dàn tờ
- Vẽ toàn bộ trong **Model**, mỗi tờ là một khung tên (block) phóng theo mẫu số tỷ lệ (khung A1/A3 × 100). Layout hầu như không dùng.
  Skill của anh vẫn mặc định **Layout + Viewport A3** theo CLAUDE.md; khi học viên muốn "giống bộ mẫu" thì dàn Model + khung phóng.
- Khung tên: **dải ngang ở đáy tờ, bên phải**, nhiều ô: đơn vị thiết kế, chủ trì, thiết kế, kiểm tra, tên công trình, hạng mục, tên bản vẽ, ký hiệu tờ (KT-xx, KC-xx, CN-xx, Đ-xx), ngày. Khung tên để người dùng chèn (không tự vẽ).
- Một tờ chứa nhiều hình; mỗi hình có **tên hình chữ hoa, gạch chân, ngay dưới hình, canh giữa**, dòng dưới ghi `TL: 1/100` (chữ nhỏ hơn).
- Ghi chú chung, bảng chú thích ký hiệu, bảng thống kê đặt **cột bên phải** tờ hoặc tờ riêng đầu bộ môn.

## 2. Tỷ lệ hay dùng (đếm theo kiểu kích thước + chữ ghi TL)
| Bộ môn | Hình | Tỷ lệ |
|---|---|---|
| KT | Tổng mặt bằng | 1/500 – 1/1000 |
| KT | Mặt bằng tầng, mái, mặt đứng, mặt cắt | 1/100 |
| KT | Thang, WC, chi tiết đá ốp, lan can | 1/50 – 1/25 |
| KT | Chi tiết bậc, sênô, lam | 1/20 – 1/10 |
| KC | Mặt bằng móng, dầm sàn | 1/100 |
| KC | Triển khai dầm (mặt đứng dầm) | 1/40 – 1/50, mặt cắt dầm 1/20 |
| KC | Cột, thang, sàn chi tiết | 1/20 – 1/25 |
| Nước | Mặt bằng cấp thoát | 1/100; WC 1/50; sơ đồ không gian không tỷ lệ |
| Điện | Mặt bằng chiếu sáng, ổ cắm, báo cháy | 1/100 |

## 3. Chữ và kích thước (Model, mm)
- Chữ thường cao **250** (in 1/100 = 2.5 mm), tên hình **300–400**, chữ ghi chú nhỏ **150–200**.
- Kiểu kích thước đặt tên theo tỷ lệ (`100`, `50`, `25`, `TL1-20`...): chữ 250, mũi tên 80–150, DIMSCALE 0.
  Chi tiết phóng to vẽ thật lớn gấp n lần thì đặt **DIMLFAC = 1/n** (50→0.5, 25→0.25, 20→0.2, 10→0.1).
- Bộ mẫu dùng nhiều font VNI/TCVN3 (VNI-Helve-Condense...). **Skill không theo điểm này**: giữ Arial Unicode theo quy chuẩn anh.

## 4. Hatch (mẫu – tỷ lệ phổ biến trong Model)
| Vật liệu | Bộ mẫu dùng |
|---|---|
| Tường/cột bị cắt (KT) | SOLID |
| Gạch xây trên mặt cắt | ANSI31, tỷ lệ 300–600 (1/100) |
| Đất, cát, lớp lót | AR-SAND 2 / ANSI31 + nét đất |
| Mái ngói / tôn | AR-RROOF 200 |
| Bê tông (KC) | AR-CONC 50–120; BTCT mặt cắt dầm SOLID nhỏ hoặc AR-CONC |
| Đá ốp, lát | AR-HBONE 80, CROSS |
| Thảm cỏ | GRASS |
| Thiết bị điện (tủ) | HEX |

## 5. Nội dung từng bộ môn (thứ tự tờ)
- **KT**: tổng mặt bằng + bảng chỉ tiêu → bảng ghi chú vật liệu (sàn, tường, mái, hoàn thiện) → mặt bằng các tầng (trục, kích thước 3 lớp, tên phòng, cao độ) → mặt bằng mái (hatch mái, mũi tên dốc %) → mặt đứng (cao độ từng tầng, chú thích vật liệu bằng đường dẫn) → mặt cắt → thang → WC → chi tiết.
- **KC**: ghi chú chung + bảng vật liệu → mặt bằng móng, định vị cọc/móng → mặt bằng bố trí dầm sàn từng tầng → triển khai dầm (mặt đứng dầm + dãy mặt cắt MC 1-1, 2-2... bên dưới) → cột (mặt đứng thép cột + mặt cắt) → thang → **bảng thống kê thép** (số hiệu, hình dạng, Ø, dài, số lượng, tổng dài, khối lượng) mỗi cấu kiện, tổng hợp cuối.
- **Nước**: ghi chú chung + bảng ống (đường kính, vật liệu) → bảng ký hiệu (hoạt ký hiệu) → mặt bằng cấp thoát từng tầng → mặt bằng WC 1/50 tách cấp / thoát xí / thoát rửa → sơ đồ không gian (trục đứng) → bể tự hoại (mặt bằng, mặt cắt, thép nắp) → bảng thống kê vật tư.
- **Điện / PCCC**: ghi chú, bảng ký hiệu thiết bị (đèn, quạt trần, ổ cắm, đầu báo khói, đèn thoát nạn) → mặt bằng chiếu sáng, ổ cắm, báo cháy, chỉ dẫn thoát nạn từng tầng → sơ đồ nguyên lý tủ điện → chống sét (mặt bằng mái, kim, dây xuống, cọc tiếp địa).
- **TBA**: mặt bằng tổng thể vị trí trạm, mặt bằng trạm, sơ đồ một sợi, chi tiết móng/tiếp địa.

## 6. Áp dụng trong thư viện vẽ
- `Doc.fig(...)` đã ghi tên hình + TL dưới hình: giữ, thêm gạch chân, chữ tên hình cao 3.5 mm giấy, TL 2.5 mm.
- Dàn chú thích vật liệu bằng đường dẫn ra **mép ngoài hình**, chữ hoa đầu dòng như bộ mẫu.
- KC: luôn kèm bảng thống kê thép **tính bằng công thức** (không gõ số tay).
- Nước/Điện: tờ đầu luôn có ghi chú chung + bảng ký hiệu.
