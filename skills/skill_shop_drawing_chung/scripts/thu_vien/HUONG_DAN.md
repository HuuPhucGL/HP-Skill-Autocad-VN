# Thư viện vẽ bản vẽ kỹ thuật chạy ngầm (accoreconsole)

- `thuvien_ban_ve.py`: lớp `Doc` — vẽ từng hình có tỷ lệ riêng, hatch vật liệu, kích thước, cao độ, trục, ký hiệu mặt cắt,
  ký hiệu thiết bị + bảng ký hiệu, ghi chú tự xếp 2 bên, bảng tự giãn cột, tự xếp hình lên tờ A3 và in PDF.
- Tự soát trước khi in: hình vượt khổ, thiếu kích thước/hatch/ghi chú, chữ chồng chữ, chữ/ký hiệu đè ký hiệu hoặc đường kích thước.
- `dung_chung.py`: mặt bằng nhà mẫu, mặt cắt nhiều lớp, sơ đồ khối, trắc dọc, cửa, tường.
- `mau_*.py`: bản vẽ mẫu của 63 skill ngành (SỐ LIỆU GIẢ ĐỊNH).
- Chạy: `python chay_thu.py <ten_skill>` (gọi từ PowerShell; cần AutoCAD 2023 accoreconsole, pymupdf). Kết quả ở `ban_ve_thu/<ten_skill>/`.
