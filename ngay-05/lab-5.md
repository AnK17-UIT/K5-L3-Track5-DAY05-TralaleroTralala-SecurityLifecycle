# Lab 5 · Ai được xem, ở dạng nào, trong bao lâu · Nhóm …

> Điền trong giờ. Mỗi ô "…" phải được thay bằng nội dung thật trước khi chạy `python3 -m labkit`.
> Ghi đúng kết quả máy in ra; không chạy lại cho tới khi đẹp.

## Chặng 1 · Nhận diện dữ liệu cá nhân trong chat (tập dev)

| Lần chạy | Bộ nhận diện đã có | Precision | Recall | F1 | Báo nhầm đáng chú ý nhất |
|---|---|---:|---:|---:|---|
| Khởi đầu | EMAIL, SDT đơn giản | … | … | … | … |
| Sau khi sửa | … | … | … | … | … |

- Bộ nhận diện nào khó nhất, vì sao: …
- Một báo nhầm nhóm cố ý chấp nhận (và vì sao chấp nhận được): …
- Nguồn của các mẫu regex (`Nhóm` hoặc tên công cụ AI và phần nhóm sửa): …

## Chặng 2 · Che theo người nhận

| Loại | Toán tử trong `chinh-sach-che.json` | Người nhận bản đã che | Vì sao chọn toán tử này |
|---|---|---|---|
| SDT | … | … | … |
| CCCD | … | … | … |
| STK | … | … | … |
| THE | … | … | … |
| HO_TEN | … | … | … |

- Nhà khoa học dữ liệu cần nối chat với chuyến theo khách mà không thấy số điện thoại. Toán tử nào làm được, và vì sao `thay` không làm được: …
- Ai giữ khóa `CASECO_KHOA_TOKEN` (không phải người nhận dữ liệu), và nhân viên tổng đài được thấy số thật trong trường hợp nào: …
- Bản `ket-qua/chat_kiem_da_che.csv` có được dán vào trợ lý AI công cộng không? Trả lời theo lớp dữ liệu của bản đã che: …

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

| Việc | Tổng số dòng (từ `kiem_luu_giu.py`) |
|---|---:|
| XOA | … |
| AN_DANH | … |
| LUU_TRU_LANH | … |
| GIỮ PHÁP LÝ | … |

- Ba tập có sàn luật vận tải (`chuyen_di`, `du_lieu_gsht`, `hinh_anh_lai_xe`): văn bản, điều, số tháng tối thiểu; và vì sao `diem_gps_tho` không theo sàn GSHT: …
- Tập dữ liệu nhóm chưa chắc căn cứ pháp lý, và câu hỏi gửi Pháp chế: …
- Vì sao dữ liệu đang giữ pháp lý không được xóa dù đã hết hạn, và ai được gỡ lệnh giữ: …
- Ai ký lệnh xóa, và bằng chứng xóa lưu ở đâu: …

**Kết luận:** …
