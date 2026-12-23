# Lỗi của bộ mẫu và danh sách tự kiểm

## Lỗi thấy trong mẫu, không lặp lại
| Lỗi | Cách tránh |
|---|---|
| Tên trong danh mục khác tên trên tờ (cửa sổ, lan can) | sinh danh mục từ tên tờ |
| Tờ tầng 2, 3 chép từ tầng 1 còn chữ "tầng 1" | tìm chữ "tầng" trên từng tờ |
| Cao độ gõ sai dấu chấm | cao độ luôn 3 số lẻ, đối chiếu bảng cao độ |
| Số kích thước gõ đè | không gõ đè; quét dim có text override |
| Chữ trục khi hoa khi thường | trục chữ luôn viết hoa |
| Chiều dày bản thang khác hồ sơ kết cấu | lấy theo kết cấu |
| Ô tỷ lệ để trống | ghi tỷ lệ dưới tên hình |

## Trước khi giao
- [ ] Mọi số liệu truy được nguồn; số giả định ghi "GIẢ ĐỊNH".
- [ ] Trục, cột, tường giống nhau trên mọi mặt bằng, mặt cắt, bản kết cấu.
- [ ] Dim cộng dồn bằng dim tổng ở cả bốn phía.
- [ ] Cổ bậc x số bậc = chiều cao tầng; số bậc mặt bằng = mặt cắt.
- [ ] Mỗi ký hiệu cắt, khung trích đều có hình tương ứng và đúng số tờ.
- [ ] Mỗi cửa trên mặt bằng có chi tiết; số lượng trong bảng = đếm trên mặt bằng.
- [ ] WC, ban công, sân thượng: cốt thấp hơn sàn, có i% và phễu thu; khớp tờ chống thấm.
- [ ] Mã cấu tạo sàn trên mặt cắt có trong tờ cấu tạo vật liệu.
- [ ] Block chèn đúng cỡ thật (bản vẽ `INSUNITS = 4`; mọi block thư viện chèn tỷ lệ 1, riêng ký hiệu theo mm giấy nhân mẫu số tỷ lệ).
- [ ] Không còn block khung tên mẫu; vùng khung tên trống.
- [ ] Không còn font TCVN3/VNI/SHX, tên khách, tên công ty của file mẫu.
- [ ] In từ Model và in từ Layout ra giống nhau (hình, cỡ chữ, tỷ lệ); mỗi tờ có đủ vùng in trong Model.
- [ ] In bằng file CTB của anh, xem ảnh từng tờ: chữ không đè nét, không tràn khung.
