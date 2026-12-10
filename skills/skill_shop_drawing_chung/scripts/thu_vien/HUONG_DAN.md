# Thư viện vẽ bản vẽ kỹ thuật chạy ngầm (accoreconsole)

- `thuvien_ban_ve.py`: lớp `Doc` — vẽ từng hình có tỷ lệ riêng, hatch vật liệu, kích thước, cao độ, trục, ký hiệu mặt cắt,
  ký hiệu thiết bị + bảng ký hiệu, ghi chú tự xếp 2 bên, bảng tự giãn cột, tự xếp hình lên tờ A3 và in PDF.
- Tự soát trước khi in: hình vượt khổ, thiếu kích thước/hatch/ghi chú, chữ chồng chữ, chữ/ký hiệu đè ký hiệu hoặc đường kích thước.
- `dung_chung.py`: mặt bằng nhà mẫu, mặt cắt nhiều lớp, sơ đồ khối, trắc dọc, cửa, tường.
- `mau_*.py`: bản vẽ mẫu của 63 skill ngành (SỐ LIỆU GIẢ ĐỊNH).
- Chạy: `python chay_thu.py <ten_skill>` (gọi từ PowerShell; cần AutoCAD 2023 accoreconsole, pymupdf). Kết quả ở `ban_ve_thu/<ten_skill>/`.

## Công cụ kiểm thử tính năng (đã chạy thật 10/12/2026)
- `xuat_excel.py` + `kiem_excel.ps1`: tạo Excel có công thức cho 9 skill, mở Excel ẩn tính lại và so giá trị mong đợi (18/18 ô đạt).
- `do_dem.lsp` + `chay_do_dem.py`: đo diện tích polyline/hatch, đếm circle trên bản sao .dwg, đối chiếu bảng (8/8 đạt).
- `xuat_dxf.lsp` + `chay_dxf.py`: xuất DXF đường cắt 1:1 và kiểm bằng ezdxf.
- `sao_hoan_cong.py`: tạo bản hoàn công từ bản sao, kiểm SHA-256 file gốc không đổi, chống ghi đè.
- Gọi accoreconsole từ PowerShell; không ghép chú thích `;` vào dòng script .scr (sẽ vô hiệu hóa cả hàm).
