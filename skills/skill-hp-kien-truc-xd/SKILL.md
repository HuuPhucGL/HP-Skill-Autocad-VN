---
name: skill-hp-kien-truc-xd
description: Triển khai trọn bộ hồ sơ bản vẽ kiến trúc thi công nhà phố / nhà ở trong AutoCAD theo quy cách bộ mẫu TKKT của anh Phúc - danh mục KT-01..KT-41 và phần điện, nước; mặt bằng nội thất, tường xây, mái, mặt đứng, mặt cắt, chi tiết WC, thang, lan can, chống thấm, lát nền, bố trí cửa, chi tiết cửa; gọi block từ thư viện HP-LIB, dàn A3, in PDF, tự kiểm. Dùng khi anh Phúc gọi /skill-hp-kien-truc-xd, hoặc nói "triển khai kiến trúc", "vẽ hồ sơ kiến trúc", "bộ KT", "triển khai như bản mẫu", "mặt bằng tường xây", "mặt bằng bố trí cửa", "chi tiết cửa", "chèn block mẫu", kể cả khi không nhắc tên skill.
---

# Hồ sơ kiến trúc nhà phố theo bộ mẫu TKKT

Ngày viết: 22/12/2026. Quy cách đo từ bộ mẫu 79 tờ (KT, Đ, N) đặt trên máy anh Phúc, không kèm repo.

| Cần gì | Đọc file |
|---|---|
| **Công trình công cộng, nhiều khối**: kiến trúc công trình công cộng nhiều tầng | `references/ho_so_mau_cong_cong.md` |
| Danh mục tờ, tỷ lệ, chữ, dim, cách vẽ từng loại tờ | `references/quy_cach_mau.md` |
| Tên block cần gọi cho từng việc | `references/block_thu_vien.md` |
| Lỗi của bộ mẫu không được lặp lại, danh sách tự kiểm | `references/tu_kiem.md` |

## 0. Nguyên tắc
- Kích thước, cao độ, vật liệu, thiết bị: lấy từ hồ sơ dự án. Thiếu thì hỏi gộp một lần. **Con số trong bộ mẫu là của công trình khác, chỉ để hiểu cách trình bày, không chép sang.**
- Không ghi số hiệu tiêu chuẩn hay tên hãng vật liệu theo mẫu. Có dùng thì ghi "cần kiểm tra".
- Làm trên bản sao, chạy ngầm bằng accoreconsole; không chiếm chuột, không ghi đè file gốc.
- Không dùng khung tên có trong mẫu, không vẽ khung mới. Chừa trống vùng khung tên cho anh tự chèn (mục 3).
- Chữ Arial Unicode, Annotative; mẫu dùng font TCVN3/VNI nên chỉ học cách đặt chữ, không lấy style.

## 1. Quy trình
1. **Nhận hồ sơ:** mặt bằng, chiều cao tầng, danh sách cửa, thiết bị WC, vật liệu sàn, kết cấu (cột, dầm). Trình bày: mặc định **cả Model và Layout** (mục 3), không hỏi lại. Hỏi: khung tên nằm cạnh phải hay cạnh dưới.
2. **Chốt danh mục tờ** theo mục 2, bỏ tờ không có, báo anh duyệt.
3. **Vẽ mặt bằng tường xây trước** (trục, cột, tường, lỗ cửa, thang, hộp kỹ thuật). Đây là nền chung: nội thất, cửa, lát nền, chống thấm, điện, nước đều dùng lại, không vẽ lại từng tờ.
4. **Mặt cắt, mặt đứng** dóng từ mặt bằng; cao độ khớp kết cấu.
5. **Chi tiết** WC, thang, lan can, cửa, chống thấm. Mỗi chi tiết phải có ký hiệu trích trên mặt bằng.
6. **Chèn block** theo `block_thu_vien.md`; không có thì tìm trong catalog, sau đó mới vẽ mới.
7. **Dàn A3, in PDF, xem từng tờ bằng mắt**, đối chiếu `tu_kiem.md`.
8. **Giao:** .dwg vào `02-Ban ve CAD`, PDF vào `03-PDF xuat ban`, tên `YYMMDD - Tên dự án - Địa chỉ`. Báo phần giả định, phần chờ, mục cần kiểm tra.

## 2. Danh mục tờ (thứ tự theo mẫu)
| Nhóm | Tờ |
|---|---|
| DM | Danh mục bản vẽ |
| Mặt bằng nội thất | từng tầng, mái |
| Mặt bằng tường xây | từng tầng, mái |
| Mặt đứng, chi tiết mặt ngoài | mặt đứng; lan can ban công; mái sắt; cửa sổ |
| Mặt cắt | A-A (dọc), B-B, C-C, D-D; chi tiết cấu tạo vật liệu sàn, nền, mái |
| Khu ướt | từng WC, phòng giặt |
| Thang | mặt bằng thang, mặt cắt thang, lan can thang |
| Chống thấm | mặt bằng từng tầng, chi tiết |
| Lát nền | từng tầng |
| Cửa | mặt bằng bố trí từng tầng, chi tiết từng cửa |
| Điện (Đ), Nước (N) | nền kiến trúc mờ + hệ thống; thiếu số liệu thì làm tờ "CHỜ SỐ LIỆU" |

Đánh số `KT-01, KT-02...` liên tục, tên trong danh mục trùng tên trên tờ.

## 3. Nhớ nhanh
- Mặt bằng 1/50; mặt đứng, mặt cắt 1/50 (không vừa thì 1/75); WC 1/25; thang 1/25; cửa 1/25; chi tiết 1/20 đến 1/10. Mẫu dùng tỷ lệ lẻ, skill quy về số tròn **[ĐỀ XUẤT]**.
- Vòng trục ở **cả bốn phía** mặt bằng. Dim ngoài: chi tiết → trục → tổng.
- Tường xây: tường hatch gạch, cột tô đặc. Nội thất: nét mảnh, không dim đồ.
- Vùng khung tên để trống: khung cạnh phải chừa 350–420 mm (file mẫu 1/50 của anh); khung cạnh dưới chừa 41 mm dưới cùng (kiểu bộ mẫu này).
- **Cả Model và Layout:** mỗi tờ một vùng in A3 trong Model, Layout nhìn vào chính vùng đó; chi tiết khác tỷ lệ đặt vùng in riêng cùng số tờ. Cách làm và 3 lệnh `HPVUNG`, `HPVUNGLAY`, `HPVUNGIN`: `skill_shop_drawing_chung` mục 4.
- Layer theo `11-Chuan-HP`, không mang layer của mẫu sang.

## 4. Skill liên quan
`skill-hp-ket-cau-xd` (kết cấu) · `skill_wc_khai_trien`, `skill_cau_thang`, `skill_thong_ke_cua` (đi sâu từng loại; khác nhau về trình bày thì theo skill này) · `hp-kien-truc` (vẽ bằng thư viện Python `hpcad`) · `skill-hp-ket-cau-xd/scripts/khung_ve.py` (lõi vẽ ngầm, dàn Layout, in PDF dùng chung được).

*Nguyễn Hữu Phúc, 2026, Apache-2.0.*
