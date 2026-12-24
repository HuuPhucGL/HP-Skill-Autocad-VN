# Nhật ký thay đổi

## 1.0.0-hp.11 (24/12/2026)

- **`hp-kct-nha-xuong` thêm lệnh `KCTCHEN.lsp`** (chỉ nạp đúng chi tiết cần chèn, luôn tỷ lệ 1:1) và bộ cài `cai_dat.ps1`.
  Gói thư viện chi tiết nhận riêng, không kèm.
- Thêm kinh nghiệm từ bộ vẽ thử 6 tờ A2 và cách kiểm thư viện block.

## 1.0.0-hp.10 (23/12/2026)

- **Trình bày cả Model và Layout từ một hình gốc:** mỗi tờ có vùng in A3 trong Model, Layout nhìn vào chính vùng đó.
  `skill-hp-ket-cau-xd/scripts/khung_ve.py` in PDF bằng cả hai cách, tờ nhiều tỷ lệ tự chồng thành một trang.
- **LISP mới `skill_shop_drawing_chung/scripts/hp_model_layout.lsp`:** `HPVUNG`, `HPVUNGLAY`, `HPVUNGIN`.
- Quy trình của `skill-hp-kien-truc-xd`, `skill-hp-ket-cau-xd` mặc định làm cả hai, không hỏi lại.
- **Sửa lỗi:** `hinh_ket_cau.py` ghi cứng đường dẫn máy tác giả nên máy khác không chạy được; thêm biến môi trường `HP_DWT`.
- Thử ngầm trên AutoCAD 2023 với 11 tờ số liệu giả định; chưa thử trên AutoCAD có giao diện.

## 1.0.0-hp.9 (23/12/2026)

- **26 skill thêm `references/ho_so_mau_cong_cong.md`**, rút từ một bộ hồ sơ thiết kế thi công công trình công cộng nhiều khối:
  thứ tự tờ, chi tiết phải có, cách ghi chú, lỗi cần tránh, danh sách tự kiểm cho kiến trúc, kết cấu, PCCC, chống sét,
  điện, điện nhẹ, trạm biến áp, cấp thoát nước, hạ tầng, san nền, sân vườn. Số liệu trong đó chỉ để tham khảo cách thể hiện.
- `skill_shop_drawing_chung`: cách chia file công trình nhiều khối và bảng soát chéo toàn hồ sơ.
- `skill-hp-kien-truc-xd`: bộ block TONKIN đã về mm, chèn tỷ lệ 1.
- Không kèm bản vẽ, tên dự án hay thông tin đơn vị của hồ sơ mẫu.

## 1.0.0-hp.8 (22/12/2026)

- `skill-hp-kien-truc-xd`, `skill-hp-ket-cau-xd`: thêm quy tắc đơn vị block (mã 70 của BLOCK_RECORD phải là mm, nếu không
  AutoCAD nhân 25,4 khi chèn), cách nhận ra block vẽ bằng cm, bước kiểm khi thêm block mới vào thư viện.

## 1.0.0-hp.7 (22/12/2026)

- **Skill mới `skill-hp-kien-truc-xd`:** quy cách triển khai trọn bộ kiến trúc nhà phố, đo từ bộ mẫu 79 tờ: danh mục tờ,
  tỷ lệ, cỡ chữ, dim, cách vẽ từng loại tờ, danh mục 271 block, lỗi cần tránh, danh sách tự kiểm. Chưa vẽ thử trọn bộ.
- **`skill-hp-ket-cau-xd` thêm mẫu 2** (`references/quy_cach_mau_2.md`), đo từ bộ mẫu 36 tờ: móng băng, thép sàn 2 lớp,
  dầm dài cắt đoạn, lanh tô, thang, bảng thống kê thép, khung ghi chú chung.
- Không kèm bản vẽ mẫu và file thư viện block.

## 1.0.0-hp.6 (10/12/2026)

- **Kiểm thử thật các tính năng ngoài bản vẽ:** Excel có công thức cho 9 skill (kiểm bằng Excel thật: 18/18 ô đúng);
  đo/đếm trên file .dwg (8/8 khớp bảng); xuất DXF đường cắt khai triển (chu vi cung đúng πD); tạo bản hoàn công
  không đụng file gốc (SHA-256 không đổi, chống ghi đè); thử lệnh P&ID của MCP (backend ezdxf chưa có thư viện ký hiệu → ghi chú trong skill).
- **Sửa lỗi số liệu bản vẽ mẫu do phép kiểm phát hiện:** diện tích địa chính, trích đo, độ sâu lô phân lô, bảng cắt ván.
- Mỗi skill liên quan có mục **7b. Tính năng đã kiểm thử thật**; công cụ kiểm ở `skill_shop_drawing_chung/scripts/thu_vien/`.

## 1.0.0-hp.5 (10/12/2026)

- **Vẽ thử và in kiểm chứng toàn bộ 64 skill ngành** bằng AutoCAD chạy ngầm (79 tờ A3, số liệu GIẢ ĐỊNH):
  mỗi skill có `vi_du/*_ban_ve_mau.pdf` và `scripts/ban_ve_mau.py` để chạy lại.
- **Thư viện vẽ chung** `skill_shop_drawing_chung/scripts/thu_vien/`: hatch vật liệu, nét, cao độ, trục, ký hiệu mặt cắt,
  ký hiệu thiết bị + bảng ký hiệu, ghi chú tự xếp, bảng tự giãn cột, tự xếp hình lên A3, in PDF; tự soát hình vượt khổ,
  thiếu kích thước/hatch/ghi chú, chữ chồng chữ, chữ/ký hiệu đè ký hiệu hoặc đường kích thước.

## 1.0.0-hp.4 (10/12/2026)

- **Rà chuẩn xuất bản vẽ kỹ thuật cho 65 skill** (`tools/do_chuan_skill.py`, 12 tiêu chí): thêm mục 3b
  "Yêu cầu thể hiện bản vẽ kỹ thuật" theo 10 nhóm ngành (nét, hatch vật liệu, ký hiệu bắt buộc, chú thích/bảng,
  kích thước); checklist mỗi skill ≥ 12 mục; khung tên để người dùng tự chèn; `skill_shop_nhom_kinh` có checklist.

## 1.0.0-hp.3 (10/12/2026)

- **Thêm 64 skill ngành** (nội thất, cảnh quan, hạ tầng, thủy lợi, quy hoạch, địa chính, cơ khí, công nghiệp,
  điện năng lượng, thi công, chuyên ngành nhỏ, kiến trúc chi tiết, kết cấu, MEP, PCCC, dạy học). Mỗi skill có
  `SKILL.md` + `references/checklist.md`. Là khung quy trình, chưa vẽ thử trên bộ mẫu duyệt.

## 1.0.0-hp.2 (10/12/2026)

- **Skill mới `skill_shop_nhom_kinh`:** vẽ shop cửa nhôm kính trong AutoCAD đang mở qua MCP: lấy profile
  thật từ bản shop đã duyệt (accoreconsole trên bản sao), ghép vào mặt cắt đứng/ngang 1/5, mặt đứng 1/25
  theo kích thước profile, dàn 1 trang Layout A3, in thử PDF để kiểm chứng. Kèm 5 script trong `scripts/`.

## 1.0.0-hp.1 (05/11/2026): bản sửa đổi của Nguyễn Hữu Phúc

Sửa đổi từ bản gốc 1.0.0 (xem NOTICE). Mọi file `.py` và `.md` của bộ skill đều đã bị đổi
tên hoặc đổi nội dung, nên đều mang dòng thông báo sửa đổi.

- **Đổi tên:** thư viện `vncad` thành `hpcad`; các skill `vn-*` thành `hp-*`; plugin thành
  `hp-skill-autocad-vn`.
- **Quy định riêng:** thêm `skills/hp-quy-trinh-ho-so/references/quy-dinh-rieng.md`, ưu tiên hơn mọi
  số mặc định.
- **Dự toán:** thêm cột diễn giải và phần trừ; khối lượng 2 số lẻ; tỷ lệ chi phí nằm ô riêng và bắt
  buộc truyền vào; đổi vị trí các cột.
- **Khung tên:** gắn nhãn `KHUNG TEN TAM - CHUA DUYET` cho đến khi có khung tên được duyệt.
- **Tài liệu:** sửa đường dẫn hỏng; sửa nhãn nhóm đường kính thép; đánh dấu "cần kiểm tra" cho mã
  hiệu, đơn giá, tên layer và văn bản pháp lý.

## 1.0.0 (11/09/2026): bản gốc (xem NOTICE)

Bản đầu tiên: 8 skill, 5 agent, 3 lệnh, thư viện, hồ sơ mẫu 26 tờ, bộ soát bốn phép, 22 bài kiểm thử.
