# Kiến trúc công trình công cộng nhiều tầng

Rút ngày 23/12/2026 từ một bộ hồ sơ thiết kế thi công công trình công cộng nhiều khối (trường học 4 tầng, đã thẩm tra).
**Mọi con số dưới đây là số liệu của hồ sơ mẫu, để hiểu cách thể hiện, không chép sang dự án khác.** Số hiệu tiêu chuẩn ghi theo hồ sơ mẫu: **cần kiểm tra hiệu lực**. Dòng **[ĐỀ XUẤT]** là ý kiến của skill.

Dùng khi công trình là trường học, trụ sở, nhà nhiều khối. Nhà phố vẫn theo `quy_cach_mau.md`.

## 1. Thứ tự tờ của một khối
1. Thuyết minh bậc chịu lửa, vật liệu hoàn thiện (xem `skill_pccc_thoat_nan`) và mặt bằng thoát nạn từng tầng.
2. Ghi chú chung, bảng lớp hoàn thiện, bảng chỉ tiêu (diện tích xây dựng, diện tích sàn, diện tích sử dụng, hệ số K).
3. Mặt bằng từng tầng 1/100, kèm chi tiết hộp gen `HG-01...` 1/20–1/25.
4. Mặt bằng tường hồi mái, mặt bằng mái; chi tiết sê nô, khe lún, thang lên mái.
5. Mặt đứng 1/100; trích đoạn mặt đứng 1/50 và 1/25; lam nhôm.
6. Mặt cắt; lan can; thang; WC; bục giảng, sảnh, ram dốc, bậc cấp.
7. Chi tiết cửa và bảng thống kê cửa.

Mẫu để khung A1 tỷ lệ 1/100; A3 thì tách khối nhà dài làm 2 tờ có đường nối tờ, không thu nhỏ tỷ lệ **[ĐỀ XUẤT]**.

## 2. Mã lớp hoàn thiện
Khai báo **một lần** ở tờ ghi chú, chỗ khác chỉ ghi mã trong ô thoi: `N1..N4` nền sàn, `T1..T3` tường, `M1..M3` mái, `NT` thang. Mặt cắt, WC, chi tiết đều dẫn về mã này.

| Mã | Cấu tạo trong mẫu (từ trên xuống) |
|---|---|
| Nền tầng 1 | gạch granite 600x600; vữa B5 dày 20; bê tông đá 10x20 B12,5 dày 80; đất đắp K≥0,85 |
| Sàn WC | gạch chống trơn 300x600; vữa dày 20 tạo dốc 2%; 3 lớp chống thấm; sàn BTCT; trần thạch cao khung nổi 600x600 |
| Thang | đá granite dày 20; bậc xây gạch không nung; bản thang BTCT |
| Mái bằng, sàn bồn nước | vữa dốc 2% mỏng nhất 20; 3 lớp chống thấm; ngâm nước xi măng; sàn BTCT |
| Mái ngói | ngói 22 viên/m²; li tô 30x30x1,4; cầu phong 25x50x1,4 a500; xà gồ 50x100x2,0 a900 gác tường hồi 200 |
| Tường | gạch không nung 80x80x180, xây trát vữa B5 dày 15; ốp WC cao 2400, phòng học 1500, hành lang 1100 |

## 3. Chi tiết phải có
- **Chỗ tiếp giáp tường – cột, dầm:** lưới thép chống nứt trước khi trát.
- **Khe lún:** xốp chèn + keo PU, nẹp nhôm che; vẽ riêng cho sàn, tường, mái.
- **Lan can:** hai loại, thoáng (tay vịn tròn + thanh đứng cách 100) và đặc (tường xây + tay vịn). Bảng thống kê theo chiều dài `L=… – SL`.
- **Hành lang hở:** rãnh thu nước, ống thu ngang vào ống đứng; cốt thấp hơn phòng.
- **Sảnh kính:** kính 12 mm, chân nhện inox, bán kèo thép, cáp treo; ghi rõ do ai thiết kế chi tiết.
- **Người khuyết tật:** ram dốc, WC riêng có tay vịn (`skill_wc_khai_trien`).

## 4. Tổng mặt bằng
Hiện trạng → **định vị** (gốc O tại giao lưới tọa độ; bảng góc + khoảng cách từng khối; ±0,000 của từng khối ứng với cao độ quốc gia nào) → mặt bằng mái → đường xe chữa cháy → sân đường, cây xanh → hàng rào theo mốc ranh → cột cờ, ram dốc.
