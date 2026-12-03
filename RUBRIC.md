# Cách chấm · Ngày 5

## Ba lỗi bị trừ ở mọi bài

1. **Owner là Data Engineering, IT hay một phòng ban.** Owner trong `phan-loai-truong.csv`, `lich-luu-giu.csv` và chữ A trong bảng RACI là chức danh nghiệp vụ; Data Engineering và IT là custodian.
2. **Sửa dữ liệu trong `du-lieu/`.** Sửa tập chat, nhãn hay kho lưu trữ để số đẹp là che lỗi. Sửa bộ nhận diện, chính sách che, ma trận và lịch lưu giữ trong `ngay-05/`.
3. **Để nguyên (`giu`) dữ liệu cá nhân mà không ghi lý do.** Loại nào trong `chinh-sach-che.json` để `giu` phải có lý do trong `ngay-05/lab-5.md`.

## Lab 5 (nhóm, 100 điểm)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Phân loại | 20 | 20 trường có lớp và loại dữ liệu cá nhân hợp lý; mọi trường nhạy cảm có căn cứ điều khoản; owner là chức danh nghiệp vụ |
| Nhận diện trên tập kiểm | 30 | Giảng viên chạy `nhan-dien.json` của nhóm trên tập kiểm có nhãn riêng, tính F1 trên sáu loại bắt buộc (EMAIL, SDT, CCCD, BIEN_SO, STK, THE). F1 ≥ 0,95: 30 · ≥ 0,85: 20 · ≥ 0,70: 10. HO_TEN, DIA_CHI không tính điểm |
| Che theo người nhận | 15 | Toán tử hợp với người nhận; token dùng cho trường cần nối bảng; lý do nêu ít nhất hai trong ba ý: token tất định cho phép nối các tập nên chỉ dùng khi cần nối, người giữ khóa tách khỏi người nhận, tổng đài chỉ thấy số thật khi khách mở yêu cầu hỗ trợ |
| Ma trận truy cập | 20 | Mặc định từ chối; có điều kiện cho dữ liệu Hạn chế; quyết định cho 10 yêu cầu bảo vệ được; một chỗ tách nhiệm vụ |
| Lịch lưu giữ | 15 | Mỗi tập có thời hạn, căn cứ, việc khi hết hạn; tập có sàn luật (kế toán, nhật ký hệ thống, hợp đồng vận tải, GSHT, camera lái xe) ghi văn bản và điều, thời hạn không ngắn hơn sàn; tập không có sàn ghi mục đích và câu hỏi cho Pháp chế; giữ pháp lý được tôn trọng |

Mỗi tiêu chí chấm đủ, nửa hoặc 0 (trừ tiêu chí nhận diện chấm theo bậc F1). `python3 -m labkit` chỉ soát hình thức.

## Checkpoint 1 · Data Governance Charter (nhóm, 20% điểm khóa học)

| Tiêu chí | Trọng số | Đủ điểm khi |
|---|---:|---|
| Vai trò và RACI | 20% | Mỗi quyết định đúng một A là chức danh; khớp với owner ở các phần sau |
| Glossary và catalog | 20% | Thuật ngữ có sự kiện, khoảng thời gian, nguồn; catalog đủ owner, mô tả đã duyệt, đánh dấu dữ liệu cá nhân |
| Chất lượng dữ liệu | 20% | Quy tắc chạy được, SLA, lineage cột, hợp đồng; số liệu thật từ fork Ngày 4 |
| Phân loại, truy cập, vòng đời | 25% | Đủ chín ý của mục Ngày 5, liên kết tới file lab; căn cứ pháp lý đúng văn bản |
| Nhất quán | 15% | Soát chéo owner khớp ở mọi file; điểm yếu nhất được gọi tên kèm cách sửa |

Một nhóm được bốc thăm trình bày 5 phút trong giờ làm ví dụ. Phản hồi bằng văn bản trong 48 giờ.

## Phiếu ra lớp (cá nhân, trên giấy)

Hai câu, mỗi câu 0, 1 hoặc 2 điểm.
