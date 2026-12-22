# Quy cách rút từ bộ mẫu TKKT

Đo trên bản sao ngày 22/12/2026, 79 tờ. Dòng ghi **[ĐỀ XUẤT]** là ý kiến của skill; còn lại là cách làm của mẫu.

## 1. Tổ chức file
- Mẫu vẽ 1:1 trong Model, mỗi tờ là một khung phóng to, in Window; Layout không dùng. Dự án mới hỏi anh cách nào; dùng Layout thì mỗi hình một viewport khóa tỷ lệ.
- Mỗi phần mở đầu bằng tờ bìa chữ lớn và tờ danh mục 3 cột: số thứ tự, tên bản vẽ, số hiệu; chia hai nửa trái phải.
- Khung tên của mẫu là dải ngang dưới đáy: vùng vẽ rộng hết khổ, cao từ 41 đến 295 mm trên giấy A3.

## 2. Tỷ lệ (đo bằng bề rộng khung / 420; ô tỷ lệ trong mẫu để trống)
| Loại tờ | Mẫu | **[ĐỀ XUẤT]** |
|---|---|---|
| Mặt bằng các loại | 1/48,3 | 1/50 |
| Mặt đứng, mặt cắt | 1/57,9 | 1/50, không vừa thì 1/75 |
| WC | 1/33 đến 1/39,6 | 1/25 hoặc 1/30 |
| Phòng giặt | 1/23,8 | 1/25 |
| Thang: mặt bằng / mặt cắt | 1/26,8 / 1/38,3 | 1/25 / 1/40 |
| Lan can thang | 1/50,1 | 1/50, nút 1/10 |
| Lan can ban công, mái sắt, cửa sổ | 1/19,4 | 1/20 |
| Chi tiết cửa | 1/31 đến 1/34,5 | 1/25 hoặc 1/30 |

## 3. Chữ và kích thước (mm trên giấy)
| Đối tượng | Cao chữ |
|---|---|
| Tên hình trên mặt bằng (góc dưới phải, sát trên dải khung tên) | 3,7–4,1 |
| Tên hình chi tiết (canh giữa dưới hình) | 3,2–3,5 |
| Cao độ | 2,9 |
| Tên phòng (trong khung chữ nhật) | 2,2–2,5 |
| Ghi chú, chỉ dẫn vật liệu | 2,2–2,7 |
| Số kích thước | 3,3 mặt bằng; 2,4–2,6 chi tiết |

Dim gạch xiên, không số lẻ. Chữ cao 2,5 mm cho dim mặt bằng là đủ khi hình dày **[ĐỀ XUẤT]**.

## 4. Mặt bằng: phần chung
- Vòng trục đường kính khoảng 12 mm ở cả bốn phía: số trên và dưới, chữ trái và phải. Trục là nét gạch chấm mảnh.
- Trục đi qua tim tường/cột biên; dim tim trục có thêm đoạn từ tim tới mép ngoài tường ở hai đầu.
- Dim ngoài xếp từ trong ra: lỗ cửa và mảng tường → khoảng trục → tổng.
- Bậc thang ghi số bậc lẻ, mũi tên hướng lên; hộp kỹ thuật có block riêng; ô thông tầng gạch chéo.

## 5. Từng loại mặt bằng
| Tờ | Có thêm | Không có |
|---|---|---|
| Nội thất | đồ đạc, tên phòng trong khung (WC thêm ô diện tích), cao độ từng phòng, 2 lớp dim ngoài | dim lỗ cửa, hatch tường |
| Tường xây | tường hatch gạch, cột đặc, lớp dim lỗ cửa bên ngoài, dim trong nhà, ký hiệu cắt A-A đến D-D (vòng tròn + tam giác hướng nhìn), khung trích "xem chi tiết KT-xx" | đồ đạc |
| Mái | dốc i%, phễu thu, tường chắn mái, tum, bồn nước | |
| Chống thấm | hatch chấm vùng chống thấm (gồm phần vén chân tường), ghi chú các bước ở góc dưới trái | đồ đạc |
| Lát nền | lưới gạch vẽ đúng cỡ viên, **ký hiệu viên lát đầu tiên** với 2 mũi tên hướng lát, dim từ viên đó tới tường, hàng ô mẫu vật liệu ở đáy | đồ đạc |
| Bố trí cửa | mỗi cửa một vòng tròn: ký hiệu / rộng x cao / cốt bậu; chú giải phóng to một vòng tròn mẫu | đồ đạc |
| Điện, nước | nền kiến trúc mờ, thiết bị + tuyến đậm, bảng ký hiệu | dim kiến trúc |

## 6. Mặt đứng, mặt cắt
- Đường cao độ gạch chấm chạy suốt, ký hiệu cao độ ở **cả hai bên**. Dim đứng 3 lớp: chi tiết, chiều cao tầng, tổng. Vòng trục ở đáy.
- Mặt đứng: ghi vật liệu bằng đường dẫn nét đứt, chữ xếp thẳng cột bên ngoài hình.
- Mặt cắt: sàn, dầm, lanh tô bị cắt hatch bê tông; tường cắt hatch gạch; tên phòng gạch chân; nền vẽ đủ lớp. Nút phức tạp khoanh nét đứt rồi phóng to cạnh bên, nối bằng đường cong nét đứt.
- Tờ cấu tạo vật liệu: mỗi loại sàn một mã trong vòng tròn, liệt kê lớp từ trên xuống: BC (ban công), S (sàn), MS (mái sáng), M (mái bằng), N (nền), SW (sàn WC). Mã đó ghi lại trên mặt cắt.

## 7. WC, phòng giặt
- Ba phần tư trái: mặt bằng thiết bị, mặt bằng lát nền (viên định vị, i%, phễu thu, cốt thấp hơn sàn), các mặt cắt có chiều cao ốp, trần, thiết bị. Một phần tư phải: bảng thiết bị, phụ kiện, ghi chú.
- Chiều cao lắp từng món dim từ **sàn hoàn thiện** và lấy theo catalog thiết bị anh chọn.

## 8. Thang
- Mặt bằng từng vế: số bậc lẻ, vòng tròn điểm đầu, mũi tên lên, rộng bậc, chiếu nghỉ, lỗ thang.
- Mặt cắt: dim từng cổ bậc và dòng tổng `n x h = H`; tổng phải bằng chiều cao tầng.
- Lan can: mặt đứng khai triển, khoảng cách thanh, tay vịn, chân liên kết; chi tiết mũi bậc phóng to. Bản thang lấy theo kết cấu.

## 9. Cửa
- Mỗi cửa đủ: **mặt đứng + mặt cắt 1-1 + mặt bằng**; hai cửa một tờ, ngăn bằng nét đứt.
- Cốt lanh tô, cốt bậu, cốt hoàn thiện; chữ BÊN NGOÀI / BÊN TRONG; chiều mở.
- Bảng dưới mỗi cửa: ký hiệu, quy cách, kích thước, số lượng, vị trí. Số lượng đếm lại từ mặt bằng bố trí cửa.

## 10. Điện, nước
- Điện: ổ cắm + mạng + camera; điện mặt trời; đèn + công tắc; điều hòa; lắp đặt điều hòa; sơ đồ tổng và từng tầng; nguyên lý; chống sét.
- Nước: sơ đồ cấp → mặt bằng cấp từng tầng → sơ đồ thoát → mặt bằng thoát từng tầng → bể → hố ga → chi tiết lắp đặt.
- Sơ đồ không theo tỷ lệ thì ghi rõ "không theo tỷ lệ".

## 11. Nét và hatch (quy sang layer chuẩn HP)
| Đối tượng | Nét mẫu (mm) |
|---|---|
| Bê tông cắt | 0,50 |
| Tường cắt | 0,40 |
| Chữ | 0,25 |
| Dim | 0,13 |
| Nét thấy, hoa văn mảnh | 0,09 |
| Hatch | 0,05 |

Nét khuất HIDDEN, trục CENTER. Hatch ngoài (gạch xây, gỗ, đá) cần file .pat; máy nhận không có sẽ mất hatch, nên thay bằng hatch sẵn của AutoCAD: tường ANSI31, bê tông AR-CONC **[ĐỀ XUẤT]**.
