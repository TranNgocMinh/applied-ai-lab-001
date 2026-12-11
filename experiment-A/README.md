# Code-Let — Client Workspace

Ứng dụng frontend mô phỏng quản lý yêu cầu khách hàng, viết bằng HTML, CSS, JavaScript thuần. Không cần backend, thư viện ngoài hay npm.

## Chạy ứng dụng
- Giải nén ZIP, mở `index.html` bằng Chrome, Edge hoặc Firefox.
- Hoặc dùng VS Code Live Server / `python -m http.server 8000` trong thư mục và mở http://localhost:8000.
- Đưa toàn bộ thư mục lên một static host (ví dụ GitHub Pages) để chia sẻ bản demo.

## Chức năng
- 10 yêu cầu mẫu hư cấu; thông tin liên hệ dùng địa chỉ example.com và số điện thoại minh họa.
- Dashboard thống kê tổng yêu cầu, mới, đang xử lý và tổng kinh phí dự kiến (bao gồm tất cả trạng thái, không phải doanh thu).
- 3 dịch vụ: thiết kế website, bảo trì website, ứng dụng web.
- 6 trạng thái: mới tiếp nhận, đang tư vấn, đã báo giá, đang triển khai, hoàn thành, đã hủy.
- Tìm kiếm không phân biệt dấu tiếng Việt, lọc kết hợp, sắp xếp kinh phí bằng tiêu đề cột trên desktop.
- Thêm, xem/sửa, xóa yêu cầu và cập nhật trạng thái; khôi phục dữ liệu mẫu.
- Lưu localStorage trên trình duyệt; giao diện mobile chuyển từ bảng sang thẻ.

## Cấu trúc
- `index.html`: cấu trúc trang và biểu mẫu.
- `styles.css`: giao diện và responsive.
- `app.js`: dữ liệu, bộ lọc, thống kê và thao tác CRUD.

## Giới hạn
Đây là bản demo, không có xác thực, phân quyền, mã hóa dữ liệu, đồng bộ hoặc cơ sở dữ liệu máy chủ. Không đưa thông tin khách hàng thật vào bản demo công khai. LocalStorage phụ thuộc trình duyệt, origin và chính sách lưu trữ (đặc biệt khi mở file trực tiếp). Nút Dữ liệu mẫu sẽ ghi đè các thay đổi sau khi xác nhận.
