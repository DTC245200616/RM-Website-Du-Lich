# Quản lý vòng đời yêu cầu

[Tổng quan](../README.md) · [Bảng theo dõi](bang.md) · [Ma trận truy vết](truy-vet.md)

## Tiếp nhận và duyệt

Tạo một Issue cho mỗi yêu cầu. Đặt mã duy nhất ở đầu tiêu đề, ví dụ `[FR-07] Tạo đơn và giữ chỗ`. FR là yêu cầu chức năng, NFR là yêu cầu chất lượng. Gắn đúng một nhãn mỗi nhóm gồm loại, nhóm E1–E4, ưu tiên và trạng thái. Gắn một mốc và giao người phụ trách bằng Assignees khi đã phân công.

| Nhãn trạng thái | Ai xử lý | Điều kiện chuyển tiếp |
|---|---|---|
| `rm:backlog` | Người đề xuất | Xác định người dùng, vấn đề và mục tiêu BR |
| `rm:analysis` | Người phân tích | Viết tiêu chí, xác định phụ thuộc, ưu tiên, mốc và dữ liệu thử |
| `rm:review` | Người kiểm thử và đại diện nghiệp vụ | Đối chiếu tính nhất quán, khả năng đo và ca kiểm thử, trả về phân tích nếu chưa đạt |
| `rm:approved` | Chủ sản phẩm | Ghi quyết định phê duyệt và phiên bản tài liệu trong bình luận |

Mỗi lần chuyển, thay nhãn trạng thái cũ bằng nhãn mới. Giữ Issue mở sau khi duyệt nếu chưa có bằng chứng nghiệm thu sản phẩm. Khi triển khai, ghi phiên bản, mã TC, thời điểm, kết quả thực tế và liên kết bằng chứng dưới Issue. Đánh dấu AC đạt và đóng Issue sau nghiệm thu. Nếu yêu cầu bị loại, ghi lý do và đóng với kết quả không triển khai.

**Ưu tiên** được xét theo tác động của việc thiếu yêu cầu. `rm:must` chặn luồng cốt lõi, `rm:should` có cách xử lý tạm thời, `rm:could` có thể lùi. Mốc M1–M3 thể hiện thứ tự dự kiến. Trong từng mốc, xử lý yêu cầu phụ thuộc sau các yêu cầu tiền đề.

## Đồng bộ tài liệu

- [Danh mục JSON](yeu-cau.json) lưu phiên bản đặc tả. Sửa tệp đó rồi chạy `python tools/rm.py build` từ thư mục gốc bằng Python 3.10 trở lên. Chạy `python tools/rm.py check` để kiểm tra mã, phụ thuộc, ca kiểm thử và tài liệu. Rà lại số liệu tổng hợp trên README khi đổi số lượng yêu cầu.
- Các tệp tự sinh gồm đặc tả, ma trận truy vết, kế hoạch kiểm thử và bảng theo dõi. Ghi nhận chúng cùng tệp dữ liệu trong một thay đổi. Tạo pull request, liên kết Issue và lấy ý kiến trước khi chốt phiên bản.
- Issues theo dõi trạng thái thực tế. Chế độ `seed` chỉ tạo mục thiếu. Nó giữ nguyên các Issue đã có, kể cả Issue đã đóng. Sau khi sửa đặc tả, người phân tích cần cập nhật nội dung, nhãn và liên kết tới bản mới trên Issue liên quan. Giữ mã trong ngoặc vuông và dấu nhận diện ở cuối nội dung.
- Chế độ `report` liệt kê các mã trong danh mục theo trạng thái và chỉ ra nhãn hoặc mốc còn thiếu. Mở lần chạy tương ứng trong Actions để xem báo cáo. Đối chiếu các khác biệt trước khi chốt phiên bản tài liệu.

## Quản lý thay đổi

Dùng mẫu Issue “Yêu cầu thay đổi”, cấp mã CR và liên kết Issue gốc. Ghi lý do, tác động tới quy tắc, dữ liệu, yêu cầu phụ thuộc, mốc và TC. Chủ sản phẩm ghi quyết định. Nếu duyệt, cập nhật tài liệu qua pull request, sửa Issue và kiểm tra lại các TC liên quan. Nếu bác bỏ, lưu lý do và giữ nguyên phiên bản cũ.

## CR-01

**Đề xuất minh họa đang chờ xem xét** · Cho phép hủy trước giờ khởi hành 24 giờ thay cho 48 giờ để khách linh hoạt hơn. Quy tắc hiện hành vẫn là 48 giờ.

| Phần ảnh hưởng | Việc cần làm nếu duyệt |
|---|---|
| QT-05 và [FR-10](dac-ta.md#fr-10) | Cập nhật hạn hủy và lời nhắc, quyết định ngày áp dụng và cách xử lý đơn cũ |
| [FR-11](dac-ta.md#fr-11) và [FR-12](dac-ta.md#fr-12) | Đối chiếu thông báo và số chỗ được trả khi hủy sát giờ |
| [TC-FR-10-01](kiem-thu.md#tc-fr-10-01) và [TC-FR-10-02](kiem-thu.md#tc-fr-10-02) | Đổi biên thành đúng 24 giờ và 23 giờ 59 phút. Kiểm tra thêm trường hợp 48 giờ để tránh hồi quy |
| M3 | Đánh giá nguy cơ không bán kịp chỗ trống và công sức cập nhật ca kiểm thử trước khi lên lịch |

Chưa có quyết định phê duyệt cho thay đổi này.
