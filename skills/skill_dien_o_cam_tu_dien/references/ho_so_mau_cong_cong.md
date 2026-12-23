# Phân cấp tủ điện, sơ đồ nguyên lý, mương cáp

Rút ngày 23/12/2026 từ một bộ hồ sơ thiết kế thi công công trình công cộng nhiều khối (trường học 4 tầng, đã thẩm tra).
**Mọi con số dưới đây là số liệu của hồ sơ mẫu, để hiểu cách thể hiện, không chép sang dự án khác.** Số hiệu tiêu chuẩn ghi theo hồ sơ mẫu: **cần kiểm tra hiệu lực**. Dòng **[ĐỀ XUẤT]** là ý kiến của skill.

## Phân cấp và đặt tên tủ
`MSB` (tủ tổng) → `MDB.n` (khối n) → `MDBn-Tk` (tầng k) → `DB-Tk.Pn` (phòng). Tủ riêng cho PCCC và chiếu sáng sự cố lấy điện trước áp tô mát tổng, dùng cáp chống cháy. Tên tủ trên mặt bằng, sơ đồ, bảng cáp phải trùng nhau.

## Tờ cần có
Tổng thể cấp điện 1/400 (tuyến, hố ga cáp, cọc mốc) → sơ đồ MSB → sơ đồ tủ PCCC, tủ chiếu sáng sự cố → **mặt cắt mương cáp** loại 1–2 lộ, 3–4 lộ → hố ga cáp → từng khối.

## Số liệu mẫu (kỹ sư điện xác nhận)
- Ổ cắm 2x2,5 + E2,5; ống D20/25; cao 1500; RCBO 30 mA; máng cáp treo ty M10 cách 2 m.
- Màu dây: pha đỏ, vàng, xanh; trung tính đen; đất vàng sọc xanh.
- Mương cáp từ dưới lên: cát lót 100, ống luồn cáp, cát phủ, gạch thẻ, băng cảnh báo, đất K0,9.

## Tự kiểm
- [ ] Bảng cáp: điểm đầu, điểm cuối, loại, dài, ống luồn; khớp cả sơ đồ, mặt bằng, dự toán (mẫu lệch dây trung tính 70 và 95).
- [ ] Bảng phụ tải ở MSB = bảng phụ tải trong thuyết minh trạm biến áp.
- [ ] Đường kính ống luồn đủ so với cáp.
