# Đặc tả yêu cầu

[Tổng quan](../README.md) · [Ma trận truy vết](truy-vet.md) · [Điều kiện áp dụng](pham-vi.md)

Mỗi AC được đọc cùng với dữ liệu và thao tác của ca kiểm thử liên kết. Các trạng thái mô tả mức độ hoàn thiện của tài liệu mẫu.

## FR-01

**Tra cứu tour theo điểm đến**

Với vai trò **khách du lịch**, tôi muốn tìm tour theo tên địa danh, kể cả khi gõ không dấu để tìm nhanh hành trình phù hợp.

**Nguồn** BR-01 · Tìm đúng tour  
**Nhóm** E1 · Tra cứu và công bố tour  
**Ưu tiên** Must  
**Mốc** M1 · Khám phá tour  
**Phụ thuộc** Không

**Trạng thái đặc tả** Sẵn sàng rà soát

### Tiêu chí nghiệm thu

- **AC1** · Chỉ tour đã công bố ở Đà Nẵng xuất hiện. ([TC-FR-01-01](kiem-thu.md#tc-fr-01-01))
- **AC2** · Trang báo chưa có kết quả và cho phép xóa điều kiện tìm. ([TC-FR-01-02](kiem-thu.md#tc-fr-01-02))

## FR-02

**Lọc theo ngày và khoảng giá**

Với vai trò **khách du lịch**, tôi muốn kết hợp bộ lọc thời gian và giá mỗi người để chọn được chuyến trong ngân sách.

**Nguồn** BR-01 · Tìm đúng tour  
**Nhóm** E1 · Tra cứu và công bố tour  
**Ưu tiên** Should  
**Mốc** M1 · Khám phá tour  
**Phụ thuộc** FR-01

**Trạng thái đặc tả** Đang phân tích

### Tiêu chí nghiệm thu

- **AC1** · Chỉ chuyến 2.000.000 đồng ngày 12/06 xuất hiện. Hai đầu khoảng giá đều được tính. ([TC-FR-02-01](kiem-thu.md#tc-fr-02-01))
- **AC2** · Trang báo giá tối đa phải từ 3.000.000 đồng trở lên và giữ các giá trị để sửa. ([TC-FR-02-02](kiem-thu.md#tc-fr-02-02))

## FR-03

**Xem chi tiết lịch trình và chỗ trống**

Với vai trò **khách du lịch**, tôi muốn xem lịch trình, chi phí và số chỗ theo đợt khởi hành để quyết định trước khi đặt chỗ.

**Nguồn** BR-01 · Tìm đúng tour  
**Nhóm** E1 · Tra cứu và công bố tour  
**Ưu tiên** Must  
**Mốc** M1 · Khám phá tour  
**Phụ thuộc** Không

**Trạng thái đặc tả** Sẵn sàng rà soát

### Tiêu chí nghiệm thu

- **AC1** · Trang hiện lịch trình hai ngày, dịch vụ bao gồm, ngày đi, đơn giá, 4 chỗ còn lại và nút đặt chỗ. ([TC-FR-03-01](kiem-thu.md#tc-fr-03-01))
- **AC2** · Trang hiện “Hết chỗ” và vô hiệu hóa nút đặt cho đợt B. ([TC-FR-03-02](kiem-thu.md#tc-fr-03-02))

## FR-04

**Công bố tour và đợt khởi hành**

Với vai trò **nhân viên điều hành**, tôi muốn công bố tour đã có đủ dữ liệu để tránh hiển thị thông tin thiếu cho khách.

**Nguồn** BR-01 · Tìm đúng tour  
**Nhóm** E1 · Tra cứu và công bố tour  
**Ưu tiên** Must  
**Mốc** M1 · Khám phá tour  
**Phụ thuộc** Không

**Trạng thái đặc tả** Sẵn sàng rà soát

### Tiêu chí nghiệm thu

- **AC1** · Tour hiển thị công khai với đợt khởi hành còn 20 chỗ. ([TC-FR-04-01](kiem-thu.md#tc-fr-04-01))
- **AC2** · Hệ thống báo sức chứa phải là số nguyên dương và giữ tour ở bản nháp. ([TC-FR-04-02](kiem-thu.md#tc-fr-04-02))

## FR-05

**Đăng nhập để quản lý đơn**

Với vai trò **khách có tài khoản**, tôi muốn đăng nhập trước khi gửi đơn để theo dõi các đơn gắn với tài khoản của mình.

**Nguồn** BR-02 · Đặt đúng giá và số chỗ  
**Nhóm** E2 · Đặt chỗ  
**Ưu tiên** Must  
**Mốc** M2 · Đặt và tra cứu đơn  
**Phụ thuộc** Không

**Trạng thái đặc tả** Sẵn sàng rà soát

### Tiêu chí nghiệm thu

- **AC1** · Khách trở lại biểu mẫu của đợt đã chọn trong phiên đã đăng nhập. ([TC-FR-05-01](kiem-thu.md#tc-fr-05-01))
- **AC2** · Hệ thống yêu cầu đăng nhập, không tạo đơn và không giữ chỗ. ([TC-FR-05-02](kiem-thu.md#tc-fr-05-02))

## FR-06

**Tính tiền trước khi gửi đơn**

Với vai trò **khách đã đăng nhập**, tôi muốn xem tổng chi phí theo số người để kiểm tra khoản phải trả trước khi xác nhận.

**Nguồn** BR-02 · Đặt đúng giá và số chỗ  
**Nhóm** E2 · Đặt chỗ  
**Ưu tiên** Must  
**Mốc** M2 · Đặt và tra cứu đơn  
**Phụ thuộc** FR-03, FR-05

**Trạng thái đặc tả** Sẵn sàng rà soát

### Tiêu chí nghiệm thu

- **AC1** · Biểu mẫu hiện đơn giá, số người và tổng 3.750.000 đồng trước khi gửi, số chỗ vẫn là 4. ([TC-FR-06-01](kiem-thu.md#tc-fr-06-01))
- **AC2** · Mỗi giá trị đều bị từ chối và biểu mẫu yêu cầu nhập số nguyên từ 1 đến 4. ([TC-FR-06-02](kiem-thu.md#tc-fr-06-02))

## FR-07

**Tạo đơn và giữ chỗ**

Với vai trò **khách đã đăng nhập**, tôi muốn nhận một mã đơn duy nhất khi gửi thông tin hợp lệ để có căn cứ tra cứu và được giữ chỗ.

**Nguồn** BR-02 · Đặt đúng giá và số chỗ  
**Nhóm** E2 · Đặt chỗ  
**Ưu tiên** Must  
**Mốc** M2 · Đặt và tra cứu đơn  
**Phụ thuộc** FR-06

**Trạng thái đặc tả** Đang phân tích

### Tiêu chí nghiệm thu

- **AC1** · Chỉ có một đơn Chờ xác nhận với cùng mã cho cả hai lần, lưu giá lúc đặt và đợt đi còn 3 chỗ. ([TC-FR-07-01](kiem-thu.md#tc-fr-07-01))
- **AC2** · Hệ thống báo chỉ còn 1 chỗ, không tạo đơn và không thay đổi số chỗ. ([TC-FR-07-02](kiem-thu.md#tc-fr-07-02))

## FR-08

**Tra cứu lịch sử đặt tour**

Với vai trò **khách đã đăng nhập**, tôi muốn xem các đơn của mình từ mới đến cũ để theo dõi tình trạng từng chuyến.

**Nguồn** BR-02 · Đặt đúng giá và số chỗ  
**Nhóm** E2 · Đặt chỗ  
**Ưu tiên** Must  
**Mốc** M2 · Đặt và tra cứu đơn  
**Phụ thuộc** FR-07

**Trạng thái đặc tả** Đang phân tích

### Tiêu chí nghiệm thu

- **AC1** · Đơn mới đứng đầu. Trang chi tiết hiện mã, ngày đi, số người, tổng tiền khi đặt và trạng thái hiện tại. ([TC-FR-08-01](kiem-thu.md#tc-fr-08-01))
- **AC2** · Trang hiện “Bạn chưa có đơn” và đường dẫn đến danh sách tour. ([TC-FR-08-02](kiem-thu.md#tc-fr-08-02))

## FR-09

**Xác nhận hoặc từ chối đơn**

Với vai trò **nhân viên điều hành**, tôi muốn xử lý đơn đang chờ và ghi lại lý do khi từ chối để phản hồi cho khách và quản lý chỗ chính xác.

**Nguồn** BR-03 · Xử lý và đối soát đơn  
**Nhóm** E3 · Điều hành đơn  
**Ưu tiên** Must  
**Mốc** M3 · Vận hành sau đặt chỗ  
**Phụ thuộc** FR-07

**Trạng thái đặc tả** Đang phân tích

### Tiêu chí nghiệm thu

- **AC1** · Đơn chuyển thành Đã xác nhận, ghi người xử lý và thời điểm, số chỗ còn lại vẫn là 3. ([TC-FR-09-01](kiem-thu.md#tc-fr-09-01))
- **AC2** · Đơn ghi lý do và chuyển thành Đã từ chối. Số chỗ tăng lên 5 đúng một lần. ([TC-FR-09-02](kiem-thu.md#tc-fr-09-02))

## FR-10

**Hủy đơn trước hạn**

Với vai trò **khách đã đăng nhập**, tôi muốn hủy đơn của mình trước giờ khởi hành ít nhất 48 giờ để chủ động thay đổi lịch trình.

**Nguồn** BR-03 · Xử lý và đối soát đơn  
**Nhóm** E3 · Điều hành đơn  
**Ưu tiên** Should  
**Mốc** M3 · Vận hành sau đặt chỗ  
**Phụ thuộc** FR-08, FR-09

**Trạng thái đặc tả** Đang phân tích

### Tiêu chí nghiệm thu

- **AC1** · Đơn chuyển thành Đã hủy, ghi thời điểm và trả lại 2 chỗ đúng một lần. ([TC-FR-10-01](kiem-thu.md#tc-fr-10-01))
- **AC2** · Hệ thống giải thích hạn 48 giờ, giữ nguyên trạng thái và số chỗ. ([TC-FR-10-02](kiem-thu.md#tc-fr-10-02))

## FR-11

**Gửi thông báo khi đơn thay đổi**

Với vai trò **khách đã đăng nhập**, tôi muốn nhận email báo kết quả xử lý đơn để biết thay đổi mà không cần mở lại website.

**Nguồn** BR-03 · Xử lý và đối soát đơn  
**Nhóm** E3 · Điều hành đơn  
**Ưu tiên** Should  
**Mốc** M3 · Vận hành sau đặt chỗ  
**Phụ thuộc** FR-09, FR-10

**Trạng thái đặc tả** Backlog

### Tiêu chí nghiệm thu

- **AC1** · Có một email nêu mã đơn, trạng thái mới, ngày đi và liên kết đến chi tiết đơn. ([TC-FR-11-01](kiem-thu.md#tc-fr-11-01))
- **AC2** · Đơn vẫn ở trạng thái Đã hủy và thư được đánh dấu chờ gửi lại. ([TC-FR-11-02](kiem-thu.md#tc-fr-11-02))

## FR-12

**Xem báo cáo số chỗ theo đợt**

Với vai trò **nhân viên điều hành**, tôi muốn đối chiếu số chỗ chờ xác nhận, đã xác nhận và còn trống để phát hiện sai lệch trước ngày đi.

**Nguồn** BR-03 · Xử lý và đối soát đơn  
**Nhóm** E3 · Điều hành đơn  
**Ưu tiên** Could  
**Mốc** M3 · Vận hành sau đặt chỗ  
**Phụ thuộc** FR-09, FR-10

**Trạng thái đặc tả** Backlog

### Tiêu chí nghiệm thu

- **AC1** · Báo cáo ghi sức chứa 20, chờ 3, đã xác nhận 12 và còn trống 5. Chỗ đã hủy không bị trừ. ([TC-FR-12-01](kiem-thu.md#tc-fr-12-01))
- **AC2** · Báo cáo ghi chờ 0, đã xác nhận 0 và còn trống 16. ([TC-FR-12-02](kiem-thu.md#tc-fr-12-02))

## NFR-01

**Thời gian phản hồi khi tìm tour**

Với vai trò **khách du lịch**, tôi muốn nhận kết quả tìm kiếm trong thời gian ngắn để so sánh các điểm đến liên tục.

**Nguồn** BR-01 · Tìm đúng tour  
**Nhóm** E4 · Chất lượng  
**Ưu tiên** Should  
**Mốc** M1 · Khám phá tour  
**Phụ thuộc** FR-01

**Trạng thái đặc tả** Đang phân tích

### Tiêu chí nghiệm thu

- **AC1** · Ít nhất 950 trong 1.000 lượt trả kết quả trong tối đa 2 giây. ([TC-NFR-01-01](kiem-thu.md#tc-nfr-01-01))
- **AC2** · Có tối đa 10 lượt lỗi hoặc quá hạn 10 giây. ([TC-NFR-01-02](kiem-thu.md#tc-nfr-01-02))

## NFR-02

**Giới hạn quyền xem và xử lý đơn**

Với vai trò **chủ đơn**, tôi muốn chỉ cho phép đúng người xem thông tin đặt tour và thực hiện nghiệp vụ để giữ riêng tư cho người đi tour.

**Nguồn** BR-04 · Quyền riêng tư và khả năng sử dụng  
**Nhóm** E4 · Chất lượng  
**Ưu tiên** Must  
**Mốc** M2 · Đặt và tra cứu đơn  
**Phụ thuộc** FR-05, FR-08

**Trạng thái đặc tả** Sẵn sàng rà soát

### Tiêu chí nghiệm thu

- **AC1** · Mỗi khách chỉ xem được đơn của mình. Màn hình từ chối truy cập không hiển thị tên, số điện thoại hoặc chi tiết đơn của người khác. ([TC-NFR-02-01](kiem-thu.md#tc-nfr-02-01))
- **AC2** · Chỉ nhân viên điều hành có quyền xác nhận hoặc từ chối. Quyền khách không làm thay đổi trạng thái qua hai thao tác này. ([TC-NFR-02-02](kiem-thu.md#tc-nfr-02-02))

## NFR-03

**Toàn vẹn số chỗ khi đặt đồng thời**

Với vai trò **nhân viên điều hành**, tôi muốn duy trì tổng số chỗ hợp lệ khi nhiều người cùng đặt để tránh bán vượt sức chứa.

**Nguồn** BR-02 · Đặt đúng giá và số chỗ  
**Nhóm** E4 · Chất lượng  
**Ưu tiên** Must  
**Mốc** M2 · Đặt và tra cứu đơn  
**Phụ thuộc** FR-07

**Trạng thái đặc tả** Đang phân tích

### Tiêu chí nghiệm thu

- **AC1** · Đúng một đơn được tạo, người còn lại nhận thông báo hết chỗ, số chỗ còn lại bằng 0. ([TC-NFR-03-01](kiem-thu.md#tc-nfr-03-01))
- **AC2** · Một đơn 2 người được tạo, một đơn bị từ chối và còn 1 chỗ. Không có đơn nhận một phần. ([TC-NFR-03-02](kiem-thu.md#tc-nfr-03-02))

## NFR-04

**Sử dụng trên màn hình nhỏ**

Với vai trò **khách dùng điện thoại**, tôi muốn đọc và thao tác được trên màn hình hẹp để hoàn thành đặt tour bằng thiết bị cá nhân.

**Nguồn** BR-04 · Quyền riêng tư và khả năng sử dụng  
**Nhóm** E4 · Chất lượng  
**Ưu tiên** Should  
**Mốc** M2 · Đặt và tra cứu đơn  
**Phụ thuộc** FR-03, FR-06

**Trạng thái đặc tả** Backlog

### Tiêu chí nghiệm thu

- **AC1** · Không trang nào phải cuộn ngang. Ngày đi, giá, số người và nút chính không bị che hoặc cắt chữ. ([TC-NFR-04-01](kiem-thu.md#tc-nfr-04-01))
- **AC2** · Thông báo xuất hiện ngay cạnh trường nhập, biến mất khi sửa đúng và tổng tiền đọc được mà không cần phóng to. ([TC-NFR-04-02](kiem-thu.md#tc-nfr-04-02))
