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

- **Việc đã làm.** Viết lịch lưu giữ cho 10 tập dữ liệu, mỗi tập có điều khoản cụ thể hoặc câu hỏi gửi Pháp chế, rồi chạy `kiem_luu_giu.py` ở hai mốc ngày. Soát chéo owner của ba CDE qua fork Ngày 2–5 và phát hiện `gia_cuoc_vnd` lệch owner ở Ngày 4.
- **Điều học được.** Thời hạn lưu giữ có hai loại. Sàn luật là mức tối thiểu phải giữ, còn với dữ liệu không có sàn thì công ty tự đặt theo mục đích và phải xóa khi hết hạn. Lệnh giữ pháp lý đứng trên lịch, và chỉ người đặt lệnh mới được gỡ.

### @NguyenQuangDunghe161764

- **Việc đã làm.** Kiểm tra ma trận RBAC/ABAC trên 10 yêu cầu truy cập và ghi kết quả vào Chặng 3 của Lab 5.
- **Điều học được.** Tôi học được cách bảo mật dữ liệu bằng phân loại và cấp quyền tối thiểu. Với dữ liệu Hạn chế, CaseCo kiểm tra cả ticket và ca làm trước khi cấp quyền.

### @AnK17-UIT

- Việc đã làm: Sửa SDT, thêm CCCD, BIEN_SO, STK, THE; kiểm tra trên dev đạt 59 TP, 0 FP, 0 FN cho sáu loại bắt buộc; thiết lập chính sách che cho phân tích nội bộ, xuất chat kiểm đã che bằng khóa riêng và loại bỏ file phát hiện thô; ghi Chặng 1–2 và đề xuất bảo vệ dữ liệu, quản lý khóa trong charter.
- Điều học được: Ngữ cảnh chỉ cộng điểm trong cửa sổ phía trước; kiểm tra thất bại trừ điểm chứ không tự loại. F1 theo chồng lấn cần kiểm tra thêm ranh giới; token tất định giúp nối nhưng vẫn là giả danh và không bảo vệ PII bị bỏ sót.
