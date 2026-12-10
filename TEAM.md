# TEAM · Track 5 · Day 05

- **Tên nhóm** TralaleroTralala
- **Lớp**
- **Nhóm chấm chéo Checkpoint 1 của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 5 và Checkpoint 1 vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | AnK17-UIT | | | TV1: nhận diện PII, chính sách che và xuất chat đã che; Chặng 1–2 lab-5.md; ý 6–7 Phân loại, truy cập và vòng đời trong charter |
| 2 | NguyenQuangDunghe161764 | | | Lab 5: phân loại 20 trường, ma trận RBAC/ABAC và Chặng 3. Checkpoint 1: năm ý đầu về phân loại và truy cập. |
| 3 | Hung-341 | | | TV3: lịch lưu giữ 10 tập dữ liệu, Chặng 4 và Kết luận lab-5.md; chép mục Ngày 2, 3, 4 và viết ý 8–9 trong charter; checkpoint-1.md và soát chéo owner; chạy labkit. |

## Vai trong ba chu trình và Lab 5

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON), **Người đọc** (đọc to yêu cầu, giữ giờ, đối chiếu luật trên slide), **Người chạy** (chạy script, ghi kết quả vào `ngay-05/lab-5.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · phân loại | | | |
| Chu trình 2 · truy cập | | | |
| Chu trình 3 · bảo vệ và vòng đời | | | |
| Lab 5 | | | |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @Hung-341

- **Việc đã làm.**
  - Viết `ngay-05/lich-luu-giu.csv` cho 10 tập dữ liệu. Năm tập có sàn luật giữ đúng sàn: `chuyen_di` 36 tháng (NĐ 158/2024), `du_lieu_gsht` 12 tháng và `hinh_anh_lai_xe` 3 tháng (TT 71/2024), `chung_tu_thanh_toan` 120 tháng (NĐ 174/2016), `log_dang_nhap` 12 tháng (NĐ 53/2022). Lý do: luật chỉ quy định mức tối thiểu, giữ lâu hơn là giữ dữ liệu cá nhân không có mục đích.
  - Năm tập không có sàn luật đặt thời hạn theo mục đích và ghi câu hỏi gửi Pháp chế. Lý do: nhóm không tự tạo căn cứ pháp lý khi không tìm được điều khoản.
  - `chuyen_di` ẩn danh khi hết hạn, các tập còn lại xóa. Lý do: báo cáo doanh thu theo kênh vẫn cần ngày, kênh và giá cước. Chat và ghi âm thì không ẩn danh được tin cậy, vì bộ nhận diện chưa bắt được họ tên trong chữ tự do.
  - Chạy `kiem_luu_giu.py` ở hai mốc 2026-12-03 và 2027-12-31 để kiểm lệnh giữ pháp lý và mốc 10 năm của chứng từ. Viết Chặng 4, Kết luận và ý 8–9 trong charter cho khớp với lịch.
  - Chép mục Ngày 2, 3, 4 vào charter và soát chéo owner của ba CDE qua bốn ngày. Phát hiện `gia_cuoc_vnd` ghi Trưởng khối Tài chính ở Ngày 4, trong khi các ngày khác ghi Trưởng khối Vận hành. Nhóm giữ Trưởng khối Vận hành vì RACI Ngày 2 giao A cho khối này ở quyết định đổi hệ số cước.
- **Điều học được.**
  - Sàn luật và mục đích là hai câu hỏi khác nhau: sàn trả lời "phải giữ ít nhất bao lâu", mục đích trả lời "được giữ tối đa bao lâu".
  - Phải đọc đúng chủ thể của điều khoản. Mốc 3 năm ở Điều 9 Thông tư 71 là nghĩa vụ của Cục Cảnh sát giao thông, không phải của CaseCo.
  - Lệnh giữ pháp lý đứng trên lịch lưu giữ, chỉ người đặt lệnh mới được gỡ. Một owner ghi lệch ở một file là đủ làm người nhận cảnh báo sự cố bị sai.

### @NguyenQuangDunghe161764

- **Việc đã làm.** Kiểm tra ma trận RBAC/ABAC trên 10 yêu cầu truy cập và ghi kết quả vào Chặng 3 của Lab 5.
- **Điều học được.** Tôi học được cách bảo mật dữ liệu bằng phân loại và cấp quyền tối thiểu. Với dữ liệu Hạn chế, CaseCo kiểm tra cả ticket và ca làm trước khi cấp quyền.

### @AnK17-UIT

- Việc đã làm: Sửa SDT, thêm CCCD, BIEN_SO, STK, THE; kiểm tra trên dev đạt 59 TP, 0 FP, 0 FN cho sáu loại bắt buộc; thiết lập chính sách che cho phân tích nội bộ, xuất chat kiểm đã che bằng khóa riêng và loại bỏ file phát hiện thô; ghi Chặng 1–2 và đề xuất bảo vệ dữ liệu, quản lý khóa trong charter.
- Điều học được: Ngữ cảnh chỉ cộng điểm trong cửa sổ phía trước; kiểm tra thất bại trừ điểm chứ không tự loại. F1 theo chồng lấn cần kiểm tra thêm ranh giới; token tất định giúp nối nhưng vẫn là giả danh và không bảo vệ PII bị bỏ sót.
