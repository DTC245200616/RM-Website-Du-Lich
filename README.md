# Quản lý yêu cầu · Website du lịch

**Phiên bản 0.1 · Dự thảo**  
Dự án quản lý các yêu cầu của website tìm tour và đặt chỗ. Khách chọn chuyến, xem giá và gửi đơn. Nhân viên xác nhận hoặc từ chối từng đơn, đồng thời theo dõi số chỗ còn lại.

[**Bảng yêu cầu và báo cáo**](docs/bang.md) · [Đặc tả](docs/dac-ta.md) · [Ma trận truy vết](docs/truy-vet.md) · [Ca kiểm thử](docs/kiem-thu.md)

| Mốc | Kết quả dự kiến | Yêu cầu | Ca kiểm thử |
|---|---|---:|---:|
| M1 · Khám phá tour | Khách tìm đúng tour đã công bố, xem ngày đi, giá và chỗ trống | 5 | 10 |
| M2 · Đặt và tra cứu đơn | Khách đăng nhập, xem tổng tiền, giữ chỗ và tra cứu đơn của mình | 7 | 14 |
| M3 · Vận hành sau đặt chỗ | Nhân viên xử lý đơn, khách nhận thông báo và có thể hủy đúng hạn | 4 | 8 |
| **Tổng** | **12 yêu cầu chức năng và 4 yêu cầu phi chức năng** | **16** | **32** |

## Theo dõi một yêu cầu từ đầu đến cuối

Nếu đợt đi chỉ còn một chỗ mà hai khách đặt cùng lúc, hệ thống cần ngăn việc bán vượt sức chứa. Có thể lần theo các liên kết sau để xem cách kiểm tra.

1. [BR-02 và quy tắc giữ chỗ](docs/pham-vi.md) xác định số chỗ khả dụng.
2. [FR-07](docs/dac-ta.md#fr-07) quy định thời điểm giữ chỗ. [NFR-03](docs/dac-ta.md#nfr-03) áp dụng quy tắc đó khi hai yêu cầu đến đồng thời.
3. [TC-NFR-03-01](docs/kiem-thu.md#tc-nfr-03-01) kiểm tra tình huống chỉ còn một chỗ. [TC-NFR-03-02](docs/kiem-thu.md#tc-nfr-03-02) kiểm tra tình huống không được nhận một phần đơn.
4. [Ma trận truy vết](docs/truy-vet.md) cho biết những ca nào cần xem xét lại khi sửa yêu cầu.

## Vận hành trên GitHub

- **Issues** lưu từng yêu cầu, các tiêu chí chấp nhận và trao đổi. Tìm theo mã, chẳng hạn `FR-07 in:title`. Dùng nhãn để lọc theo loại, nhóm, ưu tiên hoặc trạng thái.
- **Milestones** nhóm Issues theo ba mốc M1, M2, M3. Các mốc chưa có ngày chốt.
- **Actions → Quan ly yeu cau → Run workflow** có ba lựa chọn. `seed` tạo các mục còn thiếu trên nhánh mặc định, `report` tổng hợp trạng thái từ Issues, `check` đối chiếu dữ liệu và tài liệu.
- [Quy trình quản lý](docs/quy-trinh.md) hướng dẫn chuyển trạng thái, duyệt yêu cầu, tiếp nhận thay đổi và báo cáo. [CR-01](docs/quy-trinh.md#cr-01) minh họa cách phân tích đề xuất đổi hạn hủy.

Dữ liệu khởi tạo minh họa quá trình phân tích yêu cầu. Chưa có phê duyệt thực tế hoặc kết quả kiểm thử website. Các quy tắc nghiệp vụ là giả định của dự án và được ghi trong [phạm vi](docs/pham-vi.md).
