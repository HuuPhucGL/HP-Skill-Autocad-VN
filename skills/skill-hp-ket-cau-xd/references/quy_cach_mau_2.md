# Quy cách mẫu 2: nhà phố 3 tầng, móng băng, có bảng thống kê thép

Đo trên bản sao ngày 22/12/2026, 36 tờ. Dùng khi công trình **móng băng**, hoặc khi cần thép sàn 2 lớp riêng tờ, lanh tô, thang, thống kê thép (mẫu 1 không có). Mẫu 1 (`quy_cach_mau.md`) dùng cho cọc khoan nhồi, thang máy, bể phốt.
Số liệu trong file này là ví dụ của một công trình khác, **không chép sang**. **[ĐỀ XUẤT]** là ý kiến của skill.

## 1. Danh mục tờ
| Số trong mẫu | Tờ |
|---|---|
| GC-01 đến GC-04 | Ghi chú chung: tải trọng, vật liệu, lớp bảo vệ, neo nối, cấu tạo điển hình |
| KC-01, 02, 03 | Mặt bằng móng; định vị cổ cột; chi tiết móng băng, giằng móng, cổ cột |
| KC-04, 05 | Giằng chân tường (mặt bằng + chi tiết cùng tờ); thống kê thép móng |
| KC-08, 09, 10 | Định vị cột; chi tiết cột; thống kê thép cột (06, 07 không có trong mẫu) |
| KC-11 đến 16 | Sàn tầng 2: mặt bằng kết cấu; thép sàn lớp dưới; thép sàn lớp trên; chi tiết dầm (2 tờ); thống kê |
| KC-17 đến 22, 23 đến 28 | Lặp bộ 6 tờ cho tầng 3, mái |
| KC-29 đến 32 | Mặt bằng lanh tô từng tầng; chi tiết lanh tô + thống kê |
| KC-33, 34 | Chi tiết thang từng đoạn tầng |

Dự án mới đánh số liên tục, không để trống số.

## 2. Tỷ lệ, chữ
| Tờ | Mẫu (khung/420) | **[ĐỀ XUẤT]** |
|---|---|---|
| Mặt bằng các loại, thống kê | 1/54,8 | 1/50 |
| Chi tiết dầm | 1/28,6 | dọc 1/25, mặt cắt 1/20 |
| Thang | 1/55,7 | 1/25 |
| Móng | khung 1/47,6, hình vẽ phóng | 1/25 |

Cao chữ trên giấy: ghi thép 2,1–2,2; tên hình 4,0 gạch chân; tên cấu kiện 2,9–3,4; tiêu đề ghi chú 2,9–3,0; dim 2,1–2,9. Vòng số hiệu thép bán kính 2,1. Khung tên của mẫu ở đáy tờ (chừa 41 mm dưới cùng); file mẫu của anh chừa cạnh phải: hỏi anh khi bắt đầu dự án.

## 3. Đặt tên cấu kiện
- Móng băng `MB1, MB2...`, giằng móng `GM1`, cổ cột `CC1`, giằng tường `GT1`, dầm móng `DM1`, cột `C1`, lanh tô `LT-1`.
- Dầm `D<số tầng - 1>-<thứ tự>`: D1-x là dầm sàn tầng 2, D2-x tầng 3, D3-x mái. Trên mặt bằng ghi kèm tiết diện: `D1-1 (220x400)`.
- Tên chi tiết ghi số lượng và chiều dài: `D1-1 (SL= .., L= ..m)`.

## 4. Cách thể hiện
- **Mặt bằng móng băng:** cánh móng có hatch, sườn móng 2 nét, cột hatch; tên từng dải ngay trên dải. Chi tiết là mặt cắt ngang từng loại, đủ lớp lót, cao độ đáy, thép chịu lực, thép phân bố, thép sườn, đai.
- **Mặt bằng kết cấu sàn:** cạnh dầm nằm dưới sàn là **nét đứt**; tên dầm, tên cột; cao độ sàn; vùng hạ cốt hatch riêng; ô trống tô góc đen. Chú giải ký hiệu và ghi chú ở hai góc dưới.
- **Thép sàn:** tách 2 tờ, lớp dưới và lớp trên. Mỗi vùng vẽ **một thanh tiêu biểu** có đường phạm vi, ghi `Ø..a..` và số hiệu tròn; thép mũ dim đoạn vươn từ mép dầm.
- **Dầm dài:** mặt đứng cắt đôi thành "ĐOẠN 1/2", "ĐOẠN 2/2" để giữ tỷ lệ. Dim trên: điểm cắt thép gia cường. Dim dưới: vùng đai kèm số đai, vd `13Ø6a100 / 10Ø6a200 / 13Ø6a100`. Mặt cắt 1-1 tại gối, 2-2 giữa nhịp.
- **Dầm ngắn một nhịp:** chỉ một mặt cắt trong ô nét đứt.
- **Cột:** bảng theo tầng, mỗi tầng một hàng ngăn bằng nét đứt: mặt đứng có đoạn nối thép, mặt cắt, hình đai, cao độ bên phải.
- **Lanh tô:** lưới ô, mỗi ô tên, L, SL, mặt cắt. Block động: `KC_LANHTO_THEP_DUOI_DAI_C`, `KC_LANHTO_THEP_TREN_DUOI_DAI_C`, `KC_LANHTO_4_THANH_DAI_KIN`.
- **Thang:** mặt bằng kết cấu + mặt bằng thép + mặt cắt + thống kê + ghi chú trên một tờ.

## 5. Bảng thống kê thép
Cột: cấu kiện (SL) | số hiệu | hình dạng, kích thước | Ø | dài 1 thanh | SL 1 cấu kiện, toàn bộ | tổng dài (m) | trọng lượng (kg). Block hàng: `KC_BTK_TIEU_DE`, `KC_BTK_THANH_THANG`, `KC_BTK_THANH_BE_1_DAU`, `KC_BTK_THANH_BE_2_DAU`, `KC_BTK_DAI_KIN`, `KC_BTK_DAI_C`.

Quy tắc suy ra khi tính lại số trong mẫu:
- Thanh dài phải nối: cộng thêm đoạn nối cho mỗi mối (mẫu dùng 40Ø). Ví dụ 12950 + 40x18 = 13670.
- Đai kín: 2 x (rộng + cao lõi) + 2 x 60. Lõi 170x350 thành 1160.
- Trọng lượng = tổng dài x kg/m; Ø6 dùng 0,222 kg/m: 204,16 m ra 45,3 kg.

Chiều dài nối, móc, lớp bảo vệ phải lấy theo kỹ sư kết cấu của dự án. Bảng Excel dùng công thức, tổng làm tròn 2 số lẻ.

## 6. Khung nội dung ghi chú chung (điền số theo kỹ sư)
Tĩnh tải, hoạt tải · cấp bê tông từng cấu kiện, bê tông lót · nhóm thép theo đường kính, **đủ mọi Ø** · lớp bảo vệ · neo, nối, tỷ lệ nối trên một mặt cắt · móc đai · đai gia cường chỗ dầm phụ gác dầm chính · gia cường lỗ sàn · râu thép chờ liên kết tường–cột · trụ, giằng tường dài · độ vồng cốp pha · quan trắc lún · danh mục tiêu chuẩn (**cần kiểm tra hiệu lực từng số hiệu**, không chép từ mẫu).

## 7. Block trong thư viện HP-LIB
`HP-LIB-KC-KetCau.dwg` (18 block, chỉ có trên máy anh Phúc, không kèm repo), gọi bằng `HPTV`. Ngoài block ở mục 4, 5: `KC_KYHIEU_TRUC`, `KC_KYHIEU_CAO_DO_TRAI/PHAI/DON/CAT`, `KC_KYHIEU_SO_HIEU_THEP`, `KC_COT_DAC`, `KC_THEP_CHAM_D20/D25`. Block `KC_BTK_*` và số hiệu thép vẽ theo mm giấy: nhân mẫu số tỷ lệ khi chèn trong Model. Mọi block thư viện đã mang đơn vị mm (22/12/2026), bản vẽ đích đặt `INSUNITS = 4`; quy tắc đầy đủ ở `skill-hp-kien-truc-xd/references/block_thu_vien.md`.

## 8. Lỗi của mẫu, không lặp lại
| Lỗi | Cách tránh |
|---|---|
| GC-01 ghi móng băng, GC-02 ghi móng cọc, đài móng | ghi chú chỉ nói loại móng thật của dự án |
| Ghi chú nói tiết diện tính bằng cm, bản vẽ ghi mm | thống nhất mm |
| Thiếu KC-06, KC-07 | đánh số liên tục |
| Đơn vị gõ sai `kg//m2` | soát đơn vị |
| Lẫn tên nhóm thép cũ AII/AIII với CB | một cách gọi, theo kỹ sư |
| Chiều dày bản thang khác bản kiến trúc | đối chiếu hai bộ môn trước khi vẽ |
| Vẽ phóng rồi chỉnh số dim bằng hệ số | vẽ 1:1, tỷ lệ do viewport |
