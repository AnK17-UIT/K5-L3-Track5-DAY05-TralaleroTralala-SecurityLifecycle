# Handout 14 · Checkpoint 1: Data Governance Charter

**Trọng số:** 20% điểm khóa học. **Hạn:** 23:59 cùng ngày (giờ Việt Nam), trên fork Ngày 5.

Charter là một văn bản trả lời: dữ liệu của CaseCo do ai quyết, nghĩa là gì, đủ tốt chưa, ai được xem và giữ bao lâu. Checkpoint 1 chấm bốn mục, mỗi mục gom kết quả của một ngày:

| Mục trong `capstone/van-hanh/charter-v0.md` | Lấy từ | Phải có |
|---|---|---|
| Vai trò | Ngày 2 | Bảng RACI: mỗi quyết định đúng một A, là chức danh |
| Glossary & catalog | Ngày 3 | Thuật ngữ có sự kiện, khoảng thời gian, nguồn; catalog có owner, mô tả đã duyệt |
| Lineage và chất lượng dữ liệu | Ngày 4 | Quy tắc, SLA, lineage cột, hợp đồng; số liệu thật |
| Phân loại, truy cập và vòng đời | Ngày 5 | Chín ý trong mẫu, liên kết tới ba file của Lab 5 |

## 35 phút trong lớp

| Phút | Việc |
|---|---|
| 0–15 | Chép ba mục cũ từ fork Ngày 2–4; viết mục Ngày 5; điền `capstone/checkpoint-1.md` |
| 15–17 | Bốc thăm một nhóm trình bày |
| 17–27 | Nhóm được bốc trình bày 5 phút, lớp hỏi 5 phút. Ba câu hỏi gợi ý: owner của dữ liệu tài xế là ai ở cả năm file? Dữ liệu nào nhóm chưa chắc căn cứ? Điểm yếu nhất của Charter là gì? |
| 27–35 | Chấm chéo: đổi link fork với nhóm được ghi trong `TEAM.md`, chấm theo bảng dưới, để lại ba nhận xét trong issue của fork bạn |

## Phiếu chấm chéo

| Câu hỏi | Có / Chưa | Bằng chứng |
|---|---|---|
| Mỗi quyết định trong RACI có đúng một A, và A là chức danh nghiệp vụ? | | |
| Owner của cùng một CDE trùng nhau ở RACI, catalog, owners.md, phân loại? | | |
| Có ít nhất một trường nhạy cảm, có ghi điều khoản? | | |
| Ma trận có mặc định từ chối, có ít nhất một điều kiện ABAC? | | |
| Lịch lưu giữ có việc khi hết hạn và nhắc giữ pháp lý? | | |
| Nhóm gọi tên được điểm yếu nhất của Charter? | | |

## Tự kiểm

```bash
python3 -m labkit --checkpoint-1
```

`labkit` chỉ soát hình thức (đủ mục, không còn "…", `<...>` hay "Điền ở Ngày"). Nội dung do giảng viên chấm theo [RUBRIC](../../RUBRIC.md).
