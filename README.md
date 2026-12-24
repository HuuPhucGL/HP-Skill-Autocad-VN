# HP Skill Autocad VN

Bộ skill cho Claude Code để dựng hồ sơ bản vẽ nhà ở Việt Nam, xuất DXF, DWG, PDF và dự toán Excel.
Bộ này do **Nguyễn Hữu Phúc** biên soạn, sửa đổi để khớp quy định làm việc riêng.
Giấy phép Apache 2.0; nguồn gốc và bản quyền gốc: xem file NOTICE và LICENSE.

| | | |
|---|---|---|
| ![KT-01](docs/images/KT-01.png) | ![KT-03](docs/images/KT-03.png) | ![KT-05](docs/images/KT-05.png) |
| KT-01 Mặt bằng tầng 1, tầng 2 | KT-03 Mặt cắt A-A, mặt đứng | KT-05 Cầu thang, lan can |

Ảnh trên chụp từ bản gốc, chưa có nhãn khung tên tạm của bản này.

## Khác gì bản gốc

| Mục | Bản gốc | Bản này |
|---|---|---|
| Tỷ lệ mặt bằng | 1/100 | 1/50 cho dự án mới; bộ mẫu nhà 18m giữ 1/100 |
| Dự toán | Không có cột diễn giải, tỷ lệ chi phí viết trong công thức | Có cột diễn giải và phần trừ, tỷ lệ trong ô riêng, bắt buộc nhập |
| Khối lượng | Theo số truyền vào | Làm tròn 2 số lẻ |
| Khung tên | Khung mẫu | Khung tạm, in nhãn chưa duyệt |
| Số liệu tham khảo | Dùng trực tiếp | Đánh dấu "cần kiểm tra", không làm mặc định |

Chi tiết: [quy định riêng](skills/hp-quy-trinh-ho-so/references/quy-dinh-rieng.md),
[nhật ký thay đổi](CHANGELOG.md).

## Thành phần

| Skill | Phụ trách |
|---|---|
| `hp-quy-trinh-ho-so` | Điều phối 11 bước, điểm kiểm tra, bàn giao |
| `hp-kien-truc` | Mặt bằng, mặt đứng, mặt cắt, khai triển, lát gạch, trần, chống thấm |
| `skill-hp-kien-truc-xd` | Trọn bộ kiến trúc nhà phố theo bộ mẫu TKKT: danh mục tờ, tỷ lệ, chữ, dim, cách vẽ từng loại tờ, danh mục block, danh sách tự kiểm (bản vẽ mẫu và thư viện block không kèm) |
| `hp-ket-cau` | Móng, dầm sàn, chi tiết thép, bảng thống kê thép |
| `skill-hp-ket-cau-xd` | Hồ sơ kết cấu BTCT nhà phố theo bản vẽ kết cấu mẫu: móng, cọc, đài, giằng, cột, dầm, sàn, hố thang máy, bể phốt, thang bộ, lanh tô, thép sàn; thêm mẫu móng băng + thống kê thép; vẽ ngầm bằng accoreconsole, A3, đã vẽ thử 11 tờ |
| `hp-kct-nha-xuong` | Hồ sơ kết cấu thép + bao che nhà xưởng: danh mục tờ song ngữ, đánh số, layer, A2, cách gọi chi tiết từ thư viện block KCT (kèm lệnh KCTCHEN và bộ cài; gói thư viện nhận riêng) |
| `hp-co-dien` | Điện nước, sơ đồ nguyên lý, bảng ký hiệu |
| `hp-bo-cuc-to-giay` | Lưới ô trong Model, Layout A3, Viewport nhiều tỷ lệ |
| `hp-soat-ban-ve` | Soát tự động, bằng mắt và kỹ thuật |
| `hp-du-toan` | Dự toán Excel lấy khối lượng từ bản vẽ |
| `hp-xuat-autocad` | Chuyển DXF sang DWG, xuất PDF |
| `skill_shop_nhom_kinh` | Shop cửa nhôm kính: mặt đứng 1/25, mặt cắt 1/5 ghép profile thật từ bản shop đã duyệt, dàn 1 trang A3, in thử kiểm chứng |

Kèm 5 agent, 3 lệnh (`/ho-so-moi`, `/soat-ban-ve`, `/xuat-dwg`), 4 công cụ trong `tools/`, thư viện
Python `hpcad` và bộ mẫu `examples/nha_pho_5x18m`.

## Skill ngành (64 skill, 10/12/2026)

Khung quy trình theo mẫu `skill_shop_nhom_kinh`: hỏi đầu vào, lấy mẫu đã duyệt, vẽ, dàn A3, in thử kiểm chứng, bài tập học viên. **Đã vẽ thử và in kiểm chứng 10/12/2026** (bản vẽ mẫu trong `vi_du/` của từng skill, số liệu giả định) — thay bằng bộ mẫu duyệt của bạn để dùng thật. Không ghi sẵn số hiệu tiêu chuẩn hay con số bố trí: luôn kiểm tra văn bản hiện hành.

**Nội thất, cảnh quan** (8)

| Skill | Nội dung |
|---|---|
| `skill_noi_that_mat_bang` | Mặt bằng nội thất (bố trí, trần, sàn, điện nội thất) |
| `skill_tu_bep_tu_ao` | Bản vẽ sản xuất tủ bếp, tủ áo |
| `skill_khai_trien_tuong` | Khai triển tường nội thất |
| `skill_bang_vat_lieu` | Bảng vật liệu hoàn thiện và ký hiệu phòng |
| `skill_san_vuon` | Mặt bằng sân vườn |
| `skill_trong_cay` | Bố trí và thống kê cây trồng |
| `skill_ho_ca_tieu_canh` | Hồ cá, tiểu cảnh nước |
| `skill_tuoi_cay` | Hệ tưới cây tự động |

**Hạ tầng, thủy lợi, quy hoạch, địa chính** (13)

| Skill | Nội dung |
|---|---|
| `skill_tuyen_duong` | Bình đồ, trắc dọc, trắc ngang tuyến đường |
| `skill_ket_cau_ao_duong` | Kết cấu áo đường, bó vỉa, vỉa hè |
| `skill_thoat_nuoc_ha_tang` | Thoát nước mưa, nước thải hạ tầng (cống, hố ga) |
| `skill_san_nen` | San nền, khối lượng đào đắp |
| `skill_cau_nho` | Cầu bản, cống chui, công trình nhỏ trên tuyến |
| `skill_kenh_muong` | Kênh mương, cống điều tiết |
| `skill_tram_bom` | Trạm bơm |
| `skill_mang_cap_nuoc` | Mạng cấp nước khu dân cư |
| `skill_xu_ly_nuoc_thai` | Trạm xử lý nước thải (bể xử lý) |
| `skill_quy_hoach_phan_lo` | Quy hoạch phân lô, chỉ giới |
| `skill_ban_do_dia_chinh` | Bản đồ địa chính, thửa đất |
| `skill_trich_do_thua_dat` | Trích đo, tính diện tích thửa từ tọa độ |
| `skill_ho_so_xin_phep` | Bộ hồ sơ xin phép xây dựng nhà ở |

**Cơ khí, công nghiệp, điện năng lượng** (13)

| Skill | Nội dung |
|---|---|
| `skill_co_khi_chi_tiet` | Bản vẽ chi tiết cơ khí |
| `skill_co_khi_lap_rap` | Bản vẽ lắp và bảng kê vật tư (BOM) |
| `skill_ket_cau_thep_gia_cong` | Shop thép gia công (lan can, cầu thang sắt, mái, khung kèo nhỏ) |
| `skill_trien_khai_ton` | Khai triển tấm (tôn, ống, phễu, cút) |
| `skill_ban_ma_bu_long` | Bản mã, liên kết bu lông, ký hiệu hàn |
| `skill_bo_tri_day_chuyen` | Mặt bằng bố trí dây chuyền, máy móc |
| `skill_duong_ong_cong_nghe` | Đường ống công nghệ và sơ đồ P&ID |
| `skill_khi_nen_hoi` | Hệ khí nén, hơi, ống gió công nghiệp |
| `skill_kho_lanh` | Kho lạnh panel |
| `skill_dien_mat_troi` | Điện mặt trời áp mái |
| `skill_tram_bien_ap` | Trạm biến áp, sơ đồ một sợi |
| `skill_tu_dien_cong_nghiep` | Tủ điện: sơ đồ mạch, bố trí thiết bị trong tủ |
| `skill_chieu_sang_ngoai_troi` | Chiếu sáng ngoài trời (đường, sân, bãi xe) |

**Thi công, chuyên ngành nhỏ** (9)

| Skill | Nội dung |
|---|---|
| `skill_bien_phap_thi_cong` | Tổng mặt bằng thi công |
| `skill_coppha_gian_giao` | Bố trí cốp pha, giàn giáo, chống đỡ |
| `skill_hoan_cong` | Bản vẽ hoàn công |
| `skill_do_boc_khoi_luong_tu_cad` | Đo bóc khối lượng trực tiếp từ bản vẽ |
| `skill_bien_quang_cao` | Biển quảng cáo, chữ nổi, mặt dựng alu |
| `skill_mai_ton_mai_ngoi` | Mái tôn, mái ngói: khai triển, xà gồ, máng xối |
| `skill_ho_thang_may` | Hố thang máy gia đình |
| `skill_ho_boi` | Hồ bơi: mặt bằng, mặt cắt, hệ lọc |
| `skill_gian_hang` | Gian hàng triển lãm, booth sự kiện |

**Kiến trúc chi tiết, kết cấu, MEP, PCCC, dạy học** (21)

| Skill | Nội dung |
|---|---|
| `skill_cau_thang` | Chi tiết cầu thang |
| `skill_wc_khai_trien` | Chi tiết WC: mặt bằng, khai triển, lát ốp |
| `skill_tran_thach_cao` | Trần thạch cao |
| `skill_cua_go_cua_thep` | Cửa gỗ, cửa thép, cổng |
| `skill_thong_ke_cua` | Thống kê cửa, ký hiệu cửa |
| `skill_ket_cau_thep` | Kết cấu thép nhà xưởng, khung tiền chế |
| `skill_mong_coc` | Móng cọc, đài cọc, giằng móng |
| `skill_san_dam_thep` | Bố trí thép sàn, dầm |
| `skill_be_nuoc_ham` | Bể nước ngầm, bể tự hoại, tầng hầm nhỏ |
| `skill_dien_chieu_sang` | Điện chiếu sáng nhà ở |
| `skill_dien_o_cam_tu_dien` | Ổ cắm, tủ điện, bảng phụ tải |
| `skill_dien_nhe` | Điện nhẹ: mạng, camera, wifi |
| `skill_cap_thoat_nuoc` | Cấp thoát nước trong nhà |
| `skill_dieu_hoa` | Điều hòa không khí, thông gió |
| `skill_chong_set_tiep_dia` | Chống sét, tiếp địa |
| `skill_pccc_bao_chay` | Hệ thống báo cháy tự động |
| `skill_pccc_chua_chay` | Hệ thống chữa cháy (sprinkler, họng nước, bình) |
| `skill_pccc_thoat_nan` | Thoát nạn, đèn exit, đèn sự cố |
| `skill_shop_drawing_chung` | Khung quy trình shop drawing chung |
| `skill_phoi_hop_bo_mon` | Phối hợp bộ môn, tìm va chạm |
| `skill_bai_tap_hoc_vien` | Sinh đề bài và chấm bài vẽ học viên |

## Cài đặt

Yêu cầu Python 3.10 trở lên và phông Times New Roman.

```bash
/plugin marketplace add HuuPhucGL/HP-Skill-Autocad-VN
/plugin install hp-skill-autocad-vn@hp-autocad
```

Dùng như thư viện Python:

```bash
pip install -e ".[test]"
python -m examples.nha_pho_5x18m.build_ho_so
pytest -q
```

## Giới hạn

- Không thay tính toán kết cấu, không thay chữ ký của người có chứng chỉ hành nghề.
- Thư viện chưa tạo Text style và Dim style Annotative.
- Chưa có file mẫu `.dwt`, khung tên, CTB, định mức và đơn giá riêng.
- Tên layer chưa đối chiếu TCVN; mã hiệu công tác chưa đối chiếu định mức.
- Bộ soát chưa đọc chữ trong kích thước và chữ trên giấy; vẫn phải nhìn ảnh.

## Giấy phép

[Apache License 2.0](LICENSE). Ghi công và thông báo sửa đổi: [NOTICE](NOTICE).
