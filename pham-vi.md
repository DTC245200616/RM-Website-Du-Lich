# Phạm vi và quy tắc nghiệp vụ

[Tổng quan](../README.md) · [Đặc tả](dac-ta.md) · [Truy vết](truy-vet.md)

## Nguồn và mục tiêu

Dự án giả định một đơn vị lữ hành bán tour nội địa theo từng đợt khởi hành. Các nhu cầu bên dưới được xây dựng từ tình huống giả định, cần được xác nhận với bên liên quan trước khi chốt phiên bản.

| Mã | Bên liên quan | Mục tiêu | Dấu hiệu đáp ứng |
|---|---|---|---|
| BR-01 | Khách, nhân viên nội dung | Tìm đúng tour | Kết quả chỉ có tour được công bố và thỏa điều kiện lọc |
| BR-02 | Khách, nhân viên điều hành | Đặt đúng giá và số chỗ | Mỗi lần đặt hợp lệ có mã đơn duy nhất, tổng tiền chính xác và không vượt sức chứa |
| BR-03 | Nhân viên điều hành, khách đã đặt | Xử lý và đối soát đơn | Theo dõi được trạng thái và đối chiếu đủ số chỗ đã giữ hoặc trả |
| BR-04 | Khách, phụ trách sản phẩm | Quyền riêng tư và khả năng sử dụng | Khách chỉ xem đơn của mình và thao tác đặt tour được trên điện thoại |

## Phạm vi phiên bản đầu

Có sẵn tài khoản khách và nhân viên để thử nghiệm. Khách vãng lai được xem tour. Khách đăng nhập được tạo, tra cứu và hủy đơn của mình. Nhân viên được công bố tour, xử lý đơn và xem báo cáo. Chủ sản phẩm quyết định phạm vi. Người phân tích quản lý tài liệu và người kiểm thử chuẩn bị kịch bản.

Thanh toán trực tuyến, hoàn tiền, đặt vé máy bay riêng, đăng ký tài khoản và tích hợp đối tác nằm ngoài phiên bản đầu. Thông tin tour và email dùng dữ liệu thử nghiệm.

## Từ điển dữ liệu

| Đối tượng | Dữ liệu tối thiểu | Ràng buộc |
|---|---|---|
| Tour | Mã, tên, điểm đến, lịch trình, dịch vụ, tình trạng công bố | Mỗi tour có thể có nhiều đợt |
| Đợt khởi hành | Mã đợt, mã tour, ngày giờ, đơn giá, sức chứa | Ngày giờ theo múi giờ Việt Nam, giá và sức chứa là số nguyên dương |
| Đơn đặt | Mã đơn, mã khách, mã đợt, họ tên, điện thoại, số người, giá lúc đặt, trạng thái, thời điểm | Mỗi đơn gắn với một đợt. Điện thoại trong dữ liệu mẫu gồm 10 chữ số, bắt đầu bằng 0 |
| Nhật ký xử lý | Mã đơn, trạng thái trước và sau, người thao tác, thời điểm, lý do | Phải có lý do khi từ chối |

## Quy tắc nghiệp vụ

- **QT-01** · Chỉ công bố khi có đủ tên, điểm đến, lịch trình, dịch vụ và ít nhất một đợt hợp lệ trong tương lai. Bộ lọc giá tính theo đồng Việt Nam mỗi người, bao gồm hai đầu khoảng.
- **QT-02** · Tổng tiền bằng số người nhân đơn giá tại lúc đặt. Mô hình áp dụng một mức giá cho mọi hành khách, không phụ phí.
- **QT-03** · Chỗ còn lại bằng sức chứa trừ số người trong các đơn Chờ xác nhận và Đã xác nhận. Kiểm tra và giữ đủ chỗ trong cùng một giao dịch. Gửi lại cùng một yêu cầu đặt không được sinh mã đơn thứ hai.
- **QT-04** · Đặt thành công tạo đơn Chờ xác nhận. Nhân viên chuyển đơn này sang Đã xác nhận hoặc Đã từ chối. Xác nhận không trừ chỗ lần nữa. Từ chối trả đủ chỗ đã giữ.
- **QT-05** · Chủ đơn được hủy khi còn ít nhất 48 giờ trước giờ đi và đơn ở trạng thái Chờ xác nhận hoặc Đã xác nhận. Khi hủy, hệ thống trả chỗ đúng một lần. Đã hủy và Đã từ chối là trạng thái cuối.
- **QT-06** · Khi xác nhận, từ chối hoặc hủy, hệ thống thông báo qua email. Lỗi gửi thư không thay đổi kết quả nghiệp vụ.

## Quyết định còn mở

Cần chốt thời gian tối đa cho một đơn chờ xử lý, cách áp dụng thay đổi chính sách cho đơn cũ và số lần gửi lại email. Kịch bản hiện tại chưa áp dụng cơ chế tự hết hạn đơn.
