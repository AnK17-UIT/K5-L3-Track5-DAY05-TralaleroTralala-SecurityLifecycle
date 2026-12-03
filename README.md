<p align="center">
  <img src="docs/assets/hero.svg" alt="Bảo mật, phân loại và vòng đời dữ liệu · Track 5 · Ngày 5" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%205-667085?style=flat-square">
</p>

<h3 align="center">Ai được xem dữ liệu này, ở dạng nào,<br><em>và giữ nó trong bao lâu?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe) và mọi tên, số điện thoại, số căn cước, số tài khoản trong [`du-lieu/`](du-lieu/) là giả lập, sinh ngẫu nhiên. Vụ Capital One (2019) dùng ở phần mở đầu là sự kiện có thật.

Bốn ngày trước, nhóm đã có hội đồng và RACI (Ngày 2), catalog và glossary (Ngày 3), quy tắc chất lượng (Ngày 4). Tất cả mới trả lời "dữ liệu này là gì, của ai, có đúng không". Ngày 5 hỏi phần còn lại: **ai được xem, ở dạng nào, trong bao lâu**. Nhóm phân loại 20 trường của CaseCo, viết ma trận truy cập cho bốn vai trò, dạy máy tìm dữ liệu cá nhân trong chat tổng đài để che trước khi chia sẻ cho người có quyền nhận, rồi viết lịch lưu giữ. Cuối buổi là **Checkpoint 1**: nộp Data Governance Charter gom kết quả của cả năm ngày.

**Hình thức:** ba chu trình, Lab 5 và Checkpoint 1 làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp và bài viết sau buổi làm cá nhân.

**Dành cho ai:** chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. Lab 5 sửa file JSON và CSV rồi chạy script; regex được giải thích trong [handout 13](docs/handouts/13-huong-dan-lab-5.md). Mở [`docs/lab/huong-dan-hoc-vien-ngay-5.html`](docs/lab/huong-dan-hoc-vien-ngay-5.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- xếp một trường vào **một trong bốn lớp** (Công khai, Nội bộ, Mật, Hạn chế) và chỉ ra nó là dữ liệu cá nhân **cơ bản, nhạy cảm** hay không phải dữ liệu cá nhân theo [Nghị định 356/2025/NĐ-CP](https://vanban.chinhphu.vn/?docid=216387&pageid=27160&typegroupid=4);
- viết ma trận truy cập theo **đặc quyền tối thiểu**, phân biệt RBAC và ABAC, và quyết định cấp hay từ chối một yêu cầu cụ thể;
- chọn kỹ thuật bảo vệ đúng chỗ: **mã hóa, token, che tĩnh, che động, giả danh, ẩn danh**, và nói vì sao mã hóa không giải quyết được quyền riêng tư;
- đo một bộ nhận diện dữ liệu cá nhân bằng **precision, recall, F1** và giải thích vì sao báo nhầm và bỏ sót có giá khác nhau;
- viết lịch lưu giữ có thời hạn, căn cứ, việc khi hết hạn, và tôn trọng **lệnh giữ pháp lý**.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được cả ba script của lab.

2. Mở fork Ngày 2, 3, 4 của nhóm: Checkpoint 1 chép RACI, catalog và quy tắc chất lượng từ đó.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>Capital One · bình chọn"] --> C1["0:10 Chu trình 1<br/>phân loại"]
    C1 --> C2["0:30 Chu trình 2<br/>truy cập"]
    C2 --> C3["0:50 Chu trình 3<br/>bảo vệ · vòng đời"]
    C3 --> L["1:20 Lab 5<br/>50 phút"]
    L --> K["2:10 Checkpoint 1<br/>Charter"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: một cấu hình sai, khoảng 106 triệu hồ sơ. Bình chọn "Mã hóa hết là dữ liệu an toàn" | Câu trả lời để so lúc cuối giờ |
| 0:10–0:30 | Chu trình 1 · Phân loại: bốn lớp, dữ liệu cá nhân cơ bản và nhạy cảm, phân loại 20 trường | [`ngay-05/phan-loai-truong.csv`](ngay-05/phan-loai-truong.csv) |
| 0:30–0:50 | Chu trình 2 · Truy cập: đặc quyền tối thiểu, RBAC và ABAC, hàng và cột, tách nhiệm vụ. Coach có thể dùng [vòng phản biện 6 phút](docs/handouts/16-phan-bien-quyen-truy-cap.md) để chốt chu trình. | [`ngay-05/ma-tran-truy-cap.csv`](ngay-05/ma-tran-truy-cap.csv) |
| 0:50–1:10 | Chu trình 3 · Bảo vệ và vòng đời: sáu tình huống chọn kỹ thuật; lưu giữ, giữ pháp lý, tiêu hủy | Nháp [`ngay-05/lich-luu-giu.csv`](ngay-05/lich-luu-giu.csv) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | **Lab 5** (bốn chặng, bảng dưới) | [`ngay-05/lab-5.md`](ngay-05/lab-5.md) |
| 2:10–2:45 | **Checkpoint 1**: hoàn thiện Charter, một nhóm bốc thăm trình bày 5 phút, chấm chéo theo phiếu | [`capstone/van-hanh/charter-v0.md`](capstone/van-hanh/charter-v0.md), [`capstone/checkpoint-1.md`](capstone/checkpoint-1.md) |
| 2:45–3:00 | Bàn giao: bình chọn lại câu mở đầu, phiếu ra lớp | Phiếu giấy |

## Lab 5 · Ai được xem, ở dạng nào, trong bao lâu (50 phút)

| Chặng | Việc | Lệnh |
|---|---|---|
| 1 · 12′ · Nhận diện | Sửa `ngay-05/nhan-dien.json`: sửa bộ SDT, thêm CCCD, BIEN_SO, STK, THE (HO_TEN, DIA_CHI nếu còn giờ, không tính điểm). Đọc từng dòng BÁO NHẦM và BỎ SÓT, sửa, chạy lại | `python3 scripts/quet_pii.py` |
| 2 · 12′ · Che | Chọn toán tử cho từng loại trong `ngay-05/chinh-sach-che.json`, theo người nhận bản đã che. Che tập kiểm | `python3 scripts/quet_pii.py --tap kiem --che` |
| 3 · 12′ · Truy cập | Chạy ma trận trên 10 yêu cầu trong `du-lieu/yeu-cau-truy-cap.csv`. Đồng ý hay không với từng quyết định; sửa ma trận nếu không | `python3 scripts/kiem_truy_cap.py` |
| 4 · 14′ · Lưu giữ | Điền lịch cho 10 tập dữ liệu (CaseCo là đơn vị kinh doanh vận tải, xe gắn GSHT và camera lái xe), chạy trên kho và danh sách giữ pháp lý; trả lời bốn câu hỏi, viết Kết luận | `python3 scripts/kiem_luu_giu.py` |

Thử một câu bất kỳ: `python3 scripts/quet_pii.py --van-ban "Gọi giúp em 0912 345 678 nhé"`.

**Tập kiểm** `du-lieu/chat_kiem.csv` không có nhãn. Giảng viên chấm `nhan-dien.json` của nhóm trên tập này. Chỉ chỉnh bộ nhận diện theo tập dev; khớp riêng từng câu trong tập kiểm thường làm điểm tụt.

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Mặc định là từ chối.** Một vai trò chỉ thấy lớp dữ liệu mà ma trận ghi rõ. Ô bỏ trống là không có quyền.
> - **Căn cứ là văn bản và điều.** "Theo luật" không phải căn cứ. Chưa chắc thì viết câu hỏi cho Pháp chế.
> - **Owner là chức danh nghiệp vụ.** Data Engineering và IT là custodian: giữ khóa, chạy lệnh xóa, nhưng không quyết.
> - **Chỉ bản đã che mới được dán vào trợ lý AI**, và chỉ khi bản đã che thuộc lớp được phép.
> - **Không ghi khóa token vào repo.** Đặt biến môi trường `CASECO_KHOA_TOKEN`; không đặt thì script dùng khóa mẫu và in cảnh báo.
> - Ghi đúng kết quả máy in ra. Không sửa `du-lieu/`.

## Chấm điểm

- **Lab 5 (nhóm, 100 điểm):** Phân loại 20 · Nhận diện trên tập kiểm 30 · Che 15 · Ma trận 20 · Lưu giữ 15.
- **Checkpoint 1 (nhóm, 20% điểm khóa học):** Charter bốn mục và soát chéo owner. Phản hồi bằng văn bản trong 48 giờ.
- **Phiếu ra lớp (cá nhân, trên giấy):** hai câu, mỗi câu 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 15](docs/handouts/15-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY05-TenNhom-SecurityLifecycle`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit                 # mốc cuối Lab 5
python3 -m labkit --checkpoint-1  # mốc Checkpoint 1
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 5 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 5, Checkpoint 1, phiếu ra lớp và bài về nhà
du-lieu/             chat dev (có nhãn) và chat kiểm, danh mục 20 trường, 10 yêu cầu truy cập, kho lưu trữ, giữ pháp lý
ngay-05/             nhan-dien.json, chinh-sach-che.json, phân loại, ma trận, lịch lưu giữ, lab-5.md
capstone/van-hanh/   charter-v0.md (mục Ngày 5)
capstone/            checkpoint-1.md: phiếu tự kiểm Checkpoint 1
scripts/             quet_pii.py · kiem_truy_cap.py · kiem_luu_giu.py
labkit/              python3 -m labkit [--checkpoint-1]
ket-qua/             bản đã che do quet_pii.py --che ghi ra
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `nhan-dien.json không đọc được` | thiếu dấu phẩy, hoặc `\d` chưa viết thành `\\d` trong JSON | trong JSON mọi dấu `\` của regex phải gấp đôi |
| Bộ SDT bắt cả mã chuyến `CX48…` hay số khiếu nại | regex thiếu ranh giới hoặc thiếu ngữ cảnh | thêm `\b`, thêm `loai_tru`, hoặc giảm `diem` và thêm `ngu_canh` |
| Bộ THE bắt mã giao dịch 16 số | mã giao dịch không qua kiểm tra Luhn | thêm `"kiem_tra": "luhn"` |
| Yêu cầu hợp lý vẫn bị từ chối | ô quyền trống, hoặc điều kiện `co_ticket`, `trong_ca` không thỏa | đọc dòng "vì" mà script in ra |
| `CHƯA CÓ LỊCH` | tên tập dữ liệu gõ sai | chép đúng tên từ `du-lieu/kho_luu_tru.csv` |

</details>

## Ghi công

Bốn lớp phân loại theo cách làm phổ biến trong doanh nghiệp (Public, Internal, Confidential, Restricted). Danh mục dữ liệu cá nhân cơ bản và nhạy cảm theo Nghị định 356/2025/NĐ-CP hướng dẫn Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (hiệu lực 1/1/2026); dữ liệu quan trọng và cốt lõi theo Luật Dữ liệu 60/2024/QH15. Thời hạn lưu chứng từ kế toán theo Nghị định 174/2016/NĐ-CP. Cách bộ nhận diện chấm điểm theo mẫu và ngữ cảnh mô phỏng [Microsoft Presidio](https://microsoft.github.io/presidio/), viết lại không cần thư viện. Vụ Capital One theo [trang thông tin của Capital One](https://www.capitalone.com/digital/facts2019/), [Computer Weekly (30/7/2019)](https://www.computerweekly.com/news/252467556/Former-AWS-engineer-arrested-for-Capital-One-data-breach) và [quyết định phạt của OCC (8/2020)](https://www.occ.gov/news-issuances/news-releases/2020/nr-occ-2020-101.html). Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day05**. Form không yêu cầu email, họ tên hoặc MSSV.
