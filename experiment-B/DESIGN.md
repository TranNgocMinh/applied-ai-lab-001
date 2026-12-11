# DESIGN — Experiment B / Code-Let Client Request Manager

Ngày: 11/12/2026. Kế thừa DESIGN.md ở thư mục gốc, không thay đổi hệ thống đã khóa.

## Context và quyết định
- Nguồn: PROJECT.md, REQUIREMENTS.md, DESIGN.md, TESTING.md, REPORT.md (trống), skills/Readme.md và ba SKILL_*.md trên main. Bản A tham khảo bằng README và mã nguồn đối chiếu blob SHA; B là thí nghiệm độc lập.
- Người dùng: người quản lý Code-Let; tác vụ: tìm theo tên/mã, lọc dịch vụ/trạng thái, đọc kinh phí. Không cần thao tác quản trị khác.
- FR-01–07 và NFR-01–03 là phạm vi ưu tiên. PROJECT.md nhắc cập nhật trạng thái nhưng FR không yêu cầu và NFR-03 cấm sửa: chỉ đọc, không CRUD. Bản A có CRUD, 6 trạng thái, LocalStorage, KPI, trường liên hệ; loại khỏi B theo đặc tả, không phải thay đổi A.
- Tài liệu skill được đọc đầy đủ; các references/, assets/, scripts/ được dẫn chiếu không có trong skills/ của repository. Không tuyên bố chạy gate/sloplint chính thức.

## Định hướng (UnSlop)
- Product: sổ theo dõi yêu cầu dịch vụ cho người quản lý Code-Let.
- Character: điềm tĩnh, chính xác, thực dụng.
- World: sổ tiếp nhận công việc kỹ thuật, giấy trắng và mực xanh đậm.
- Moment: danh sách yêu cầu thật sự hoạt động, không có đồ họa minh họa trang trí.
- Signature: mã CL-xxx có cột riêng, số tiền thẳng hàng và trạng thái bằng chữ.

## Hallmark picks
- Shape: workbench / app screen; genre modern-minimal; job: tìm và phân loại yêu cầu.
- Theme: hệ thống gốc đã khóa, không bốc theme; accent #245B78, neutral lạnh, system font.
- Chrome: header tên Code-Let và nhãn dữ liệu mô phỏng; không sidebar, không footer marketing.
- Signature: sổ yêu cầu gồm mã, tên, dịch vụ, kinh phí, trạng thái; bộ lọc ngay phía trên.
- Material: ba dịch vụ và ba trạng thái được cung cấp; 10 hồ sơ mô phỏng, không logo hoặc chỉ số doanh nghiệp giả.
- Waivers: không hero, ảnh, animation, section toàn màn hình, random theme, scaffold hay token file riêng vì là công cụ nghiệp vụ, không phải landing page; ba file runtime theo yêu cầu. Script gate/sloplint không có trong repo; thay bằng kiểm thử độc lập và rà mã, không gọi đây là kết quả của skill.

## Hệ thống thiết kế
- Màu gốc: #F8F9FB nền, #FFFFFF surface, #17212B chữ, #64748B chữ phụ, #245B78 accent, #E2E8F0 đường phân cách, #166534 success, #92400E warning, #B91C1C error. Bổ sung #75869B viền control (đủ tương phản), #EDF3F7 / #FFF4E5 / #EAF5ED nền trạng thái. Mọi màu và font khai báo ở :root.
- Font hệ thống, body 16px, bảng/label 14px, tiêu đề 32/28px; trọng lượng 400/600; số tabular. Spacing 4/8/12/16/24/32/48, radius 8px.
- Desktop: max-width 1280px, header cùng mép nội dung, bộ lọc 4 cột (tìm kiếm, dịch vụ, trạng thái, đặt lại); bảng 5 cột, tiêu đề và số kết quả.
- Tablet: bộ lọc xuống 2 cột, bảng đủ 5 cột, tên/dịch vụ xuống dòng. Mobile <= 640px: form 1 cột, bảng chuyển thành hàng xếp dọc với nhãn hiển thị và giữ role bảng/header. Không ẩn dữ liệu, không cuộn ngang trang. Không dùng clip để che overflow nội dung.
- Tương tác: tìm tức thời theo tên/mã, không phân biệt hoa thường (giữ dấu theo đặc tả); kết hợp AND giữa các bộ lọc; đặt lại chỉ xóa điều kiện lọc. Kết quả/empty state dùng live region; không thay đổi focus khi lọc.
- Accessibility: lang vi, skip link, label hiển thị, header scope và headers rõ ràng, trạng thái chữ + màu, focus-visible 3px; controls >=44px; không chuyển động. Khi JS tắt, dữ liệu vẫn đọc được và thông báo bộ lọc không hoạt động.
- Maintainability: index.html chứa dữ liệu bảng mô phỏng duy nhất, style.css chứa tokens và responsive, app.js lọc hàng qua textContent/hidden; không API, storage, framework, dependency. README hướng dẫn chạy.

## Tiêu chí nghiệm thu
TC01–TC20 giữ nguyên từ TESTING.md gốc. Kiểm thử thực tế bằng Chromium, kèm ảnh, log và mã kiểm thử; tách khỏi đánh giá thủ công về thẩm mỹ/khả năng bảo trì. Không tự nhận đạt WCAG toàn diện.

UnSlop credit: Damir Sokolovsky (@heydamir), CC BY 4.0; áp dụng nguyên tắc thiết kế, không sao chép tài sản.
