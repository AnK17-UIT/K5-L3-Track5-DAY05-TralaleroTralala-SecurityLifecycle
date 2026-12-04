# Phân công công việc · Nhóm 3 người · Track 5 · Ngày 5

Tài liệu này chia việc cho **3 thành viên (TV1, TV2, TV3)** trong **Lab 5** và **Checkpoint 1** theo 3 nguyên tắc:
1. **Chạy song song tối đa**, hạn chế chờ đợi giữa các script.
2. **Tách biệt file ở giai đoạn làm chính**, tránh xung đột Git (merge conflict).
3. **Số lượng commit ngang nhau: 5 – 5 – 5 (tổng 15 commits)**, tất cả đều là commit có nội dung thực chất.

---

## 1. Tổng quan phân công

| Thành viên | Luồng phụ trách | File chính sở hữu | Tỷ trọng điểm |
|---|---|---|---|
| **TV1** | **Kỹ thuật PII & Chính sách che** *(Chặng 1 & 2)* | `ngay-05/nhan-dien.json`, `ngay-05/chinh-sach-che.json`, `ket-qua/chat_kiem_da_che.csv`, Chặng 1–2 trong `ngay-05/lab-5.md`, ý 6–7 mục Ngày 5 trong `capstone/van-hanh/charter-v0.md` | **45/100** Lab 5 *(30 nhận diện + 15 che)* + phần Bảo vệ/Khóa của Checkpoint 1 |
| **TV2** | **Phân loại 20 trường & Ma trận truy cập** *(Chặng 3)* | `ngay-05/phan-loai-truong.csv`, `ngay-05/ma-tran-truy-cap.csv`, Chặng 3 trong `ngay-05/lab-5.md`, ý 1–5 mục Ngày 5 trong `capstone/van-hanh/charter-v0.md` | **40/100** Lab 5 *(20 phân loại + 20 ma trận)* + phần Phân loại/Truy cập của Checkpoint 1 |
| **TV3** | **Lịch lưu giữ & Tổng hợp Checkpoint 1** *(Chặng 4 + Charter)* | `ngay-05/lich-luu-giu.csv`, Chặng 4 & Kết luận trong `ngay-05/lab-5.md`, mục Ngày 2–3–4 + ý 8–9 Ngày 5 trong `capstone/van-hanh/charter-v0.md`, `capstone/checkpoint-1.md` | **15/100** Lab 5 *(15 lưu giữ)* + **chủ trì 60%+** khối lượng Checkpoint 1 *(20% điểm khóa học)* |

---

## 2. Quy trình chạy song song (Timeline)

### Phase 0 · Đồng bộ đầu giờ (3–5 phút — làm chung)
- Mở fork Ngày 2 (RACI), Ngày 3 (Catalog), Ngày 4 (`owners.md`) để **chốt 1 danh sách tên chức danh Owner duy nhất** (dùng chung cho `gia_cuoc_vnd`, `trang_thai`, `tai_xe_id / hồ sơ tài xế`...).
- Cả 3 thành viên chạy `python3 check_setup.py` để xác nhận môi trường sẵn sàng.

### Phase 1 · Chạy song song toàn phần (0 file trùng nhau, 0 chờ đợi)
- **TV1**: Xây và chỉnh các bộ nhận diện bắt buộc (`SDT`, `CCCD`, `BIEN_SO`, `STK`, `THE`) trong `ngay-05/nhan-dien.json`, chạy `python3 scripts/quet_pii.py` trên tập dev để giảm báo nhầm/bỏ sót.
- **TV2**: Điền đủ 20 trường trong `ngay-05/phan-loai-truong.csv` → điền luôn 4 vai trò × 4 lớp trong `ngay-05/ma-tran-truy-cap.csv` → chạy `python3 scripts/kiem_truy_cap.py`.
- **TV3**: Chép mục Ngày 2, 3, 4 từ các fork trước vào `capstone/van-hanh/charter-v0.md` → điền đủ 10 tập dữ liệu trong `ngay-05/lich-luu-giu.csv` → chạy `python3 scripts/kiem_luu_giu.py`.

### Phase 2 · Hoàn thiện nhánh riêng & Điền `ngay-05/lab-5.md`
- **TV1**: Hoàn thiện `ngay-05/chinh-sach-che.json`, đặt biến môi trường `CASECO_KHOA_TOKEN`, chạy `python3 scripts/quet_pii.py --tap kiem --che` tạo `ket-qua/chat_kiem_da_che.csv`, rồi điền **Chặng 1 & 2** trong `ngay-05/lab-5.md`.
- **TV2**: Tinh chỉnh `ngay-05/ma-tran-truy-cap.csv` sau khi rà 10 yêu cầu `Y01–Y10`, rồi điền **Chặng 3** trong `ngay-05/lab-5.md`.
- **TV3**: Kiểm tra kịch bản `--ngay 2027-12-31` và giữ pháp lý, điền **Chặng 4 + Kết luận** trong `ngay-05/lab-5.md`.

### Phase 3 · Ghép Checkpoint 1 & Chốt bài (10 phút cuối — push lần lượt để không conflict)
Mỗi người soạn sẵn nháp gạch đầu dòng cho `capstone/van-hanh/charter-v0.md` và `TEAM.md` ở máy, sau đó push nối tiếp theo thứ tự:
1. **TV2** pull → dán ý 1–5 mục Ngày 5 vào `charter-v0.md` + cập nhật phần của TV2 trong `TEAM.md` → push.
2. **TV1** pull → dán ý 6–7 mục Ngày 5 vào `charter-v0.md` + cập nhật phần của TV1 trong `TEAM.md` → push.
3. **TV3** pull → dán ý 8–9 mục Ngày 5 vào `charter-v0.md` + hoàn thiện `capstone/checkpoint-1.md` (soát chéo Owner) → push → chạy `python3 -m labkit` và `python3 -m labkit --checkpoint-1`, hoàn thiện `TEAM.md` → push.

---

## 3. Kế hoạch Commit ngang nhau: 5 – 5 – 5 (Tổng 15 commits)

### Thành viên 1 (5 commits)
| # | Nội dung commit | File thay đổi | Gợi ý commit message |
|---:|---|---|---|
| 1 | Thêm đủ 5 bộ nhận diện bắt buộc (`SDT`, `CCCD`, `BIEN_SO`, `STK`, `THE`) | `ngay-05/nhan-dien.json` | `feat(pii): bo sung bo nhan dien SDT, CCCD, BIEN_SO, STK, THE` |
| 2 | Tinh chỉnh regex, ngữ cảnh, loại trừ, kiểm tra Luhn/mã tỉnh trên tập dev | `ngay-05/nhan-dien.json` | `fix(pii): tinh chinh regex va ngu canh giam bao nham tren tap dev` |
| 3 | Viết chính sách che & xuất bản đã che của tập kiểm | `ngay-05/chinh-sach-che.json`, `ket-qua/chat_kiem_da_che.csv` | `feat(masking): thiet lap chinh sach che va xuat chat_kiem_da_che` |
| 4 | Điền kết quả & giải thích Chặng 1, Chặng 2 | `ngay-05/lab-5.md` | `docs(lab5): hoan thanh Chang 1 va Chang 2 trong lab-5.md` |
| 5 | Điền ý 6–7 mục Ngày 5 của Charter + phần cá nhân `TEAM.md` | `capstone/van-hanh/charter-v0.md`, `TEAM.md` | `docs(charter): bo sung ky thuat bao ve, quan ly khoa va TEAM.md` |

### Thành viên 2 (5 commits)
| # | Nội dung commit | File thay đổi | Gợi ý commit message |
|---:|---|---|---|
| 1 | Phân loại đủ 20 trường theo 4 lớp & NĐ 356/2025/NĐ-CP | `ngay-05/phan-loai-truong.csv` | `feat(classification): phan loai 20 truong du lieu theo ND 356/2025` |
| 2 | Xây dựng ma trận truy cập 4 vai trò × 4 lớp (RBAC + ABAC) | `ngay-05/ma-tran-truy-cap.csv` | `feat(access): xay dung ma tran truy cap RBAC/ABAC cho 4 vai tro` |
| 3 | Tinh chỉnh ma trận sau khi chạy `kiem_truy_cap.py` trên 10 yêu cầu | `ngay-05/ma-tran-truy-cap.csv` | `fix(access): tinh chinh ma tran truy cap theo 10 yeu cau thuc te` |
| 4 | Điền bảng 10 yêu cầu & tách nhiệm vụ ở Chặng 3 | `ngay-05/lab-5.md` | `docs(lab5): hoan thanh Chang 3 va tach nhiem vu trong lab-5.md` |
| 5 | Điền ý 1–5 mục Ngày 5 của Charter + phần cá nhân `TEAM.md` | `capstone/van-hanh/charter-v0.md`, `TEAM.md` | `docs(charter): bo sung phan loai, truy cap vao charter va TEAM.md` |

### Thành viên 3 (5 commits)
| # | Nội dung commit | File thay đổi | Gợi ý commit message |
|---:|---|---|---|
| 1 | Chép mục Ngày 2 (RACI), Ngày 3 (Glossary/Catalog), Ngày 4 (Lineage/DQ) | `capstone/van-hanh/charter-v0.md` | `docs(charter): tong hop noi dung Ngay 2, 3, 4 vao charter-v0.md` |
| 2 | Viết lịch lưu giữ cho 10 tập dữ liệu kèm căn cứ pháp lý & owner | `ngay-05/lich-luu-giu.csv` | `feat(retention): xay dung lich luu giu 10 tap du lieu kem can cu` |
| 3 | Điền bảng tổng dòng, 4 câu hỏi Chặng 4 & Kết luận | `ngay-05/lab-5.md` | `docs(lab5): hoan thanh Chang 4 va Ket luan trong lab-5.md` |
| 4 | Điền ý 8–9 mục Ngày 5 của Charter + phiếu tự kiểm Checkpoint 1 | `capstone/van-hanh/charter-v0.md`, `capstone/checkpoint-1.md` | `docs(checkpoint1): bo sung vong doi charter va phieu tu kiem` |
| 5 | Hoàn thiện bảng vai `TEAM.md` + chạy `labkit --checkpoint-1` và chốt lỗi hình thức cuối | `TEAM.md` | `chore(verify): cap nhat TEAM.md va hoan thien kiem tra labkit` |

---

## 4. Quy tắc Git & Lưu ý tránh mất điểm

- **Luôn pull với `--rebase` trước khi push** để không sinh merge commit làm lệch số commit giữa các thành viên:
  ```bash
  git pull --rebase origin main
  git push origin main
  ```
- **Kiểm tra cân bằng commit** trước khi nộp:
  ```bash
  git shortlog -sn --no-merges
  ```
- **3 lỗi bị trừ điểm toàn bài (`RUBRIC.md`)**:
  1. Owner là `Data Engineering`, `IT` hoặc phòng ban (bắt buộc là **chức danh nghiệp vụ**).
  2. Chỉnh sửa file trong `du-lieu/`.
  3. Để toán tử `giu` trong `chinh-sach-che.json` mà không ghi lý do trong `lab-5.md`.
- **Không commit khóa `CASECO_KHOA_TOKEN`** và không push `ket-qua/phat_hien_kiem.csv`.
- **Kiểm tra trước khi nộp**:
  ```bash
  python3 -m labkit
  python3 -m labkit --checkpoint-1
  ```
