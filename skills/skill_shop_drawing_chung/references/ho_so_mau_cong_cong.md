# Tổ chức trọn bộ hồ sơ công trình công cộng nhiều khối

Rút ngày 23/12/2026 từ một bộ hồ sơ thiết kế thi công công trình công cộng nhiều khối (trường học 4 tầng, đã thẩm tra).
**Mọi con số dưới đây là số liệu của hồ sơ mẫu, để hiểu cách thể hiện, không chép sang dự án khác.** Số hiệu tiêu chuẩn ghi theo hồ sơ mẫu: **cần kiểm tra hiệu lực**. Dòng **[ĐỀ XUẤT]** là ý kiến của skill.

## 1. Chia file, đánh số
| Nhóm | File |
|---|---|
| Tổng thể | hiện trạng, định vị, mái, đường xe chữa cháy, sân đường, cây xanh, hàng rào |
| Kiến trúc | **mỗi khối nhà một file** (hành chính, phục vụ học tập, khối phòng học, nhà đa năng, hành lang cầu nối) |
| Hạng mục phụ | nhà xe, bể xử lý nước thải, bể nước ngầm + nhà che bơm, nhà rác, nhà bảo vệ, cổng hàng rào |
| San nền | một file |
| Kết cấu | mỗi khối một file; hạng mục phụ gộp; tường rào riêng |
| Trung thế | mặt bằng tuyến; trạm biến áp |
| PCCC | báo cháy + chống sét + đèn thoát nạn chung một file |
| Điện | điện + điện nhẹ chung một file |
| Nước | tổng thể riêng, sau đó mỗi khối một file |

- Số tờ có tổng số tờ của từng khối: `KT: 03/15`, `KC: 12/33`, `Đ.01/08`, `N: 07/8`, `CAM.01/02`. Nhờ vậy biết ngay thiếu tờ.
- **[ĐỀ XUẤT]** dự án nhiều khối thêm mã khối: `KT-A-03/15`. Nhà phố một khối giữ `KT-01`.

## 2. Mặt bằng nền dùng chung
Tầng nào cũng vẽ lại nền kiến trúc ở cả PCCC, điện, nước, báo cháy. Mẫu chép tay nên lệch nhau. **[ĐỀ XUẤT]** mỗi tầng một file nền kiến trúc, bộ môn khác gắn XREF, layer nền xám mảnh.

## 3. Soát chéo toàn bộ hồ sơ
Các lỗi dưới đây có thật trong bộ mẫu dù đã thẩm tra. Soát đủ trước khi giao:
| Lỗi đã gặp | Cách soát |
|---|---|
| Tên tờ trong khung tên chép từ tờ khác (tờ nước mang tên tờ móng) | xuất danh sách tên tờ, so với tên hình lớn nhất trong tờ |
| Công suất trạm xử lý nước thải ở tờ tổng thể khác tờ chi tiết | mỗi thông số chỉ lấy từ một bảng gốc |
| Tiết diện cáp tổng ở sơ đồ nguyên lý khác mặt bằng tuyến | lập bảng cáp: điểm đầu, điểm cuối, loại, dài |
| Công suất, hệ số đồng thời ở sơ đồ tủ tổng khác thuyết minh trạm | một bảng phụ tải cho cả hai |
| Dung lượng tụ bù trên hình khác bảng tính | như trên |
| Dốc ghi `i=12%` cạnh `i=1/12` (1/12 = 8,33%) | chọn một cách ghi |
| Ghi chú "toàn bộ ống uPVC" trong khi ống cấp dùng PPR | ghi chú vật liệu theo từng hệ |
| Diện tích đất, diện tích xây dựng khác nhau giữa các tờ | bảng chỉ tiêu nằm ở một tờ, tờ khác không ghi lại |
| Chiều dài cáp, số trụ trong thuyết minh khác bản vẽ | so lại khi sửa tuyến |
| Tháng hoàn thành hồ sơ khác nhau giữa các tờ | đặt bằng trường dữ liệu chung |
| Bảng ký hiệu ghi đèn huỳnh quang, bản vẽ dùng đèn LED | ký hiệu lấy từ bảng thiết bị |
| Hàng trăm layer, tên `1, 2, 3` | dùng bảng layer chuẩn HP |
| Thuyết minh mang tên công trình khác | tìm tên dự án cũ trong mọi file, kể cả Word |

## 4. File tham khảo theo bộ môn
Mỗi skill ngành có `references/ho_so_mau_cong_cong.md` riêng: thứ tự tờ, chi tiết phải có, lỗi cần tránh.
