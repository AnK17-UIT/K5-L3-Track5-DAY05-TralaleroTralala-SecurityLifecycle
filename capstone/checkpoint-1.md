# Checkpoint 1 · Data Governance Charter · Nhóm TralaleroTralala

> Phiếu tự kiểm trước khi nộp Checkpoint 1 (20% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng trong fork của nhóm
> (fork Ngày 2, 3, 4 hoặc 5) và một câu nhóm tự đánh giá. Không còn ô "…" trước khi chạy `python3 -m labkit --checkpoint-1`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Vai trò và RACI (Ngày 2) | [capstone/van-hanh/raci.md](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/main/capstone/van-hanh/raci.md), [ngay-02/lab-hoi-dong.md](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/main/ngay-02/lab-hoi-dong.md) | Mỗi quyết định có đúng một A và Data Engineering không bao giờ là A, nhưng bảng chưa có dòng cho dữ liệu tài xế. |
| Glossary và catalog (Ngày 3) | [capstone/thuat-ngu.md](https://github.com/double-n-021/K5-L3-Track5-DAY03-NhungAnhChang3ChanPlus-MetadataCatalog/blob/main/capstone/thuat-ngu.md), [capstone/catalog/README.md](https://github.com/double-n-021/K5-L3-Track5-DAY03-NhungAnhChang3ChanPlus-MetadataCatalog/blob/main/capstone/catalog/README.md) | Catalog ghi owner bằng chức danh cho từng bộ dữ liệu và tách owner khỏi custodian, nhưng owner chương trình vẫn ghi hai chức danh trong một ô. |
| Quy tắc chất lượng, SLA, lineage cột (Ngày 4) | [capstone/chat-luong/quy-tac-cde.md](https://github.com/double-n-021/K5-L3-Track5-DAY04-NhungAnhChang3Chan-DataQuality/blob/main/capstone/chat-luong/quy-tac-cde.md), [capstone/chat-luong/sla.csv](https://github.com/double-n-021/K5-L3-Track5-DAY04-NhungAnhChang3Chan-DataQuality/blob/main/capstone/chat-luong/sla.csv), [capstone/chat-luong/lineage-cot.md](https://github.com/double-n-021/K5-L3-Track5-DAY04-NhungAnhChang3Chan-DataQuality/blob/main/capstone/chat-luong/lineage-cot.md) | Có 12 quy tắc phủ các CDE và phân rõ quy tắc chặn với quy tắc cảnh báo, nhưng owner của `gia_cuoc_vnd` lệch với Ngày 2 và Ngày 3. |
| Phân loại trường (Ngày 5) | ngay-05/phan-loai-truong.csv | Đủ 20 trường, mỗi trường cá nhân có căn cứ theo Nghị định 356/2025, các chỗ chưa chắc ghi thành câu hỏi gửi Pháp chế. |
| Ma trận truy cập (Ngày 5) | ngay-05/ma-tran-truy-cap.csv | Mặc định từ chối và lớp Hạn chế bắt buộc ticket và ca, nhưng ma trận cấp theo lớp nên ứng dụng phải giới hạn thêm theo cột. |
| Lịch lưu giữ (Ngày 5) | ngay-05/lich-luu-giu.csv | Năm tập có sàn luật đều có điều khoản cụ thể và lệnh giữ pháp lý được tôn trọng, còn năm tập theo mục đích đang chờ Pháp chế xác nhận thời hạn. |

## Soát chéo owner

Cùng một CDE phải có cùng owner ở mọi nơi. Ghi owner nhóm dùng cho ba CDE ở từng file.

| CDE | RACI (Ngày 2) | Catalog (Ngày 3) | owners.md (Ngày 4) | phan-loai-truong.csv (Ngày 5) | Khớp? |
|---|---|---|---|---|---|
| gia_cuoc_vnd | Trưởng khối Vận hành (A của "Đổi hệ số cước theo tuyến") | Trưởng khối Vận hành (bộ `chuyen_di`) | Trưởng khối Tài chính | Trưởng khối Vận hành | Không. Ngày 4 lệch. Nhóm giữ Trưởng khối Vận hành vì nhóm Định giá soạn bảng cước và khối Vận hành phê duyệt; Trưởng khối Tài chính là owner của `thanh_toan.so_tien`, không phải của giá cước. |
| trang_thai | Trưởng khối Vận hành (owner dữ liệu chuyến đi trong dòng "Quy tắc chăm sóc khách hàng xem chuyến đi") | Trưởng khối Vận hành (bộ `chuyen_di`) | Trưởng khối Vận hành | Không có trong 20 trường; các trường khác của bảng `chuyen_di` dùng Trưởng khối Vận hành | Có |
| tai_xe_id / hồ sơ tài xế | Chưa có dòng nào | Trưởng nhóm Quản lý tài xế (`tai_xe_ung_dung`, `tai_xe_ho_so`) | Trưởng nhóm Quản lý tài xế | Trưởng nhóm Quản lý tài xế (bảng `tai_xe`) | Có ở Ngày 3, 4, 5; Ngày 2 thiếu dòng |

## Điểm yếu nhất nhóm tự thấy

Owner của `gia_cuoc_vnd` chưa thống nhất. Ngày 2, 3 và 5 ghi Trưởng khối Vận hành, nhưng `owners.md` và `sla.csv` của Ngày 4 ghi Trưởng khối Tài chính. Đây là CDE vào báo cáo doanh thu, nên khi có sự cố sai đơn vị tiền, skill sự cố Ngày 4 sẽ báo nhầm người và việc khoanh vùng bị chậm. Nhóm đề xuất Hội đồng dữ liệu chốt Trưởng khối Vận hành, sửa `owners.md` và `sla.csv` ở fork Ngày 4 khi rà charter vào Ngày 12, và thêm dòng RACI cho dữ liệu tài xế.
