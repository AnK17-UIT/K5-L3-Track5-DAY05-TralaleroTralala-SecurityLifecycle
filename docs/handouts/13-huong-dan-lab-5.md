# Handout 13 · Lab 5 từng bước

Lab 5 có bốn chặng, 50 phút. Mỗi chặng sửa một file trong `ngay-05/`, chạy một script, ghi kết quả vào `ngay-05/lab-5.md`.

## Chặng 1 · Nhận diện dữ liệu cá nhân trong chat (12 phút)

`scripts/quet_pii.py` đọc từng tin nhắn trong `du-lieu/chat_dev.csv`, chạy các **bộ nhận diện** trong `ngay-05/nhan-dien.json`, rồi so với nhãn đúng trong `du-lieu/chat_dev_nhan.csv`. Đây là phiên bản thu nhỏ của cách Microsoft Presidio làm: mẫu, điểm, ngữ cảnh.

### Một bộ nhận diện gồm gì

```json
{
  "loai": "STK",
  "mau": ["(?<!\\d)\\d{9,14}(?!\\d)"],
  "diem": 0.2,
  "ngu_canh": ["stk", "tài khoản", "ngân hàng"],
  "them_khi_co_ngu_canh": 0.6,
  "loai_tru": ["khiếu nại"],
  "kiem_tra": ""
}
```

| Trường | Ý nghĩa |
|---|---|
| `loai` | Một trong EMAIL, SDT, CCCD, BIEN_SO, STK, THE, HO_TEN, DIA_CHI |
| `mau` | Danh sách regex Python. Trong JSON mọi dấu `\` phải viết gấp đôi: `\d` thành `\\d` |
| `diem` | Điểm khởi đầu của một đoạn khớp mẫu, từ 0 đến 1 |
| `ngu_canh` | Nếu một trong các từ này nằm trong 40 ký tự đứng trước, cộng `them_khi_co_ngu_canh` (mặc định 0,35) |
| `loai_tru` | Nếu một trong các từ này nằm trong 40 ký tự đứng trước, trừ 0,5 |
| `kiem_tra` | `luhn` (số thẻ) hoặc `ma_tinh_cccd` (12 số, ba số đầu là mã tỉnh 001–096). Không qua thì trừ 0,5 |

Đoạn nào có điểm ≥ `nguong` (mặc định 0,5) thì được báo. Hai đoạn chồng nhau thì giữ đoạn điểm cao hơn.

**Mẹo chọn điểm.** Mẫu rất đặc trưng (email, biển số) cho điểm cao, không cần ngữ cảnh. Mẫu dễ nhầm (một dãy 9–14 số có thể là tài khoản, mã giao dịch, số khiếu nại) cho điểm **thấp hơn ngưỡng** và để ngữ cảnh kéo lên.

### Regex đủ dùng cho Lab 5

| Viết | Nghĩa | Ví dụ |
|---|---|---|
| `\d` | một chữ số | `\d{3}` khớp `123` |
| `{9,14}` | lặp từ 9 đến 14 lần | |
| `[ .]?` | có thể có một dấu cách hoặc dấu chấm | `0912 345 678`, `0912.345.678` |
| `(?:3\|5\|7)` | một trong các lựa chọn, không đánh số nhóm | |
| `\b` | ranh giới từ | `\bCX` không khớp giữa chữ |
| `(?<!\d)` | phía trước **không** là chữ số | tránh khớp giữa một dãy số dài hơn |
| `(?!\d)` | phía sau **không** là chữ số | |
| `[A-Z]{1,2}` | một hoặc hai chữ in hoa | biển số `51F`, `30LD` |

Thử nhanh một câu trước khi chạy cả tập:

```bash
python3 scripts/quet_pii.py --van-ban "Tài xế báo STK 0011004455667 Vietcombank"
```

### Đọc kết quả

Script in từng **BÁO NHẦM** (máy báo, nhãn không có) và **BỎ SÓT** (nhãn có, máy không báo), rồi bảng:

- **Precision** = đúng / (đúng + báo nhầm): trong những gì máy che, bao nhiêu phần đúng là dữ liệu cá nhân.
- **Recall** = đúng / (đúng + bỏ sót): trong dữ liệu cá nhân thật, máy tìm được bao nhiêu.
- **F1** cân bằng hai số trên.

Khi che trước lúc chuyển dữ liệu đi, **bỏ sót đắt hơn báo nhầm**: bỏ sót là một số căn cước lọt ra ngoài; báo nhầm là một mã chuyến bị che oan. Nhưng báo nhầm quá nhiều làm bản đã che vô dụng. Ghi lựa chọn của nhóm vào `lab-5.md`.

**Bẫy cài sẵn:** mã chuyến `CX48…`, số tiền, mã khuyến mãi, hotline `1900 6868`, số đơn khiếu nại 12 số bắt đầu bằng 0, mã giao dịch 16 số, ngày tháng, km.

**Bắt buộc:** SDT, CCCD, BIEN_SO, STK, THE (EMAIL đã có). HO_TEN và DIA_CHI khó hơn, làm nếu còn giờ; regex không thể bắt mọi tên người, và đó là lý do các công cụ thật dùng thêm mô hình ngôn ngữ.

## Chặng 2 · Che theo người nhận (12 phút)

`ngay-05/chinh-sach-che.json` chọn một toán tử cho mỗi loại:

| Toán tử | Kết quả với `0912 345 678` | Dùng khi |
|---|---|---|
| `giu` | `0912 345 678` | Người nhận được phép thấy (hiếm) |
| `xoa` | (rỗng) | Không ai cần giá trị này |
| `thay` hoặc `thay:<NHAN>` | `<SDT>` | Cần biết "ở đây có một số điện thoại" |
| `che:3` | `**** *** 678` | Người nhận cần đối chiếu vài ký tự cuối với khách |
| `token` | `TK_SDT_3f9a0c12be` | Cần **nối bảng** hoặc đếm theo người mà không thấy giá trị |

Token trong lab được tạo bằng HMAC-SHA256 với khóa bí mật. Để nối hai nguồn, cần dùng cùng khóa và cùng cách chuẩn hóa số điện thoại. Giữ khóa ngoài repo và ngoài bản giao cho người phân tích. Token giống nhau vẫn cho phép liên kết các bản ghi, nên dữ liệu đã token hóa vẫn là **dữ liệu cá nhân đã giả danh**. Với ẩn danh, cần đánh giá khả năng nhận diện lại bằng cả dữ liệu bổ sung.

```bash
export CASECO_KHOA_TOKEN="mot-chuoi-bi-mat-cua-nhom"      # PowerShell: $env:CASECO_KHOA_TOKEN = "..."
python3 scripts/quet_pii.py --tap kiem --che
```

Mở `ket-qua/chat_kiem_da_che.csv`, đọc 10 dòng: còn sót gì không?

Phần lý do trong `lab-5.md` trả lời ba câu: token tất định (cùng số ra cùng token) giúp nối bảng nhưng cũng cho phép nối các tập với nhau, vậy loại nào thật sự cần nối? Ai giữ khóa, và người đó có phải người nhận dữ liệu không? Nhân viên tổng đài làm việc trên bản che; khi nào mới được thấy số thật?

## Chặng 3 · Ma trận truy cập (12 phút)

`scripts/kiem_truy_cap.py` đọc `ngay-05/phan-loai-truong.csv` và `ngay-05/ma-tran-truy-cap.csv`, rồi xét 10 yêu cầu trong `du-lieu/yeu-cau-truy-cap.csv`.

| Cột ma trận | Giá trị |
|---|---|
| `quyen` | `KHONG` < `TONG_HOP` (chỉ số liệu gộp) < `TOKEN` < `CHE` < `DAY_DU` |
| `dieu_kien` | bỏ trống, `co_ticket`, `trong_ca`, hoặc cả hai nối bằng `;` |
| `muc_dich_duoc_phep` | ghi chú cho người đọc; script không xét |

Ô trống hay thiếu dòng là `KHONG`: **mặc định từ chối**. Một yêu cầu nhiều trường chỉ được **CẤP** khi mọi trường được cấp; một phần được cấp thì in **CẤP MỘT PHẦN**. Điều kiện là phần ABAC: cùng vai trò, cùng lớp, nhưng ngoài ca hoặc không có ticket thì từ chối.

Với mỗi yêu cầu, nhóm hỏi: mục đích có cần đúng trường này không, có cần ở dạng đầy đủ không? Nếu máy cấp mà nhóm thấy không nên, sửa ma trận, không sửa yêu cầu.

## Chặng 4 · Lịch lưu giữ (14 phút)

**Sự kiện kịch bản:** CaseCo có giấy phép kinh doanh vận tải hành khách bằng xe hợp đồng. Mỗi chuyến là một hợp đồng vận tải điện tử. Xe gắn thiết bị giám sát hành trình (GSHT) và camera giám sát người lái. App tài xế cũng gửi GPS riêng, tách khỏi thiết bị GSHT.

Điền `ngay-05/lich-luu-giu.csv` cho 10 tập dữ liệu trong `du-lieu/kho_luu_tru.csv`:

| Cột | Ví dụ |
|---|---|
| `thoi_han_thang` | `24` (số tháng sau khi hết năm phát sinh dữ liệu) |
| `tinh_tu` | `cuoi_nam_tao` (để nguyên) |
| `can_cu` | văn bản và điều; hoặc "mục đích …, chờ Pháp chế xác nhận" |
| `khi_het_han` | `XOA`, `AN_DANH` hoặc `LUU_TRU_LANH` |
| `owner` | chức danh nghiệp vụ |

```bash
python3 scripts/kiem_luu_giu.py                  # tính đến 3/12/2026
python3 scripts/kiem_luu_giu.py --ngay 2027-12-31
```

Script tôn trọng `du-lieu/giu_phap_ly.csv`: dữ liệu đang bị giữ pháp lý thì **không xóa dù đã hết hạn**. Lệnh giữ đã kết thúc thì lịch bình thường chạy lại.

Hai căn cứ đã chắc: chứng từ kế toán theo Nghị định 174/2016/NĐ-CP (chứng từ dùng trực tiếp ghi sổ: tối thiểu 10 năm, Điều 13). Ảnh thẻ căn cước và dữ liệu sinh trắc học thuộc nhóm nhạy cảm theo [Nghị định 356/2025/NĐ-CP](https://vanban.chinhphu.vn/?docid=216387&pageid=27160&typegroupid=4), khoản 1 Điều 4, điểm i và đ. Với ảnh cá nhân, kiểm tra mục đích và cách xử lý trước khi chọn Điều 3 hay Điều 4. Ghi căn cứ và thời hạn theo mục đích, nghĩa vụ áp dụng và lệnh giữ pháp lý nếu có.

Vì CaseCo kinh doanh vận tải, ba tập có **sàn luật** nhóm tự tìm điều và số tháng: `chuyen_di` (hợp đồng điện tử, Nghị định 158/2024/NĐ-CP), `du_lieu_gsht` và `hinh_anh_lai_xe` (Thông tư 71/2024/TT-BCA). Thời hạn ngắn hơn sàn là sai. Cẩn thận: `diem_gps_tho` đến từ app, không phải thiết bị GSHT.

Tập không có sàn luật thì hạn do công ty đặt, nhưng phải công khai trước khi thu và hủy khi hết hạn (Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15, Điều 16, 17, 20). Ghi mục đích và câu hỏi cho Pháp chế.
