# Quy ước trình bày học từ bộ hồ sơ TKTC mẫu (công trình trường học, đã thẩm tra)

Ngày học: 10/12/2026. Nguồn: 34 file .dwg (KT 14, KC 7, Điện 3, Nước 6, TBA 2), khảo sát trên bản sao, in thử 118 tờ.
3 file kết cấu không mở trực tiếp được (AutoCAD chạy ngầm báo lỗi khi mở): đã đọc qua xref được bảng layer, kiểu chữ, kiểu kích thước — cùng quy ước với 4 file kết cấu còn lại (kiểu kích thước đặt tên theo tỷ lệ: TL25, TL100, L50...); phần hình nằm trong Layout nên không đọc được.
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
  Đã xem tờ in: nền kiến trúc vẽ **nét mảnh/xám**, thiết bị và dây vẽ đậm; dây từ thiết bị về hộp nối vẽ **cung cong**; tên hình chữ hoa đậm, to, canh giữa dưới mặt bằng.
  Góc dưới trái mỗi tờ: **bảng ký hiệu** (cột ký hiệu | diễn giải) và sơ đồ nguyên lý nhỏ của mạch trên tờ (vd. chiếu sáng sự cố).
  Báo cháy: vẽ **vòng tròn phạm vi bảo vệ** đầu báo, kèm khối chữ "Yêu cầu bố trí" và bảng kiểm tra diện tích bảo vệ theo phòng.
  Tủ điện: mỗi tủ một sơ đồ nguyên lý, bên dưới có **bảng hàng ngang** (tên mạch, công suất, dòng, tiết diện dây, ống). Tờ chi tiết: lắp đèn, quạt trần, ổ cắm, đi ống xuyên sàn, kèm bảng thống kê vật tư từng tờ.
- **TBA**: mặt bằng tổng thể tuyến cáp trung thế và vị trí trạm (có ghi chú ký hiệu trụ, cáp hiện hữu/lắp mới) → sơ đồ một sợi tổng (đấu nối từ tuyến) → hình thức thi công trụ đấu nối + **bảng khối lượng vật tư trụ** → mặt trước/sau/hông trạm + móng trạm + **bảng khối lượng đào đắp, bê tông** → sơ đồ nguyên lý trạm (khoang trung thế, MBA, hạ thế) → tủ hạ thế/điện kế → tiếp địa trạm (mặt bằng cọc, mặt cắt rãnh) + bảng vật tư.

## 6. Áp dụng trong thư viện vẽ (`scripts/thu_vien/thuvien_ban_ve.py`)
- Tên hình: chữ hoa 3.5 mm giấy, canh giữa dưới hình, gạch chân, dòng dưới `TL: 1/100` (đã làm).
- `d.bang_thep(x, y, [(SH, cấu kiện, Ø, dài 1 thanh, số thanh/CK, số CK)])`: bảng thống kê thép, tổng dài và kg **tự tính** (kg/m = π·d²/4 × 7850 kg/m³). Đã thử: Ø16 9.8 m = 15.47 kg, khớp tính tay.
- `d.ghi_chu_chung(x, y, [dòng...], ky_hieu=[(mã, diễn giải)])`: khối ghi chú chung (+ bảng ký hiệu nếu tờ chưa có `chu_giai`) cho tờ đầu Nước, Điện, PCCC.
- `doc.ket_thuc(thư_mục, tên, che_do="model")`: dàn tờ **trong Model** như bộ mẫu: khung A3 × tỷ lệ, hình được COPY vào khung (bản gốc giữ nguyên), in Window theo `1:tỷ lệ`.
  Hạn chế: mỗi tờ chỉ gom hình **cùng tỷ lệ** (bộ mẫu phóng chi tiết + DIMLFAC, thư viện chưa làm) → có thể nhiều tờ hơn kiểu Layout. Mặc định vẫn `che_do="layout"`. Chạy thử: đặt biến môi trường `HP_CHE_DO=model` cho `chay_thu.py`.
- Báo cháy: vẽ vòng phạm vi bảo vệ quanh đầu báo (bán kính theo thiết bị, bản mẫu ghi GIẢ ĐỊNH).
- Dàn chú thích vật liệu bằng đường dẫn ra **mép ngoài hình**, chữ hoa đầu dòng như bộ mẫu.
- KC: luôn kèm bảng thống kê thép **tính bằng công thức** (không gõ số tay).
- Nước/Điện: tờ đầu luôn có ghi chú chung + bảng ký hiệu.
