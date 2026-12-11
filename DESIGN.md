# DESIGN — Code-Let Client Request Manager

## 1. Định hướng

Giao diện quản lý nghiệp vụ có tính thực dụng,
chính xác, điềm tĩnh và chuyên nghiệp.

Ưu tiên khả năng sử dụng hằng ngày thay vì
hiệu ứng trình diễn.

## 2. Design System

### Màu sắc

- Background: #F8F9FB
- Surface: #FFFFFF
- Primary text: #17212B
- Secondary text: #64748B
- Accent: #245B78
- Border: #E2E8F0
- Success: #166534
- Warning: #92400E
- Error: #B91C1C

### Typography

- Sử dụng system font hỗ trợ tiếng Việt.
- Nội dung chính tối thiểu 14px.
- Phân cấp thị giác rõ ràng.
- Không sử dụng quá nhiều font-weight.

### Spacing

Sử dụng hệ khoảng cách:

4, 8, 12, 16, 24, 32, 48px.

## 3. Bố cục

- Header chứa tên ứng dụng.
- Tiêu đề trang quản lý yêu cầu.
- Thanh tìm kiếm và bộ lọc.
- Danh sách yêu cầu khách hàng.
- Thông tin trạng thái dễ nhận biết.
- Bố cục thích ứng với thiết bị di động.

## 4. Accessibility

- Semantic HTML.
- Focus-visible cho thành phần tương tác.
- Label rõ ràng cho input.
- Độ tương phản văn bản phù hợp WCAG AA.
- Có thể sử dụng bằng bàn phím.
- Không dùng màu sắc làm dấu hiệu duy nhất.

## 5. Anti-AI-Slop

- Không gradient trang trí.
- Không glassmorphism.
- Không emoji thay cho icon.
- Không animation không cần thiết.
- Không card lồng card.
- Không số liệu hoặc nhận xét khách hàng giả.
- Không lạm dụng badge.

## 6. Design Skills

Tham chiếu các tài liệu:

- SKILL_TasteSkill.md
- SKILL_HallMark.md
- SKILL_UnSlop.md

Khi có xung đột, ưu tiên yêu cầu nghiệp vụ,
DESIGN.md và ràng buộc kỹ thuật của dự án.
