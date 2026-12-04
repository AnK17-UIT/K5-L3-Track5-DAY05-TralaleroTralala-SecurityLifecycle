# Charter quản trị dữ liệu CaseCo · v0 · Nhóm TralaleroTralala

> Charter này lớn dần qua 13 ngày. **Checkpoint 1 (Ngày 5)** chấm bốn mục: Vai trò (RACI Ngày 2), Glossary & catalog (Ngày 3), Lineage và chất lượng dữ liệu (Ngày 4), Phân loại, truy cập và vòng đời (Ngày 5). Chép ba mục đầu từ fork của các ngày trước. Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép từ [`capstone/van-hanh/raci.md`](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/main/capstone/van-hanh/raci.md) của fork Ngày 2 (nhóm Tập Đoàn Ba Chân). Ngày 12 rà lại.

R người làm · A người ký, **đúng một** mỗi dòng · C hỏi ý kiến trước · I báo sau · để trống nếu không liên quan.

TGĐ tổng giám đốc · CT HĐ chủ tịch hội đồng dữ liệu · TK VH, TK TC trưởng khối Vận hành, Tài chính · MKT trưởng Marketing · Steward steward dữ liệu chuyến đi · DE trưởng Data Engineering (custodian, không bao giờ là A).

Sáu dòng đầu chép từ [`ngay-02/lab-hoi-dong.md`](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/main/ngay-02/lab-hoi-dong.md). Các dòng sau là quyết định nhóm tự tìm trong hồ sơ CaseCo.

| Quyết định | TGĐ | CT HĐ | TK VH | TK TC | MKT | Steward | DPO | DE |
|---|---|---|---|---|---|---|---|---|
| Đổi hệ số cước theo tuyến | | C | A | C | I | C | | R |
| Đổi đơn vị tiền hoặc cách tổng hợp doanh thu | I | A | C | C | C | R | | R |
| Dùng số điện thoại hành khách cho SMS khuyến mãi | | C | A | | R | C | C | R |
| Chia sẻ dữ liệu chuyến đi cho đối tác ngoài | I | A | C | | C | C | C | R |
| Mua công cụ catalog 2 tỷ đồng/năm | A | R | I | C | I | C | I | C |
| Chuẩn hoá số điện thoại sai định dạng về E.164 | | | I | | | A | | R |
| Quy tắc ai ở chăm sóc khách hàng được xem chuyến đi, khi nào | | I | A | | | C | C | R |
| Tắt hệ thống giám sát truy cập dữ liệu trong 6 tháng để giảm chi phí | A | R | C | C | | I | C | R |

### Lý do chọn A cho hai dòng tự tìm

- **Quy tắc chăm sóc khách hàng xem chuyến đi:** ai được dùng dữ liệu của mình và cho việc gì là việc của owner. Dữ liệu chuyến đi chỉ có một owner (Trưởng khối Vận hành), chăm sóc khách hàng là bên dùng, không phải owner thứ hai. Dữ liệu không rời công ty và không cần ngân sách. Rủi ro pháp lý có nhưng xử lý trong quyền owner: DPO và Steward là C. Data Engineering là R (cấp quyền truy cập theo quy tắc), không phải A. Chủ tịch hội đồng là I vì cần biết để ghi sổ quyết định. Bài học từ ca Uber: nhân viên xem được dữ liệu chuyến đi mà không có quy tắc và người ký.
- **Tắt hệ thống giám sát truy cập:** có hai tín hiệu leo thang. Một là đổi ưu tiên (đánh đổi chi phí lấy kiểm soát an ninh), hai là rủi ro pháp lý và an ninh vì mất khả năng phát hiện truy cập trái phép. Không owner nào tự quyết được, nên lên ban chỉ đạo, Tổng giám đốc ký. Data Engineering là người xin nên là R, không bao giờ là A. Chủ tịch hội đồng là R: chủ trì đánh giá rủi ro, lập tờ trình. Tài chính (chi phí), DPO và Trưởng khối Vận hành (owner chịu rủi ro) là C. Bài học từ ca Equifax: thiết bị giám sát tắt 19 tháng và kẻ tấn công ở trong hệ thống 76 ngày.

## Glossary & catalog

Chép từ mục này trong [`capstone/van-hanh/charter-v0.md`](https://github.com/double-n-021/K5-L3-Track5-DAY03-NhungAnhChang3ChanPlus-MetadataCatalog/blob/main/capstone/van-hanh/charter-v0.md) của fork Ngày 3. Bằng chứng: [catalog](https://github.com/double-n-021/K5-L3-Track5-DAY03-NhungAnhChang3ChanPlus-MetadataCatalog/blob/main/capstone/catalog/README.md), [thuật ngữ](https://github.com/double-n-021/K5-L3-Track5-DAY03-NhungAnhChang3ChanPlus-MetadataCatalog/blob/main/capstone/thuat-ngu.md). Các lệnh và script nhắc tới dưới đây thuộc fork Ngày 3.

- Ai sở hữu chương trình catalog (chức danh): Trưởng Văn phòng Governance (Chủ tịch Hội đồng dữ liệu) chịu trách nhiệm chung về khung vận hành catalog; từng bộ dữ liệu trong catalog do một chức danh nghiệp vụ cụ thể làm owner (không giao cho Data Engineering hay IT).
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): `11/11` bộ dữ liệu (`100%`: owner `11/11`, mô tả đã duyệt `11/11`, dữ liệu cá nhân `11/11`), đo ngày `2026-12-02` bằng `python3 -m labkit` trên 11 bộ dữ liệu lõi của pipeline doanh thu và dữ liệu tài xế CaseCo.
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): Trước ngày `2027-03-02`, đạt độ phủ "đủ cả ba" `>= 90%` cho toàn bộ các bảng Tier-1 phục vụ báo cáo tài chính, vận hành và marketing; kèm chỉ số chất lượng: `>= 95%` bảng qua kiểm tra chọn mẫu hằng tháng khớp đúng schema và đơn vị tiền tệ thực tế, `0` mô tả `[AI, chưa duyệt]` tồn quá 14 ngày và `100%` bộ dữ liệu xuất hiện trong lineage tự động phải có dòng trong catalog.
- Quy tắc mô tả do AI viết: Mọi mô tả bảng/cột hoặc thuật ngữ do AI gợi ý khi chưa có người rà soát phải bắt đầu bằng tiền tố `[AI, chưa duyệt]` và không được tính vào "mô tả đã duyệt" khi đo độ phủ. Steward phải đối chiếu lại SQL và dữ liệu thực tế trước khi bỏ tiền tố (khi bỏ tiền tố, Steward chịu trách nhiệm như tự viết). AI không được tự chọn owner, steward, cột dữ liệu cá nhân hay CDE; không đưa giá trị dữ liệu cá nhân thật vào prompt.
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): Steward hoặc đại diện khối nghiệp vụ đề xuất (`Nháp`) -> Steward miền kiểm tra đủ 3 thành phần (sự kiện, khoảng thời gian, hệ thống nguồn), phần loại trừ và đối chiếu với SQL (`Chờ duyệt`) -> Người duyệt đúng tầng ký ban hành: `Owner của mảng` nếu thuật ngữ chỉ dùng nội bộ 1 khối, hoặc `Chủ tịch Hội đồng dữ liệu` nếu dùng chung nhiều khối (không ghi chung chung là "Hội đồng") -> chuyển trạng thái `Đã duyệt` kèm số phiên bản và ngày hiệu lực.
- Nhịp rà lại catalog và glossary: Steward rà soát hằng tháng và ngay khi có thay đổi schema/pipeline (hoặc khi `python3 scripts/lineage.py --ghi` cảnh báo bộ dữ liệu mới chưa có trong catalog); Chủ tịch Hội đồng dữ liệu cùng các Owner nghiệp vụ rà soát và ký xác nhận toàn diện hằng quý.
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: Có thể bị làm đẹp bằng cách dùng AI sinh mô tả hàng loạt rồi gỡ `[AI, chưa duyệt]` mà không kiểm chứng thực tế, viết mô tả sáo rỗng, gán đại owner cho đội kỹ thuật, hoặc loại bớt bảng đang thiếu khỏi catalog để giữ tỷ lệ `100%`. Nhóm chặn bằng 4 lớp: (1) chỉ đếm mô tả đã bỏ tag `[AI, chưa duyệt]`; (2) đối chiếu tự động giữa `lineage.py` và catalog để phát hiện bảng bị bỏ sót; (3) kiểm tra chọn mẫu ngẫu nhiên hằng tháng đối chiếu mô tả với SQL/dữ liệu thật (như kiểm tra cột `don_vi` chứa `nghin_VND` trong `thanh_toan`); (4) Owner nghiệp vụ ký xác nhận định kỳ hằng quý.

## Lineage và chất lượng dữ liệu

Chép từ mục này trong [`capstone/van-hanh/charter-v0.md`](https://github.com/double-n-021/K5-L3-Track5-DAY04-NhungAnhChang3Chan-DataQuality/blob/main/capstone/van-hanh/charter-v0.md) của fork Ngày 4. Các đường dẫn trong thư mục `capstone/chat-luong/` và `capstone/skills/` dưới đây nằm trong [fork Ngày 4](https://github.com/double-n-021/K5-L3-Track5-DAY04-NhungAnhChang3Chan-DataQuality/tree/main/capstone), không có trong repo này.

- Owner chương trình chất lượng dữ liệu (chức danh): Chủ tịch Hội đồng dữ liệu
- CDE trọng yếu và số quy tắc của mỗi CDE: Tổng 12 quy tắc (`DQ-R01`–`DQ-R12`) trong `capstone/chat-luong/quy-tac-cde.md` phủ 6 chiều chất lượng cho các CDE trọng yếu: `chuyen_di.gia_cuoc_vnd` (2 quy tắc: `DQ-R01`, `DQ-R02`), `chuyen_di.trang_thai` (2 quy tắc: `DQ-R03`, `DQ-R04`), `chuyen_di.tai_xe_id` (2 quy tắc: `DQ-R05`, `DQ-R06`), `chuyen_di.kenh` (1 quy tắc: `DQ-R07`), `thanh_toan.so_tien` (2 quy tắc: `DQ-R08`, `DQ-R09`), `thanh_toan.don_vi` (1 quy tắc: `DQ-R10`), `chuyen_di.ghi_nhan_luc` (1 quy tắc: `DQ-R11`) và `chuyen_di.chuyen_id` (1 quy tắc: `DQ-R12`).
- Mức sự cố 1/2/3 và SLA khoanh vùng: Định nghĩa khớp 1-1 trong `capstone/chat-luong/sla.csv` — Mức 1 (nghiêm trọng: sai đơn vị `nghin_VND`, sai `so_tien <= 0`, thiếu `gia_cuoc_vnd`, giá trị `trang_thai`/`kenh` ngoài danh sách): SLA khoanh vùng 2 giờ; Mức 2 (trung bình: cước âm/quá nhỏ, lệch đối chiếu hai bảng, thiếu/trùng mã tài xế `-B`, trùng `chuyen_id`): SLA khoanh vùng 8 giờ; Mức 3 (nhẹ: trễ nhịp ghi nhận `ghi_nhan_luc > 2 giờ` hoặc lỗi cục bộ không chặn ngày): SLA khoanh vùng 24 giờ.
- Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao: Các quy tắc liên quan trực tiếp tới thiếu/sai số tiền hoặc sai danh mục phân nhóm báo cáo doanh thu (`DQ-R01` thiếu `gia_cuoc_vnd`, `DQ-R03` `trang_thai` sai miền, `DQ-R07` `kenh` sai miền, `DQ-R08` `so_tien <= 0` hoặc quá nhỏ, `DQ-R10` `don_vi != 'VND'`) đặt mức **chặn** vì thà báo cáo ra trễ còn hơn đưa số sai 1.000 lần hoặc tách nhóm sai lên dashboard của Giám đốc Kinh doanh; các lỗi ở từng dòng cần đối chiếu (`DQ-R02` cước âm/quá nhỏ ở `chuyen_di`, `DQ-R04` mâu thuẫn thời gian/hủy có thanh toán, `DQ-R05` thiếu `tai_xe_id`, `DQ-R09` lệch `so_tien` vs `gia_cuoc_vnd`, `DQ-R12` trùng `chuyen_id`) dùng **cách ly** để cô lập bản ghi vi phạm mà vẫn cho dòng sạch chạy tiếp; còn các lỗi cục bộ không cần dừng lô ngày (`DQ-R06` `tai_xe_id` sai mẫu/hậu tố `-B`, `DQ-R11` trễ nhịp ghi nhận `> 2 giờ`) dùng **cảnh báo** để đội vận hành xử lý trong ca mà không tắt luật vì bị chặn giả hằng ngày.
- Lineage cột và thay đổi nguồn nguy hiểm nhất: Đã lập bản đồ đầy đủ tại [capstone/chat-luong/lineage-cot.md](https://github.com/double-n-021/K5-L3-Track5-DAY04-NhungAnhChang3Chan-DataQuality/blob/main/capstone/chat-luong/lineage-cot.md) gồm các cạnh `DIRECT` và `INDIRECT` (`FILTER`, `JOIN`, `GROUP_BY`, `CONDITIONAL`) tới cả `doanh_thu_theo_kenh` và `dac_trung_tai_xe`. Hai thay đổi nguồn nguy hiểm nhất là: (1) hệ thống thanh toán đổi `thanh_toan.so_tien` sang đơn vị `nghin_VND` mà giữ nguyên kiểu số nguyên (làm hụt doanh thu 1.000 lần nhưng vượt qua schema contract); (2) ứng dụng đổi chuỗi `chuyen_di.trang_thai` (ví dụ `'hoan thanh'`) làm chuyến biến mất âm thầm qua cạnh `FILTER` ở Bước 1 và sai lệch đặc trưng `gia_tb_vnd` qua cạnh `CONDITIONAL` ở Bước 4.
- Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị: Bên cung cấp (đội Ứng dụng chuyến đi và hệ thống Thanh toán) phải thông báo trước tối thiểu 14 ngày trước khi thay đổi kiểu dữ liệu, đơn vị tiền tệ hoặc danh sách giá trị hợp lệ; chi tiết 6 cột CDE và cơ chế chặn được quy định tại `capstone/chat-luong/hop-dong-chat-luong.md`.
- Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt): Tại CaseCo, chi phí **1** (phòng ngừa) là kiểm tra đơn vị `don_vi = 'VND'` và danh sách `trang_thai` ngay tại cổng nhận nguồn trước khi lưu CSV; chi phí **10** (sửa sớm) là cách ly dòng lỗi ở bước `stg_chuyen_di`/`stg_thanh_toan` và chạy lại pipeline trong ca 06:00 trước khi đẩy lên báo cáo; chi phí **100** (để lọt) là để dữ liệu `nghin_VND`, giá âm hoặc mã `TXxxxx-B` lọt lên dashboard của Giám đốc Kinh doanh và bảng `dac_trung_tai_xe` ngày thứ Hai, buộc Kế toán phải đối soát lại doanh thu nhiều tuần và bộ phận Vận hành phải xử lý khiếu nại, bù thưởng cho tài xế bị chấm điểm oan.
- Kết quả do trợ lý AI nháp được duyệt thế nào (skill caseco-dq-rule, caseco-dq-incident): Trợ lý AI dùng `caseco-dq-rule` và `caseco-dq-incident` chỉ được phép nháp thẻ quy tắc (đánh dấu ngưỡng là "đề xuất"), sinh truy vấn SQL `SELECT` kiểm thử, gom dữ kiện có dẫn nguồn (`D1`, `D2`...) và dừng hỏi khi thiếu dữ kiện; AI tuyệt đối không tự chốt ngưỡng, không tự gán Owner (đặc biệt cấm gán Data Engineering/IT), không bịa nguyên nhân gốc kiểu "nhân viên nhập sai" và không sửa CSV. Steward kiểm tra tính đúng của SQL/dữ kiện, Owner nghiệp vụ ký duyệt ngưỡng và hành động, rồi ghi rõ tên công cụ AI cùng phần chỉnh sửa vào dòng `Nguồn:` trước khi ban hành.
- Nhịp rà quy tắc và ngưỡng: Steward dữ liệu rà soát xu hướng vi phạm và hiệu chỉnh ngưỡng hằng tháng (hoặc ngay sau mỗi sự cố Mức 1/2 để tránh cảnh báo giả); Owner nghiệp vụ của từng CDE cùng Chủ tịch Hội đồng dữ liệu rà soát tổng thể bộ quy tắc, SLA và hợp đồng chất lượng hằng quý.

## Phân loại, truy cập và vòng đời

- **Bốn lớp và cách xử lý.** `CONG_KHAI` được lưu, truyền, chia sẻ và đưa vào công cụ AI theo phạm vi đã duyệt công bố. `NOI_BO` lưu trên hệ thống công ty, truyền qua kênh xác thực và chia sẻ theo nhu cầu công việc. Chỉ dùng công cụ AI nội bộ đã duyệt. `MAT` phải mã hóa khi lưu và truyền, giới hạn người nhận và che trường khi đủ cho mục đích. `HAN_CHE` phải mã hóa khi lưu và truyền, giới hạn quyền theo ticket và ca, ghi nhật ký và chia sẻ theo phê duyệt. Với `MAT` và `HAN_CHE`, tránh đưa dữ liệu gốc vào AI công cộng và chỉ dùng môi trường nội bộ đã được duyệt cho lớp tương ứng.
- **Phân loại pháp lý.** Catalog ghi `lop` nội bộ và `dlcn` theo Điều 3 hoặc khoản 1 Điều 4 [Nghị định 356/2025/NĐ-CP](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/01/356-nd.signed.pdf). Trường thuộc danh mục nhạy cảm áp dụng `HAN_CHE` trong Lab 5. Pháp chế đối chiếu dữ liệu quan trọng và cốt lõi ở cấp tập dữ liệu theo [Quyết định 20/2025/QĐ-TTg](https://vanban.chinhphu.vn/?classid=1&docid=214354&pageid=27160). Xem [CSV phân loại](../../ngay-05/phan-loai-truong.csv).
- **Duyệt trường mới.** Steward ghi mô tả, mục đích, khả năng liên kết, lớp đề xuất và căn cứ vào catalog. Owner nghiệp vụ của tập dữ liệu quyết định trong hai ngày làm việc kể từ khi đủ hồ sơ. Nếu căn cứ pháp lý chưa rõ, chuyển Pháp chế và giữ trường ở trạng thái chờ duyệt trước khi cấp quyền.
- **RBAC kết hợp ABAC.** Mặc định từ chối. Vai trò và lớp xác định quyền tối đa, sau đó kiểm tra mục đích và thuộc tính truy cập. Với `HAN_CHE`, bắt buộc `co_ticket` và `trong_ca`. Ứng dụng phải kiểm thêm ticket gắn đúng hồ sơ và hạn chế cột theo tác vụ. Xem [ma trận truy cập](../../ngay-05/ma-tran-truy-cap.csv).
- **Duyệt và rà quyền Hạn chế.** Người yêu cầu ghi mục đích, phạm vi và hết hạn trong ticket. Owner nghiệp vụ duyệt, custodian cấp và lưu nhật ký. Người yêu cầu không kiêm duyệt hay cấp. Quyền hết hiệu lực khi hết hạn ticket hoặc kết thúc nhiệm vụ. Owner rà quyền hằng quý và khi người dùng đổi vai trò hoặc rời nhóm.

- Kỹ thuật bảo vệ (ý 6): Công khai — kiểm soát quyền sửa và tính toàn vẹn, chỉ công bố bản được duyệt; Nội bộ — mã hóa khi lưu/truyền, xác thực và giới hạn chia sẻ; Mật — mã hóa khi lưu/truyền, quyền tối thiểu, che khi hiển thị và thay định danh khi phân tích; Hạn chế — mã hóa khi lưu/truyền, tách khóa, giới hạn truy cập theo mục đích và ghi nhật ký, chỉ mở dữ liệu thật cần thiết cho yêu cầu hỗ trợ được cấp quyền. Luồng phân tích nội bộ dùng token SDT khi cần nối, các định danh khác thay bằng nhãn theo [chính sách che](../../ngay-05/chinh-sach-che.json); xem giới hạn nhận diện tại [Chặng 1–2](../../ngay-05/lab-5.md). Token là giả danh, không tự hạ lớp dữ liệu; bản chat còn nội dung tự do không được coi là ẩn danh.
- Quản lý khóa (ý 7): Đề xuất giao Trưởng bộ phận An toàn thông tin chịu trách nhiệm quản lý khóa; custodian được chỉ định vận hành kho bí mật/KMS. Khóa token và khóa mã hóa tách biệt, lưu trong kho bí mật/KMS, không nằm trong repo, log hay dữ liệu xuất. Chỉ danh tính dịch vụ được cấp quyền mới lấy khóa token lúc chạy (qua `CASECO_KHOA_TOKEN`) hoặc dùng thao tác mã hóa/giải mã được cho phép; người nhận dữ liệu và nhà phân tích không được đọc khóa. Quyền quản trị khóa tách khỏi quyền nhận dữ liệu, cấp theo quyền tối thiểu và phê duyệt, ghi nhật ký truy cập, rà quyền định kỳ, luân chuyển có phiên bản và thu hồi khi lộ. Đổi khóa token phải có kế hoạch tái tạo các tập cần nối; không chia sẻ khóa để nối thủ công. Đây là thiết kế cần triển khai, không phải xác nhận đã có KMS trong lab.

Điền ở Ngày 5.

> Thay dòng "Điền ở Ngày 5." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Lịch lưu giữ, người ký lệnh xóa, cách lưu bằng chứng xóa, và ai được đặt hoặc gỡ lệnh giữ pháp lý: <link ngay-05/lich-luu-giu.csv>
> - Một câu hỏi về căn cứ pháp lý đã gửi Pháp chế và đang chờ trả lời: <...>

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.
