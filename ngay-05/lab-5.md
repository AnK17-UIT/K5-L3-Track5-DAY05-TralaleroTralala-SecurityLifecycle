# Lab 5 · Ai được xem, ở dạng nào, trong bao lâu · Nhóm TralaleroTralala

> Điền trong giờ. Mỗi ô "…" phải được thay bằng nội dung thật trước khi chạy `python3 -m labkit`.
> Ghi đúng kết quả máy in ra; không chạy lại cho tới khi đẹp.

## Chặng 1 · Nhận diện dữ liệu cá nhân trong chat (tập dev)

| Lần chạy | Bộ nhận diện đã có | Precision | Recall | F1 | Báo nhầm đáng chú ý nhất |
|---|---|---:|---:|---:|---|
| Khởi đầu | EMAIL, SDT đơn giản | 1.00 | 0.14 | 0.25 | Không có FP; 72 FN trên tất cả loại |
| Sau khi sửa | EMAIL, SDT, CCCD, BIEN_SO, STK, THE | 1.00 | 0.70 | 0.83 | Không có FP; còn 25 FN thuộc HO_TEN, DIA_CHI |

Các chỉ số trên là dòng Tổng do máy in, bao gồm cả hai loại tùy chọn. Output khởi đầu do TV1 cung cấp; lần sau được chạy bằng `python3 scripts/quet_pii.py` sau khi bổ sung cấu hình:

```text
# Quét chat_dev.csv: 60 tin, 12 phát hiện, ngưỡng 0.5
| Loại | Đúng | Báo nhầm | Bỏ sót | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| BIEN_SO | 0 | 0 | 9 | 0.00 | 0.00 | 0.00 |
| CCCD | 0 | 0 | 10 | 0.00 | 0.00 | 0.00 |
| DIA_CHI | 0 | 0 | 5 | 0.00 | 0.00 | 0.00 |
| EMAIL | 9 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| HO_TEN | 0 | 0 | 20 | 0.00 | 0.00 | 0.00 |
| SDT | 3 | 0 | 13 | 1.00 | 0.19 | 0.32 |
| STK | 0 | 0 | 8 | 0.00 | 0.00 | 0.00 |
| THE | 0 | 0 | 7 | 0.00 | 0.00 | 0.00 |
| **Tổng** | 12 | 0 | 72 | 1.00 | 0.14 | 0.25 |

# Quét chat_dev.csv: 60 tin, 59 phát hiện, ngưỡng 0.5
| Loại | Đúng | Báo nhầm | Bỏ sót | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| BIEN_SO | 9 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| CCCD | 10 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| DIA_CHI | 0 | 0 | 5 | 0.00 | 0.00 | 0.00 |
| EMAIL | 9 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| HO_TEN | 0 | 0 | 20 | 0.00 | 0.00 | 0.00 |
| SDT | 16 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| STK | 8 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| THE | 7 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| **Tổng** | 59 | 0 | 25 | 1.00 | 0.70 | 0.83 |
```

- Tính riêng sáu loại bắt buộc từ các TP/FP/FN trên: khởi đầu TP=12, FP=0, FN=47, Precision=1.00, Recall≈0.2034, F1≈0.3380; sau sửa TP=59, FP=0, FN=0, cả ba chỉ số bằng 1.00. Đây là số tính lại, không phải dòng Tổng máy in. Chưa có F1 tập kiểm; kết quả dev không bảo đảm đạt ngưỡng chấm trên tập kiểm.
- SDT: thay mẫu chỉ nhận 10 chữ số liền bằng mẫu cho phép đầu `0` hoặc `+84`, dấu cách/chấm giữa chữ số và nhóm đầu di động `[35789]`. D007 minh họa dấu chấm, D031 dấu cách, D011 đầu quốc tế. Cả 13 FN SDT được khắc phục; TP từ 3 lên 16, Precision giữ 1.00, Recall từ 0.19 lên 1.00, F1 từ 0.32 lên 1.00.
- CCCD: thêm mẫu đúng 12 chữ số, điểm cơ sở 0.30, cộng 0.35 khi có `cccd` hoặc `căn cước`, kiểm tra `ma_tinh_cccd`. Kiểm tra của script chỉ xét độ dài và tiền tố 001–096, không xác thực đầy đủ căn cước. Khắc phục 10 FN; Precision/Recall/F1 từ 0.00 lên 1.00.
- BIEN_SO: cấu trúc hai số, một chữ hoa, tùy chọn một số, gạch nối, ba số, dấu chấm, hai số; bao phủ D011 và D017. Khắc phục 9 FN; Precision/Recall/F1 từ 0.00 lên 1.00. Chưa hỗ trợ mọi dạng biển hoặc chữ thường.
- STK: mẫu 8–19 chữ số chỉ tạo ứng viên; điểm cơ sở 0.30 dưới ngưỡng, cần ngữ cảnh `stk` hoặc `tài khoản ngân hàng` để đạt 0.65. Khoảng độ dài là giả thuyết thiết kế, không phải xác thực ngân hàng. Khắc phục 8 FN; Precision/Recall/F1 từ 0.00 lên 1.00.
- THE: nhận 16 chữ số liền hoặc bốn nhóm bốn số; điểm 0.30, cần ngữ cảnh `thẻ` cộng 0.35 và vượt Luhn. Kiểm tra thất bại trừ 0.50 nên còn 0.15, dưới ngưỡng. Khắc phục 7 FN; Precision/Recall/F1 từ 0.00 lên 1.00. Chưa hỗ trợ mọi độ dài thẻ.
- EMAIL giữ nguyên, TP=9, FP=FN=0. Ngưỡng chung giữ 0.50. Các thay đổi được đo chung trong một lần chạy sau bổ sung; chưa đo riêng tác động độc lập của từng thành phần regex/ngữ cảnh.
- Bộ khó nhất là STK vì độ dài chồng lấn SDT, CCCD và THE; ngữ cảnh phía trước có thể thuộc một số khác. Script chỉ xét cửa sổ 40 ký tự phía trước bằng chuỗi con, không hiểu câu; chưa thêm từ loại trừ vì dev chưa cho thấy FP làm căn cứ.
- Một báo nhầm nhóm cố ý chấp nhận: chưa có trong lần chạy thực tế; không tạo ví dụ giả thành kết quả thực nghiệm. Rủi ro còn lại là ngữ cảnh lây sang số khác và số dính chữ bị lookaround loại bỏ.
- Kiểm tra bổ sung trên nhãn dev: cả 59 phát hiện bắt buộc khớp chính xác loại và hai ranh giới, không chỉ chồng lấn theo cách chấm của script.
- Nguồn mẫu: EMAIL kế thừa cấu hình khởi đầu của repo; các mẫu mới do Codex đề xuất, TV1 duyệt, dựa trên định dạng và lỗi của tập dev cùng cơ chế thực tế trong `scripts/quet_pii.py`. Không coi đây là mẫu chính thức của cơ quan cấp giấy tờ/ngân hàng. Không dùng tập kiểm để chỉnh regex, điểm, ngưỡng hoặc ngoại lệ.

## Chặng 2 · Che theo người nhận

Người nhận của chính sách đang thực thi là nhà khoa học dữ liệu nội bộ được cấp quyền, cần nối chat với chuyến theo khách qua SDT. Script đọc chính sách phẳng theo loại, không tự chọn theo vai trò; bảng phân biệt người nhận bên dưới là yêu cầu cho từng luồng, không phải tính năng đã có của script. Chính sách che không cấp quyền truy cập: ma trận hiện tại từ chối yêu cầu Y04. Bản xuất này chỉ chuẩn bị cho một tập phân tích riêng; chỉ được giao cho người nhận sau khi owner nghiệp vụ duyệt nhu cầu nối, phạm vi và thời hạn, đồng thời thiết lập quyền cho luồng riêng. Chưa có bằng chứng phê duyệt này trong lab; không diễn giải token thành quyền nối tự động.

| Loại | Toán tử trong `chinh-sach-che.json` | Người nhận bản đã che | Vì sao chọn toán tử này |
|---|---|---|---|
| EMAIL | `thay:<EMAIL>` | Nhà khoa học dữ liệu nội bộ | Giữ dấu hiệu có email, không cần địa chỉ thật hoặc nối bằng email |
| SDT | `token` | Nhà khoa học dữ liệu nội bộ | Nối theo khách mà không cung cấp số thật; chỉ dùng vì có nhu cầu nối |
| CCCD | `thay:<CCCD>` | Nhà khoa học dữ liệu nội bộ | Không cần định danh căn cước hoặc giữ đuôi số để phân tích chat |
| BIEN_SO | `thay:<BIEN_SO>` | Nhà khoa học dữ liệu nội bộ | Giữ ngữ nghĩa nhắc tới xe; không cần theo dõi xe cụ thể |
| STK | `thay:<STK>` | Nhà khoa học dữ liệu nội bộ | Phân tích sự cố chuyển tiền không cần số tài khoản hoặc token tài khoản |
| THE | `thay:<THE>` | Nhà khoa học dữ liệu nội bộ | Không cần đối soát từng thẻ; không giữ đuôi số ngoài mục đích cần thiết |
| HO_TEN | `thay:<HO_TEN>` | Nhà khoa học dữ liệu nội bộ | Không cần tên thật; cấu hình dự phòng, hiện chưa có bộ nhận diện |
| DIA_CHI | `thay:<DIA_CHI>` | Nhà khoa học dữ liệu nội bộ | Không cần địa chỉ chi tiết; cấu hình dự phòng, hiện chưa có bộ nhận diện |

Không cấu hình `giu`. Không chọn `xoa` vì nhãn loại giúp giữ nghĩa của câu chat. Không chọn `che:n` cho bản phân tích này vì chưa có nhu cầu nghiệp vụ giữ ký tự cuối; che một phần vẫn tiết lộ thông tin. Chính sách không bảo vệ đoạn bị bộ nhận diện bỏ sót.

| Người nhận | Mức hiển thị theo mục đích |
|---|---|
| Nhà khoa học dữ liệu nội bộ | Chính sách JSON hiện tại: token SDT phục vụ nối, các loại khác thay nhãn; hạn chế quyền truy cập và mục đích sử dụng |
| Tổng đài viên xử lý yêu cầu | Mặc định thay nhãn hoặc che một phần nếu cần xác nhận; chỉ mở số thật cần thiết khi khách mở yêu cầu hỗ trợ, qua luồng được cấp quyền và có nhật ký. CSV hiện tại không có cơ chế mở lại số thật |
| Trợ lý AI | Luồng không cần nối dùng nhãn thay thế thay vì token SDT. Chỉ chia sẻ khi dữ liệu sau xử lý được phân loại và kênh nhận được phép; không dùng trực tiếp bản xuất hiện tại cho AI công cộng |

- Token SDT do script tạo bằng HMAC-SHA256 trên loại và giá trị chuẩn hóa, lấy 10 ký tự hex. Cùng khóa, loại và giá trị chuẩn hóa tạo cùng token; muốn nối với chuyến phải dùng cùng quy tắc và khóa trong dịch vụ được kiểm soát. `thay:<SDT>` làm mọi số thành cùng nhãn nên mất khả năng phân biệt khách. Token rút gọn có rủi ro va chạm; không dùng làm khóa duy nhất mà không kiểm tra va chạm.
- Token tất định cho phép liên kết giữa các tập, nên vẫn là dữ liệu giả danh, chỉ dùng khi thực sự cần nối; không đồng nghĩa ẩn danh. Chỉ token hóa SDT không bảo đảm nối được khi chat thiếu SDT hoặc một khách đổi số.
- Đề xuất quản lý khóa: custodian được chỉ định thuộc bộ phận an toàn thông tin giữ khóa trong kho bí mật/KMS; tiến trình token hóa nhận khóa lúc chạy qua biến môi trường. Người nhận dữ liệu không có quyền đọc khóa. Áp dụng quyền tối thiểu, phê duyệt truy cập, ghi nhật ký, luân chuyển có phiên bản và thu hồi khi lộ; tách khóa token khỏi khóa mã hóa. Đây là thiết kế quản trị, không khẳng định kho khóa đã được triển khai. Không ghi giá trị khóa vào repo, log hoặc tài liệu.
- Bản `ket-qua/chat_kiem_da_che.csv` chưa được coi là Công khai: token còn liên kết được, nội dung tự do có thể còn tên, địa chỉ hoặc định danh bỏ sót. Dev còn 20 FN họ tên và 5 FN địa chỉ; khai báo toán tử không khắc phục việc thiếu bộ nhận diện. Đề xuất giữ bản xuất ở lớp Mật hoặc cao hơn nếu nội dung còn lại yêu cầu, không tự hạ lớp chỉ vì đã token hóa; owner phải phê duyệt phân loại và người nhận trước khi chia sẻ; không dán vào trợ lý AI công cộng.
- Khi xuất tập kiểm chỉ dùng cấu hình đã chốt từ dev, không dùng nội dung kiểm để tinh chỉnh. Script đồng thời sinh `phat_hien_kiem.csv` chứa giá trị phát hiện thô; không đưa file này vào Git và chỉ quản lý bản chat đã che theo phạm vi TV1.
- Ghi nhận xuất tập kiểm từ terminal của TV1: lần đầu thiếu biến môi trường nên script cảnh báo dùng khóa mẫu; TV1 đã tạo khóa riêng trong môi trường và chạy lại cùng cấu hình, không còn cảnh báo. Output lần xuất cuối: `# Quét chat_kiem.csv: 180 tin, 157 phát hiện, ngưỡng 0.5`; `Tập kiểm không có nhãn trong repo: giảng viên chấm bằng nhãn riêng.` Đây chỉ là số phát hiện, không phải F1. Giữ `ket-qua/chat_kiem_da_che.csv`, đã xóa file `ket-qua/phat_hien_kiem.csv` vừa sinh. Không dùng thông tin tập kiểm để chỉnh nhận diện; không lưu giá trị khóa vào repo. Khóa hiện ở phiên terminal của TV1, chưa khẳng định đã lưu bền trong kho bí mật; cần chuyển giao qua cơ chế bí mật được duyệt nếu phải tái tạo token hoặc nối tập khác.

## Chặng 3 · Ma trận truy cập trên 10 yêu cầu

| Yêu cầu | Kết quả máy in | Nhóm có đồng ý không | Nếu không, nhóm sửa gì trong ma trận |
|---|---|---|---|
| Y01 | CẤP (`DAY_DU` cả hai trường) | Có. Gọi lại cần họ tên và số đầy đủ của khách thuộc ticket đang xử lý. | Giữ `co_ticket` và `trong_ca`. |
| Y02 | TỪ CHỐI | Có. Gọi lại khách không cần số căn cước tài xế, kể cả khi có ticket và đang trong ca. | Giữ mục đích riêng cho truy cập Hạn chế của tổng đài. |
| Y03 | CẤP MỘT PHẦN (`TONG_HOP` giá cước, từ chối GPS) | Có. Có thể khảo sát phân bố giá cước từ số liệu gộp. Tọa độ chính xác cần kiểm soát chặt hơn. | Đổi `TOKEN` thành `TONG_HOP` cho lớp Mật. Token hóa giá làm mất độ lớn cần cho phân tích. |
| Y04 | TỪ CHỐI | Có. Chỉ trả token số điện thoại không đủ để nối với lịch sử chuyến. | Bỏ `noi_bang_theo_khach` khỏi quy tắc lớp Mật. Nếu có nhu cầu nối được duyệt, dùng mã giả danh chung trong tập phân tích riêng. |
| Y05 | CẤP (`DAY_DU` cả hai trường) | Có trong luồng gửi. Hệ thống cần địa chỉ nhận và quyết định đồng ý của đúng khách. | Kiểm tra trạng thái đồng ý hiện hành trước khi gửi. Chỉ đưa hai cột cần thiết vào luồng gửi. |
| Y06 | TỪ CHỐI | Có. Gửi khuyến mãi không cần GPS điểm đón. | Giữ quyền `KHONG` cho marketing trên lớp Hạn chế. |
| Y07 | CẤP (`DAY_DU` cả hai trường) | Có trong quy trình duyệt eKYC. Cần đối chiếu ảnh giấy tờ và số đã khai. | Giữ cả hai điều kiện và mục đích duyệt hồ sơ. Chỉ mở hồ sơ gắn với ticket. |
| Y08 | TỪ CHỐI | Có. Yêu cầu thiếu ticket, ngoài ca và mục đích xếp ca không thuộc luồng duyệt hồ sơ. | Giữ nguyên. Nếu xếp ca cần kiểm tra đủ điều kiện, dùng trạng thái đã được duyệt thay cho bản khai sức khỏe. |
| Y09 | TỪ CHỐI | Có. Có ticket nhưng yêu cầu ngoài ca. | Giữ `trong_ca` và chuyển ticket cho người trực ca. |
| Y10 | CẤP (`TONG_HOP`) | Có. Phân tích kênh cần doanh thu gộp theo kênh và tuần. | Giữ quyền tổng hợp theo mục đích `phan_tich_kenh`. |

- **Tách nhiệm vụ.** Người Vận hành tài xế yêu cầu quyền xem hồ sơ eKYC qua ticket. Owner nghiệp vụ duyệt phạm vi và thời hạn. Custodian cấp và ghi nhật ký quyền theo phê duyệt. Người yêu cầu không tự duyệt hoặc tự cấp quyền.
- Script mô phỏng quyền theo vai trò, lớp, mục đích, ticket và ca làm. Ứng dụng cần kiểm thêm ticket có gắn với đúng khách hoặc hồ sơ, danh sách cột theo tác vụ và trạng thái đồng ý trước khi gửi tiếp thị. Điều này giới hạn Y01, Y05 và Y07 vào đúng dữ liệu cần thiết dù ma trận cấp quyền theo lớp.

## Chặng 4 · Lịch lưu giữ

Chạy `python scripts/kiem_luu_giu.py` với ngày mặc định 2026-12-03.

| Việc | Tổng số dòng (từ `kiem_luu_giu.py`) |
|---|---:|
| XOA | 222.496.000 |
| AN_DANH | 1.798.000 |
| LUU_TRU_LANH | 0 (không tập nào chọn việc này) |
| GIỮ PHÁP LÝ | 1.989.000 |

- **Ba tập có sàn luật vận tải.**
  - `chuyen_di`: 36 tháng. Nghị định 158/2024/NĐ-CP, Điều 18 khoản 2 điểm c, yêu cầu lưu dữ liệu hợp đồng điện tử tối thiểu 03 năm. Điều 7 khoản 6 yêu cầu lưu hợp đồng vận chuyển kèm danh sách hành khách tối thiểu 03 năm. Khi hết hạn, nhóm ẩn danh thay vì xóa: bỏ mã khách, mã tài xế và tọa độ, giữ ngày, kênh và giá cước để báo cáo doanh thu theo kênh.
  - `du_lieu_gsht`: 12 tháng. Thông tư 71/2024/TT-BCA, Điều 11 khoản 5, yêu cầu đơn vị kinh doanh vận tải lưu dữ liệu từ thiết bị giám sát hành trình tối thiểu 01 năm.
  - `hinh_anh_lai_xe`: 3 tháng. Cùng Điều 11 khoản 5 Thông tư 71/2024/TT-BCA, dữ liệu hình ảnh người lái xe lưu tối thiểu 03 tháng.
  - Mốc 03 năm và 01 năm ở Điều 9 khoản 9 của Thông tư 71 là nghĩa vụ của Cục Cảnh sát giao thông với hệ thống của Cục, không áp cho CaseCo.
  - Script tính hạn từ cuối năm tạo. Vì vậy thời hạn thực tế luôn dài hơn khi tính từ ngày tạo, nên đặt số tháng bằng sàn vẫn đủ.
  - `diem_gps_tho` không theo sàn GSHT vì nguồn là app tài xế gửi điểm mỗi 5 giây, không phải thiết bị giám sát hành trình mà Thông tư 71 quy định. Nhóm giữ 6 tháng theo mục đích điều phối và tính cước. Tóm tắt chuyến đã nằm trong `chuyen_di`. Quỹ đạo dày như vậy dễ lộ nơi ở và nơi làm của người dùng, nên hết hạn thì xóa.
- **Tập nhóm chưa chắc căn cứ:** `log_dang_nhap`.
  - Nhóm tạm áp 12 tháng theo Nghị định 53/2022/NĐ-CP, Điều 27 khoản 3, về nhật ký hệ thống phục vụ điều tra vi phạm pháp luật về an ninh mạng.
  - Câu hỏi gửi Pháp chế: điều khoản này, qua điểm b khoản 2 Điều 26 Luật An ninh mạng, có áp dụng cho nhật ký đăng nhập hệ thống nội bộ của CaseCo không? Luật An ninh mạng sửa đổi có hiệu lực 01/7/2026 có đổi mốc 12 tháng không?
  - Năm tập không có sàn luật (`chat_ho_tro`, `ghi_am_tong_dai`, `diem_gps_tho`, `anh_cccd_tai_xe`, `anh_khuon_mat_tai_xe`) đặt thời hạn theo mục đích, căn cứ Luật 19/2023/QH15 Điều 16, 17, 20. Mỗi tập có câu hỏi riêng gửi Pháp chế trong cột `ghi_chu` của `lich-luu-giu.csv`.
- **Giữ pháp lý.**
  - `chat_ho_tro`, `ghi_am_tong_dai` và `du_lieu_gsht` năm 2022 đã quá hạn từ 2023 hoặc 2024 nhưng vẫn giữ. Đây là chứng cứ cho vụ kiện tai nạn tháng 8/2022 đang xét xử. Xóa chứng cứ khi đang tranh chấp có thể bị coi là tiêu hủy chứng cứ, và CaseCo mất khả năng tự bảo vệ.
  - Lệnh giữ đứng trên lịch lưu giữ. Lệnh chỉ dừng việc xóa của đúng tập và đúng năm, các năm khác vẫn xóa bình thường.
  - Người đặt lệnh là người gỡ lệnh: Trưởng ban Pháp chế với ba lệnh của vụ kiện, Kế toán trưởng với lệnh thanh tra thuế. Khi gỡ, người đó ghi ngày vào `het_hieu_luc`. Owner dữ liệu và Data Engineering không tự gỡ lệnh.
  - Lệnh giữ `anh_cccd_tai_xe` năm 2020 đã hết hiệu lực từ 2025-06-30, nên dữ liệu năm 2020 bị xóa như các năm khác.
- **Ký lệnh xóa và lưu bằng chứng.**
  - Owner nghiệp vụ của từng tập ký lệnh xóa hoặc ẩn danh theo cột `owner` của `lich-luu-giu.csv`, sau khi kiểm không có lệnh giữ còn hiệu lực. Data Engineering là custodian, thực hiện xóa theo lệnh và không tự quyết định.
  - Bằng chứng xóa là biên bản ghi tập dữ liệu, năm, số dòng, việc đã làm, ngày, người ký và người thực hiện, kèm bản chạy `kiem_luu_giu.py` của kỳ đó. Biên bản lưu trong hồ sơ quản trị dữ liệu do Hội đồng dữ liệu giữ.
  - Biên bản không chứa dữ liệu đã xóa. Chứng từ kế toán hủy theo thủ tục tiêu hủy tài liệu kế toán.

**Kết luận:**

- Ba lớp kiểm soát trong bài phải đi cùng nhau. Phân loại cho biết trường nào nhạy cảm. Ma trận và chính sách che quyết định ai thấy dữ liệu, thấy ở dạng nào. Lịch lưu giữ quyết định dữ liệu tồn tại bao lâu.
- Điểm yếu nhất hiện nay là bộ nhận diện trên văn bản tự do. Bộ nhận diện chưa bắt được họ tên, địa chỉ và các định dạng lạ, ví dụ CCCD có dấu cách hay biển số viết thường. Vì vậy nhóm không ẩn danh chat mà xóa khi hết hạn, và giữ cột chat ở lớp Hạn chế.
- Phần còn mở là sáu câu hỏi gửi Pháp chế: một câu cho mỗi tập không có sàn luật, trong đó có câu dữ liệu GPS từ app có thuộc Thông tư 71/2024 không, và một câu về phạm vi áp dụng của Nghị định 53/2022 cho `log_dang_nhap`. Câu trả lời có thể đổi thời hạn trong lịch, nhưng không đổi cấu trúc kiểm soát.
