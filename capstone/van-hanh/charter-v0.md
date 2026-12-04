# Charter quản trị dữ liệu CaseCo · v0 · Nhóm …

> Charter này lớn dần qua 13 ngày. **Checkpoint 1 (Ngày 5)** chấm bốn mục: Vai trò (RACI Ngày 2), Glossary & catalog (Ngày 3), Lineage và chất lượng dữ liệu (Ngày 4), Phân loại, truy cập và vòng đời (Ngày 5). Chép ba mục đầu từ fork của các ngày trước. Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Điền ở Ngày 5: chép bảng RACI nhóm làm ở Ngày 2 vào đây (bắt buộc cho Checkpoint 1). Ngày 12 rà lại.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

Điền ở Ngày 4 (chép từ fork Ngày 4).

> Thay dòng "Điền ở Ngày 4." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Owner chương trình chất lượng dữ liệu (chức danh): <một chức danh, không phải đơn vị hay Data Engineering>
> - CDE trọng yếu và số quy tắc của mỗi CDE: <từ capstone/chat-luong/quy-tac-cde.md>
> - Mức sự cố 1/2/3 và SLA khoanh vùng: <từ capstone/chat-luong/sla.csv>
> - Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao: <...>
> - Lineage cột và thay đổi nguồn nguy hiểm nhất: <link capstone/chat-luong/lineage-cot.md>
> - Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị: <...>
> - Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt): <một ví dụ của CaseCo>
> - Kết quả do trợ lý AI nháp được duyệt thế nào (skill caseco-dq-rule, caseco-dq-incident): <...>
> - Nhịp rà quy tắc và ngưỡng: <...>

## Phân loại, truy cập và vòng đời

- **Bốn lớp và cách xử lý.** `CONG_KHAI` được lưu, truyền, chia sẻ và đưa vào công cụ AI theo phạm vi đã duyệt công bố. `NOI_BO` lưu trên hệ thống công ty, truyền qua kênh xác thực và chia sẻ theo nhu cầu công việc. Chỉ dùng công cụ AI nội bộ đã duyệt. `MAT` phải mã hóa khi lưu và truyền, giới hạn người nhận và che trường khi đủ cho mục đích. `HAN_CHE` phải mã hóa khi lưu và truyền, giới hạn quyền theo ticket và ca, ghi nhật ký và chia sẻ theo phê duyệt. Với `MAT` và `HAN_CHE`, tránh đưa dữ liệu gốc vào AI công cộng và chỉ dùng môi trường nội bộ đã được duyệt cho lớp tương ứng.
- **Phân loại pháp lý.** Catalog ghi `lop` nội bộ và `dlcn` theo Điều 3 hoặc khoản 1 Điều 4 [Nghị định 356/2025/NĐ-CP](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/01/356-nd.signed.pdf). Trường thuộc danh mục nhạy cảm áp dụng `HAN_CHE` trong Lab 5. Pháp chế đối chiếu dữ liệu quan trọng và cốt lõi ở cấp tập dữ liệu theo [Quyết định 20/2025/QĐ-TTg](https://vanban.chinhphu.vn/?classid=1&docid=214354&pageid=27160). Xem [CSV phân loại](../../ngay-05/phan-loai-truong.csv).
- **Duyệt trường mới.** Steward ghi mô tả, mục đích, khả năng liên kết, lớp đề xuất và căn cứ vào catalog. Owner nghiệp vụ của tập dữ liệu quyết định trong hai ngày làm việc kể từ khi đủ hồ sơ. Nếu căn cứ pháp lý chưa rõ, chuyển Pháp chế và giữ trường ở trạng thái chờ duyệt trước khi cấp quyền.
- **RBAC kết hợp ABAC.** Mặc định từ chối. Vai trò và lớp xác định quyền tối đa, sau đó kiểm tra mục đích và thuộc tính truy cập. Với `HAN_CHE`, bắt buộc `co_ticket` và `trong_ca`. Ứng dụng phải kiểm thêm ticket gắn đúng hồ sơ và hạn chế cột theo tác vụ. Xem [ma trận truy cập](../../ngay-05/ma-tran-truy-cap.csv).
- **Duyệt và rà quyền Hạn chế.** Người yêu cầu ghi mục đích, phạm vi và hết hạn trong ticket. Owner nghiệp vụ duyệt, custodian cấp và lưu nhật ký. Người yêu cầu không kiêm duyệt hay cấp. Quyền hết hiệu lực khi hết hạn ticket hoặc kết thúc nhiệm vụ. Owner rà quyền hằng quý và khi người dùng đổi vai trò hoặc rời nhóm.

Điền ở Ngày 5.

> Thay dòng "Điền ở Ngày 5." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Kỹ thuật bảo vệ cho từng lớp khi lưu, khi hiển thị, khi đưa sang phân tích: <...>
> - Khóa token và khóa mã hóa do ai giữ, ở đâu: <...>
> - Lịch lưu giữ, người ký lệnh xóa, cách lưu bằng chứng xóa, và ai được đặt hoặc gỡ lệnh giữ pháp lý: <link ngay-05/lich-luu-giu.csv>
> - Một câu hỏi về căn cứ pháp lý đã gửi Pháp chế và đang chờ trả lời: <...>

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.
