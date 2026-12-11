# Code-Let Client Request Manager — Experiment B

Ứng dụng frontend mô phỏng, chỉ đọc. Mở `index.html` trực tiếp trong trình duyệt hoặc đưa ba file `index.html`, `style.css`, `app.js` lên static hosting. Không cài npm, không backend/API, không kết nối production.

## Sử dụng
- Tìm kiếm theo mã hoặc tên khách hàng (không phân biệt hoa thường; nhập đúng dấu tiếng Việt).
- Lọc theo loại dịch vụ và trạng thái; các điều kiện kết hợp AND.
- Đặt lại bộ lọc để xem đủ 10 yêu cầu mẫu. Không có thêm/sửa/xóa hoặc lưu trữ.

## Bảo trì
- `index.html`: cấu trúc semantic và 10 dòng dữ liệu mô phỏng; sửa tên/dịch vụ/trạng thái ở các ô tương ứng. Giá trị dịch vụ/trạng thái phải khớp option trong HTML; kinh phí định dạng VND.
- `style.css`: tokens, layout, trạng thái, responsive và focus.
- `app.js`: xử lý tìm kiếm/lọc và thông báo số kết quả.
- `DESIGN.md`: định hướng và truy vết ngữ cảnh.
- `REPORT.md`: kết quả kiểm thử, hạn chế.
- `evidence/`: bằng chứng kiểm thử; mã Python kiểm thử sử dụng Playwright có sẵn trong môi trường đánh giá (không phải dependency của ứng dụng).

Dữ liệu hoàn toàn mô phỏng. Không đưa dữ liệu khách hàng thật lên bản demo công khai.
