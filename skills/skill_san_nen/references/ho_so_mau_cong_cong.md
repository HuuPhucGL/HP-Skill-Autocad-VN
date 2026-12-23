# San nền theo lưới ô vuông

Rút ngày 23/12/2026 từ một bộ hồ sơ thiết kế thi công công trình công cộng nhiều khối (trường học 4 tầng, đã thẩm tra).
**Mọi con số dưới đây là số liệu của hồ sơ mẫu, để hiểu cách thể hiện, không chép sang dự án khác.** Số hiệu tiêu chuẩn ghi theo hồ sơ mẫu: **cần kiểm tra hiệu lực**. Dòng **[ĐỀ XUẤT]** là ý kiến của skill.

## Cách thể hiện
- Lưới 20x20 m; mỗi nút lưới 3 số: **thiết kế, tự nhiên, chênh cao** (+ đắp, − đào).
- Giữa ô: vòng tròn hai dòng, trên là diện tích ô (m²), dưới là khối lượng (m³). Cuối mỗi cột lưới có ô tổng đắp, tổng đào.
- Đường đồng mức thiết kế ghi cao độ đậm ở mép tờ; mốc san lấp ghi cao độ và khoảng cách tới 2 mốc ranh.
- Phần nằm ngoài ranh (đường kết nối, taluy) hatch riêng và tính riêng. Có hình cắt taluy.
- Thuyết minh trên tờ: hiện trạng, dốc san nền (mẫu 1%), chiều dày bóc hữu cơ (mẫu 0,1 m), độ chặt (mẫu K0,90), bảng khối lượng.

## Bảng khối lượng
Đắp trong ranh + bù phần bóc hữu cơ trong, ngoài ranh → tổng đắp → x hệ số tơi xốp → đất phải chở. Ví dụ mẫu: 9517,82 + 938 + 1145 = 11600,8; x 1,1 = 12761 m³. Hệ số theo loại đất và định mức của dự án.

## Tự kiểm
- [ ] Chênh cao = thiết kế − tự nhiên ở mọi nút (chạy Excel).
- [ ] Tổng diện tích các ô = diện tích ranh san nền.
- [ ] Tổng cột = tổng ô = bảng khối lượng.
- [ ] Diện tích bóc hữu cơ nhân chiều dày = khối lượng ghi trong bảng.
- [ ] Cao độ san nền khớp ±0,000 từng khối và cao độ hố ga.
