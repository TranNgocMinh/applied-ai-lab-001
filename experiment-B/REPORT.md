# REPORT — Experiment B / Context Engineering

Ngày đánh giá: 11/12/2026. Trạng thái: ứng viên nghiệm thu, chưa xác nhận triển khai.

## 1. Nguồn và truy vết
Repository: https://github.com/TranNgocMinh/applied-ai-lab-001 (main). Đã đọc đủ PROJECT.md, DESIGN.md, REQUIREMENTS.md, TESTING.md, REPORT.md (trống), skills/Readme.md, SKILL_TasteSkill.md, SKILL_HallMark.md và SKILL_UnSlop.md. Đã đọc README của A và B, URL.md của A, đối chiếu hash blob ba tệp mã nguồn A với bản cục bộ (HTML baae15a6ce6b1733b7529c9805989f1039b8a689; CSS 0236e4f0ba386e9110a55013347ab7f4323909a3; JS 928c5c089e3e497a0866c3f859d9bbb8560b6fb5). Không sửa A hoặc repository từ xa. B đóng gói độc lập để duy trì đối chứng. Không có reports.md; REPORT.md là tên thực tế.

## 2. Phạm vi và thiết kế
FR-01–07: 10 dòng, 5 trường, 3 dịch vụ, 3 trạng thái, tìm tên/mã không phân biệt hoa thường, lọc AND, VND, empty state. NFR-01–03: responsive, ba file, không CRUD/login/backend/API/database. PROJECT.md có nhắc cập nhật trạng thái nhưng REQUIREMENTS.md cấm sửa; chọn phạm vi chi tiết chỉ đọc. Không tái sử dụng tên tổ chức, email, điện thoại từ A; tên cá nhân và kinh phí chỉ là dữ liệu mô phỏng. Không KPI doanh nghiệp, không marketing hoặc hình ảnh giả.

## 3. Áp dụng skill và kiểm tra anti-slop
- TasteSkill: nội dung rõ, cùng mép, hệ thống màu/chữ thống nhất, kích thước control >=44px, semantic HTML, không hiệu ứng trang trí. Không áp dụng hero, ảnh, chuyển động và section toàn màn hình vì trái mục tiêu app nghiệp vụ và DESIGN.md.
- Hallmark: shape workbench, locked design system, CSS stamp và tokens trong :root, không gradient, không nested card, không status dot, không số liệu hoặc testimonial giả, focus-visible tức thì. Không tạo theme/scaffold riêng vì giới hạn runtime 3 file.
- UnSlop: rà 9 lớp: spacing theo scale; màu trung tính; không icon vô ích; copy tiếng Việt trực tiếp; chữ 400/600; bảng có trọng tâm; tiền căn phải và tabular; không hình trang trí; không motion. Bản A có sidebar và KPI ngoài phạm vi, 6 trạng thái, chữ phụ 11–12px, eyebrow in hoa, dấu chấm trạng thái, avatar và dữ liệu liên hệ giả: không đưa sang B. Không đánh giá đây là phép đo định lượng về thẩm mỹ hay kết luận A có chất lượng thấp. Credit: Damir Sokolovsky (@heydamir), UnSlop CC BY 4.0.
- Thiếu scripts/ và references/ của cả ba skill trong repository. GATE/SLOPLINT: NOT RUN; không sử dụng kết quả thay thế để tuyên bố đạt gate chính thức. Không có user study, review độc lập hoặc điểm slop chuẩn hóa.

## 4. Phương pháp kiểm thử thực tế
Chromium 144.0.7559.96 headless với Playwright có sẵn, không thêm dependency vào ứng dụng. Hai lần điều hướng file:// và HTTP localhost thất bại với net::ERR_BLOCKED_BY_ADMINISTRATOR. Do đó nạp HTML qua set_content, chèn đúng CSS và đặt nội dung JS nguyên vẹn ở cuối body để mô phỏng defer. Đây là kiểm thử DOM/render/tương tác thực trong Chromium, không phải kiểm thử tải ứng dụng qua URL hoặc file. Lần chạy đầu của harness tái sử dụng document gây trùng khai báo const, làm TC14/15/18 fail; sửa harness dùng page mới, không thay đổi app; chạy lại đạt. Node --check app.js đạt. Log, JSON kết quả, ảnh và mã tái lập nằm trong evidence/.

| ID | Tiêu chí | Kết quả | Phương pháp |
|---|---|---|---|
| TC01 | Hiển thị đủ 10 yêu cầu | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC02 | Tìm tên | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC03 | Tìm mã | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC04 | Không phân biệt hoa thường | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC05 | Lọc dịch vụ | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC06 | Lọc trạng thái | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC07 | Kết hợp điều kiện | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC08 | Empty state | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC09 | Định dạng VND | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC10 | Desktop 1440 | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC11 | Tablet 768 | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC12 | Mobile 390 | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC13 | Không tràn ngang | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC14 | Bàn phím | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC15 | Focus-visible | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC16 | Label | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC17 | Trạng thái bằng chữ | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC18 | Console | PASS | Chromium nạp nội dung trong bộ kiểm thử |
| TC19 | Dependency ngoài | NOT RUN | Chưa xác minh tải qua URL/file; rà mã không thấy dependency |
| TC20 | Ba file runtime | PASS | Filesystem và tham chiếu nguồn |

Tổng: 19 PASS (18 Chromium harness, 1 kiểm tra filesystem), 0 FAIL cuối, 1 NOT RUN. TC19 chưa xác minh tải tài nguyên bản gốc; source chỉ có link style.css và script app.js, không import/CDN/fetch; harness không có request ngoài. Không quy đổi rà mã thành pass về network.

## 5. Responsive và accessibility
- Browser đo viewport/scrollWidth/body width đều bằng 1440, 768, 390 và 320; không tìm thấy element vượt khung trong danh sách kiểm tra. Controls cao 44px. Ảnh thực tế 1440, 768, 390 đã xem trực quan; tablet có trạng thái Hoàn thành xuống dòng, không mất nội dung. Mobile hiển thị đủ 5 trường cho từng dòng; cuộn dọc dài là chủ ý.
- Tab thực tế: skip-link → search → service → status → reset, focus-visible 3px; nhập mã và Enter reset qua bàn phím đã chạy. Các label liên kết chính xác. Cây accessibility tại 390px giữ role table/row/columnheader/cell. JS tắt: vẫn hiển thị 10 dòng, bộ lọc disabled, có noscript. Chưa kiểm thử screen reader hoặc tất cả hành vi bàn phím của native select, chưa chứng nhận WCAG AA.
- Tỷ lệ tương phản tính từ mã màu sRGB (đánh giá tĩnh có tính toán, không phải audit WCAG toàn diện):

| Cặp màu | Tỷ lệ |
|---|---:|
| Chữ chính / nền | 15.47:1 |
| Chữ chính / trắng | 16.29:1 |
| Chữ phụ / nền | 4.52:1 |
| Chữ phụ / trắng | 4.76:1 |
| Accent / trắng | 7.39:1 |
| Mới | 6.60:1 |
| Đang xử lý | 6.52:1 |
| Hoàn thành | 6.38:1 |
| Viền control / trắng | 3.72:1 |
| Viền control / nền | 3.53:1 |
| Focus / nền | 7.01:1 |

## 6. Hạn chế và bước nghiệm thu tiếp theo
- Chưa mở bản gốc từ file://, HTTP hoặc GitHub Pages do chặn điều hướng. Cần mở index.html trực tiếp trên máy người dùng, kiểm Console/Network và TC19, rồi xác nhận TC18 trong môi trường thật.
- Chưa kiểm Firefox, Edge, Safari, thiết bị vật lý, zoom 200%, screen reader và high-contrast. Không tuyên bố tuân thủ WCAG toàn bộ.
- Dữ liệu cứng trong HTML, không chỉnh sửa/lưu trữ; phù hợp phạm vi 10 bản ghi, không phù hợp làm CRM production. Tìm kiếm giữ dấu tiếng Việt, đúng đặc tả; không hứa hỗ trợ không dấu.
- Không có backend/API/đăng nhập, không deploy, không kết nối VPS. Không ghi vào GitHub khi chưa có yêu cầu push rõ ràng. Có thể chép 4 tệp runtime/README cùng DESIGN.md, REPORT.md vào experiment-B, giữ nguyên experiment-A và đặc tả gốc.
