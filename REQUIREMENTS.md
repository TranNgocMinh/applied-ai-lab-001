# REQUIREMENTS

## FR-01. Hiển thị danh sách yêu cầu

Mỗi yêu cầu gồm:

- Mã yêu cầu.
- Tên khách hàng mô phỏng.
- Loại dịch vụ.
- Kinh phí dự kiến.
- Trạng thái xử lý.

## FR-02. Loại dịch vụ

- Thiết kế website.
- Bảo trì website.
- Xây dựng ứng dụng web.

## FR-03. Trạng thái

- Mới.
- Đang xử lý.
- Hoàn thành.

## FR-04. Tìm kiếm

Cho phép tìm kiếm theo tên khách hàng
hoặc mã yêu cầu.

Không phân biệt chữ hoa và chữ thường.

## FR-05. Bộ lọc

Cho phép lọc theo:

- Loại dịch vụ.
- Trạng thái.

Có thể kết hợp các điều kiện lọc và tìm kiếm.

## FR-06. Dữ liệu

- Sử dụng 10 yêu cầu mô phỏng.
- Có đủ ba loại dịch vụ.
- Có đủ ba trạng thái.
- Kinh phí hiển thị theo định dạng VND.

## FR-07. Empty State

Hiển thị thông báo phù hợp khi không
tìm thấy yêu cầu nào.

## NFR-01. Responsive

Hỗ trợ desktop, tablet và mobile.

## NFR-02. Maintainability

Tách HTML, CSS và JavaScript.
Tên biến và tên hàm có ý nghĩa rõ ràng.

## NFR-03. Scope

Không bổ sung chức năng đăng nhập,
thêm, sửa, xóa, backend hoặc database.
