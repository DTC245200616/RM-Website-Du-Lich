# Kế hoạch kiểm thử chấp nhận

[Tổng quan](../README.md) · [Ma trận truy vết](truy-vet.md)

Mọi ca bên dưới là kịch bản dự kiến cho website. Chưa có kết quả chạy trên sản phẩm. Dùng dữ liệu giả lập, khôi phục dữ liệu ban đầu giữa các ca và lưu kết quả thực tế theo [quy trình](quy-trinh.md).

## TC-FR-01-01

[FR-01](dac-ta.md#fr-01) · AC1 · Tra cứu tour theo điểm đến

- **Cho trước** Có tour Đà Nẵng đã công bố và một tour Đà Nẵng còn ở bản nháp
- **Thao tác** Nhập “da nang” rồi bấm Tìm
- **Kết quả mong đợi** Chỉ tour đã công bố ở Đà Nẵng xuất hiện.

## TC-FR-01-02

[FR-01](dac-ta.md#fr-01) · AC2 · Tra cứu tour theo điểm đến

- **Cho trước** Không có tour nào đến Phú Yên
- **Thao tác** Tìm “Phú Yên”
- **Kết quả mong đợi** Trang báo chưa có kết quả và cho phép xóa điều kiện tìm.

## TC-FR-02-01

[FR-02](dac-ta.md#fr-02) · AC1 · Lọc theo ngày và khoảng giá

- **Cho trước** Có hai chuyến ngày 12/06/2027, giá 2.000.000 và 2.500.000 đồng mỗi người, cùng một chuyến ngày 13/06/2027 giá 2.000.000 đồng
- **Thao tác** Chọn ngày 12/06/2027, khoảng 1.000.000 đến 2.000.000 đồng
- **Kết quả mong đợi** Chỉ chuyến 2.000.000 đồng ngày 12/06 xuất hiện. Hai đầu khoảng giá đều được tính.

## TC-FR-02-02

[FR-02](dac-ta.md#fr-02) · AC2 · Lọc theo ngày và khoảng giá

- **Cho trước** Giá tối thiểu đang là 3.000.000 đồng
- **Thao tác** Nhập giá tối đa 2.000.000 đồng và bấm Lọc
- **Kết quả mong đợi** Trang báo giá tối đa phải từ 3.000.000 đồng trở lên và giữ các giá trị để sửa.

## TC-FR-03-01

[FR-03](dac-ta.md#fr-03) · AC1 · Xem chi tiết lịch trình và chỗ trống

- **Cho trước** Tour Hạ Long 2 ngày có đợt A còn 4 chỗ, giá 1.500.000 đồng mỗi người
- **Thao tác** Mở chi tiết và chọn đợt A
- **Kết quả mong đợi** Trang hiện lịch trình hai ngày, dịch vụ bao gồm, ngày đi, đơn giá, 4 chỗ còn lại và nút đặt chỗ.

## TC-FR-03-02

[FR-03](dac-ta.md#fr-03) · AC2 · Xem chi tiết lịch trình và chỗ trống

- **Cho trước** Đợt B của cùng tour đã hết chỗ
- **Thao tác** Chuyển từ đợt A sang B
- **Kết quả mong đợi** Trang hiện “Hết chỗ” và vô hiệu hóa nút đặt cho đợt B.

## TC-FR-04-01

[FR-04](dac-ta.md#fr-04) · AC1 · Công bố tour và đợt khởi hành

- **Cho trước** Nhân viên đã nhập tên, điểm đến, lịch trình, dịch vụ, ngày đi trong tương lai, giá 1.500.000 đồng và sức chứa 20
- **Thao tác** Chọn Công bố
- **Kết quả mong đợi** Tour hiển thị công khai với đợt khởi hành còn 20 chỗ.

## TC-FR-04-02

[FR-04](dac-ta.md#fr-04) · AC2 · Công bố tour và đợt khởi hành

- **Cho trước** Một bản nháp có sức chứa 0, các trường khác hợp lệ
- **Thao tác** Chọn Công bố
- **Kết quả mong đợi** Hệ thống báo sức chứa phải là số nguyên dương và giữ tour ở bản nháp.

## TC-FR-05-01

[FR-05](dac-ta.md#fr-05) · AC1 · Đăng nhập để quản lý đơn

- **Cho trước** Khách có tài khoản thử nghiệm hợp lệ và vừa chọn một đợt khởi hành
- **Thao tác** Đăng nhập đúng từ trang đặt tour
- **Kết quả mong đợi** Khách trở lại biểu mẫu của đợt đã chọn trong phiên đã đăng nhập.

## TC-FR-05-02

[FR-05](dac-ta.md#fr-05) · AC2 · Đăng nhập để quản lý đơn

- **Cho trước** Khách chưa đăng nhập
- **Thao tác** Gửi biểu mẫu đặt tour mà chưa hoàn thành đăng nhập
- **Kết quả mong đợi** Hệ thống yêu cầu đăng nhập, không tạo đơn và không giữ chỗ.

## TC-FR-06-01

[FR-06](dac-ta.md#fr-06) · AC1 · Tính tiền trước khi gửi đơn

- **Cho trước** Đơn giá 1.250.000 đồng, đợt đi còn 4 chỗ
- **Thao tác** Nhập 3 người
- **Kết quả mong đợi** Biểu mẫu hiện đơn giá, số người và tổng 3.750.000 đồng trước khi gửi, số chỗ vẫn là 4.

## TC-FR-06-02

[FR-06](dac-ta.md#fr-06) · AC2 · Tính tiền trước khi gửi đơn

- **Cho trước** Đợt đi còn 4 chỗ
- **Thao tác** Nhập 0, 1,5 hoặc 5 người, mỗi lần một giá trị
- **Kết quả mong đợi** Mỗi giá trị đều bị từ chối và biểu mẫu yêu cầu nhập số nguyên từ 1 đến 4.

## TC-FR-07-01

[FR-07](dac-ta.md#fr-07) · AC1 · Tạo đơn và giữ chỗ

- **Cho trước** Đợt đi còn 5 chỗ, khách nhập họ tên, số điện thoại hợp lệ và chọn 2 người
- **Thao tác** Gửi đơn rồi gửi lại cùng yêu cầu do mất kết nối
- **Kết quả mong đợi** Chỉ có một đơn Chờ xác nhận với cùng mã cho cả hai lần, lưu giá lúc đặt và đợt đi còn 3 chỗ.

## TC-FR-07-02

[FR-07](dac-ta.md#fr-07) · AC2 · Tạo đơn và giữ chỗ

- **Cho trước** Còn 1 chỗ khi khách gửi đơn 2 người, dù biểu mẫu trước đó hiển thị còn 2
- **Thao tác** Gửi đơn
- **Kết quả mong đợi** Hệ thống báo chỉ còn 1 chỗ, không tạo đơn và không thay đổi số chỗ.

## TC-FR-08-01

[FR-08](dac-ta.md#fr-08) · AC1 · Tra cứu lịch sử đặt tour

- **Cho trước** Khách có hai đơn được tạo ở hai thời điểm khác nhau
- **Thao tác** Mở Đơn của tôi và chọn đơn mới nhất
- **Kết quả mong đợi** Đơn mới đứng đầu. Trang chi tiết hiện mã, ngày đi, số người, tổng tiền khi đặt và trạng thái hiện tại.

## TC-FR-08-02

[FR-08](dac-ta.md#fr-08) · AC2 · Tra cứu lịch sử đặt tour

- **Cho trước** Tài khoản chưa từng đặt tour
- **Thao tác** Mở Đơn của tôi
- **Kết quả mong đợi** Trang hiện “Bạn chưa có đơn” và đường dẫn đến danh sách tour.

## TC-FR-09-01

[FR-09](dac-ta.md#fr-09) · AC1 · Xác nhận hoặc từ chối đơn

- **Cho trước** Một đơn Chờ xác nhận đã giữ 2 chỗ, đợt đi còn 3 chỗ
- **Thao tác** Nhân viên xác nhận đơn
- **Kết quả mong đợi** Đơn chuyển thành Đã xác nhận, ghi người xử lý và thời điểm, số chỗ còn lại vẫn là 3.

## TC-FR-09-02

[FR-09](dac-ta.md#fr-09) · AC2 · Xác nhận hoặc từ chối đơn

- **Cho trước** Một đơn khác đang giữ 2 chỗ, đợt đi còn 3 chỗ
- **Thao tác** Từ chối với lý do “Đợt đi tạm dừng”, sau đó thử từ chối lại
- **Kết quả mong đợi** Đơn ghi lý do và chuyển thành Đã từ chối. Số chỗ tăng lên 5 đúng một lần.

## TC-FR-10-01

[FR-10](dac-ta.md#fr-10) · AC1 · Hủy đơn trước hạn

- **Cho trước** Đơn Đã xác nhận của khách giữ 2 chỗ và còn đúng 48 giờ trước khi đi
- **Thao tác** Khách xác nhận hủy đơn
- **Kết quả mong đợi** Đơn chuyển thành Đã hủy, ghi thời điểm và trả lại 2 chỗ đúng một lần.

## TC-FR-10-02

[FR-10](dac-ta.md#fr-10) · AC2 · Hủy đơn trước hạn

- **Cho trước** Đơn Chờ xác nhận còn 47 giờ 59 phút trước khi đi
- **Thao tác** Khách yêu cầu hủy
- **Kết quả mong đợi** Hệ thống giải thích hạn 48 giờ, giữ nguyên trạng thái và số chỗ.

## TC-FR-11-01

[FR-11](dac-ta.md#fr-11) · AC1 · Gửi thông báo khi đơn thay đổi

- **Cho trước** Đơn vừa chuyển sang Đã xác nhận và hộp thư thử nghiệm đang hoạt động
- **Thao tác** Kiểm tra hộp thư trong 5 phút
- **Kết quả mong đợi** Có một email nêu mã đơn, trạng thái mới, ngày đi và liên kết đến chi tiết đơn.

## TC-FR-11-02

[FR-11](dac-ta.md#fr-11) · AC2 · Gửi thông báo khi đơn thay đổi

- **Cho trước** Dịch vụ thư thử nghiệm tạm ngừng khi đơn chuyển thành Đã hủy
- **Thao tác** Xem lại đơn và hàng đợi thư sau lần gửi lỗi
- **Kết quả mong đợi** Đơn vẫn ở trạng thái Đã hủy và thư được đánh dấu chờ gửi lại.

## TC-FR-12-01

[FR-12](dac-ta.md#fr-12) · AC1 · Xem báo cáo số chỗ theo đợt

- **Cho trước** Đợt có 20 chỗ, 3 chỗ chờ, 12 chỗ đã xác nhận, 2 chỗ đã hủy
- **Thao tác** Xem báo cáo của đợt đó
- **Kết quả mong đợi** Báo cáo ghi sức chứa 20, chờ 3, đã xác nhận 12 và còn trống 5. Chỗ đã hủy không bị trừ.

## TC-FR-12-02

[FR-12](dac-ta.md#fr-12) · AC2 · Xem báo cáo số chỗ theo đợt

- **Cho trước** Đợt mới có 16 chỗ và chưa có đơn
- **Thao tác** Mở báo cáo của đợt mới
- **Kết quả mong đợi** Báo cáo ghi chờ 0, đã xác nhận 0 và còn trống 16.

## TC-NFR-01-01

[NFR-01](dac-ta.md#nfr-01) · AC1 · Thời gian phản hồi khi tìm tour

- **Cho trước** Môi trường thử có 10.000 tour, 50 người dùng đồng thời, chạy làm nóng 1 phút
- **Thao tác** Đo thời gian từ khi gửi truy vấn đến khi nhận đủ phản hồi của 1.000 lượt tìm thành công
- **Kết quả mong đợi** Ít nhất 950 trong 1.000 lượt trả kết quả trong tối đa 2 giây.

## TC-NFR-01-02

[NFR-01](dac-ta.md#nfr-01) · AC2 · Thời gian phản hồi khi tìm tour

- **Cho trước** Giữ cùng cấu hình và dữ liệu thử
- **Thao tác** Gửi 1.000 lượt tìm hợp lệ, tính cả lượt lỗi và quá hạn
- **Kết quả mong đợi** Có tối đa 10 lượt lỗi hoặc quá hạn 10 giây.

## TC-NFR-02-01

[NFR-02](dac-ta.md#nfr-02) · AC1 · Giới hạn quyền xem và xử lý đơn

- **Cho trước** Có hai hồ sơ thử A và B, mỗi hồ sơ sở hữu một đơn
- **Thao tác** Rà soát kết quả kiểm thử phân quyền xem chi tiết theo ma trận vai trò
- **Kết quả mong đợi** Mỗi khách chỉ xem được đơn của mình. Màn hình từ chối truy cập không hiển thị tên, số điện thoại hoặc chi tiết đơn của người khác.

## TC-NFR-02-02

[NFR-02](dac-ta.md#nfr-02) · AC2 · Giới hạn quyền xem và xử lý đơn

- **Cho trước** Khách và nhân viên được gán hai vai trò riêng, cùng có một đơn Chờ xác nhận trong phạm vi xem
- **Thao tác** Đối chiếu quyền xác nhận và từ chối đơn của hai vai trò
- **Kết quả mong đợi** Chỉ nhân viên điều hành có quyền xác nhận hoặc từ chối. Quyền khách không làm thay đổi trạng thái qua hai thao tác này.

## TC-NFR-03-01

[NFR-03](dac-ta.md#nfr-03) · AC1 · Toàn vẹn số chỗ khi đặt đồng thời

- **Cho trước** Một đợt chỉ còn 1 chỗ, hai khách thử nghiệm cùng chọn 1 người
- **Thao tác** Gửi đồng thời hai đơn riêng biệt
- **Kết quả mong đợi** Đúng một đơn được tạo, người còn lại nhận thông báo hết chỗ, số chỗ còn lại bằng 0.

## TC-NFR-03-02

[NFR-03](dac-ta.md#nfr-03) · AC2 · Toàn vẹn số chỗ khi đặt đồng thời

- **Cho trước** Đợt đi còn 3 chỗ, hai khách thử nghiệm mỗi người chọn 2 chỗ
- **Thao tác** Gửi đồng thời cả hai yêu cầu
- **Kết quả mong đợi** Một đơn 2 người được tạo, một đơn bị từ chối và còn 1 chỗ. Không có đơn nhận một phần.

## TC-NFR-04-01

[NFR-04](dac-ta.md#nfr-04) · AC1 · Sử dụng trên màn hình nhỏ

- **Cho trước** Trình duyệt có vùng hiển thị rộng 360 px ở tỷ lệ 100%
- **Thao tác** Mở các trang tìm tour, chi tiết và đặt chỗ
- **Kết quả mong đợi** Không trang nào phải cuộn ngang. Ngày đi, giá, số người và nút chính không bị che hoặc cắt chữ.

## TC-NFR-04-02

[NFR-04](dac-ta.md#nfr-04) · AC2 · Sử dụng trên màn hình nhỏ

- **Cho trước** Trình duyệt có vùng hiển thị 390 × 844 px, đang mở biểu mẫu đặt chỗ
- **Thao tác** Nhập số người không hợp lệ rồi sửa thành một giá trị hợp lệ
- **Kết quả mong đợi** Thông báo xuất hiện ngay cạnh trường nhập, biến mất khi sửa đúng và tổng tiền đọc được mà không cần phóng to.
