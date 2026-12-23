# Kết cấu khung BTCT nhiều tầng, móng cọc ép

Rút ngày 23/12/2026 từ một bộ hồ sơ thiết kế thi công công trình công cộng nhiều khối (trường học 4 tầng, đã thẩm tra).
**Mọi con số dưới đây là số liệu của hồ sơ mẫu, để hiểu cách thể hiện, không chép sang dự án khác.** Số hiệu tiêu chuẩn ghi theo hồ sơ mẫu: **cần kiểm tra hiệu lực**. Dòng **[ĐỀ XUẤT]** là ý kiến của skill.

Mẫu 3, dùng cho nhà nhiều nhịp, nhiều tầng có **cọc ép vuông**. Mẫu 1, 2 ở `quy_cach_mau.md`, `quy_cach_mau_2.md`.

## 1. Thứ tự tờ
1. Ghi chú tổng quát kết cấu (1–2 tờ).
2. Định vị tim cọc; chi tiết cọc 250x250; yêu cầu kỹ thuật cọc.
3. Mặt bằng móng; chi tiết `M-1..M-n`.
4. Định vị tim cột từng tầng; chi tiết cột.
5. Mặt bằng đà kiềng; chi tiết đà kiềng, bó nền đá chẻ.
6. Từng tầng: mặt bằng dầm sàn → thép sàn → chi tiết dầm. Dầm mái, sê nô.
7. Thang: bản vẽ + thống kê.
8. Lam, lanh tô, giằng tường, bổ trụ từng tầng.
9. Xà gồ, cầu phong, li tô mái.
10. Thống kê thép **theo nhóm** (cọc, móng, cột, đà kiềng, sàn, dầm, lanh tô), cuối là bảng tổng hợp.

## 2. Cách thể hiện
- **Móng:** mỗi loại một cột dọc trên tờ: trên cùng mặt cắt cổ cột 1-1, giữa là mặt cắt móng có cọc, dưới là mặt bằng móng. Bốn loại một tờ để so được ngay. Dưới tên ghi `SL = .. CK _ TL: 1/20`. Loại chỉ khác vị trí cột đặt tên `M-1`, `M-1a`.
- Mặt cắt móng ghi đủ: cốt hoàn thiện, mặt san hiện trạng, chiều dày đất đắp, đáy đài, lót, đoạn cọc ngàm, thép râu đầu cọc.
- **Thép sàn:** một mặt bằng dùng chung thép dưới và mũ, kèm **mặt cắt dọc theo cả hai phương** 1/40 đủ nhịp, chiều dày, đoạn vươn thép mũ. Bảng chú thích: ô ghi chiều dày sàn, sàn âm, sàn hạ −50, sàn dày khác.
- **Tường:** mặt bằng bổ trụ, giằng tường, lanh tô vẽ riêng từng tầng, không chỉ ghi chú.

## 3. Nội dung ghi chú trong mẫu (kỹ sư xác nhận lại từng số)
| Mục | Mẫu |
|---|---|
| Tiêu chuẩn trích | TCVN 5574:2018, TCVN 10304:2025 |
| Bê tông | B20 cấu kiện chính, B15 cấu kiện phụ, lót B12,5 dày 80 |
| Lớp bảo vệ | móng 50; tiếp đất 40; dầm, cột 35; sàn 15 |
| Thép | CB240T dưới Ø10; CB400V từ Ø10 |
| Nối trên một mặt cắt | ≤25% vùng kéo, ≤50% vùng nén; từ Ø25 không nối buộc |
| Neo | trơn 50Ø; gai 40Ø kéo, 25Ø nén |
| Thép treo dầm phụ | H<800: 2Ø16 góc 45°; H≥800: 2Ø20 góc 60° |
| Tường dài trên 4 m | bổ trụ 4Ø12, đai Ø6a200; râu Ø6a500 |
| Tường xây trên sàn không có dầm | thêm 2Ø16 dưới tường |
| Nhịp trên 4 m | vồng cốp pha 0,2% |
| Sàn mái, sê nô, WC | ngâm nước xi măng từ 48 giờ |

Cọc ép: xem `skill_mong_coc/references/ho_so_mau_cong_cong.md`. Vì kèo thép: `skill_ket_cau_thep/references/ho_so_mau_cong_cong.md`.

## 4. Lỗi của mẫu
- Chữ ghi chú chồng nhau, ký hiệu thép trên mặt bằng sàn dày đặc khó đọc: tách lớp trên, lớp dưới theo mẫu 2 khi in A3.
- Vẽ phóng chi tiết rồi chỉnh số bằng hệ số: skill giữ 1:1 + viewport.
