## Show Planner (trước đây Truss Rigging Planner) — AZ Soundtech — session handoff

**Decisions:**
- Đổi tên thành Show Planner, thư mục `show-planner/index.html`, nhánh `claude/peaceful-noether-l7orjh` (commit 24aa89e), artifact giữ link https://claude.ai/artifact/2YFeTDzYoyYrVcyVNrMKog (v59) — giữ khoá localStorage `truss-planner-*` để không mất dữ liệu người dùng.
- Nâng cấp Show Planner thay vì làm app mới hay sửa file "AVL Stage Studio" của James/Gemini — tool đã có lõi đúng (truss thật, tải, bắt điểm, thư viện đèn); file James chỉ đẹp bề mặt (three r128, hình hộp chung, AI key chỉ chạy trong Gemini).
- Lộ trình 4 đợt: (1) bắt center/điểm + loa RCF/sub/monitor theo datasheet + nhận model .dae/.glb; (2) LED module 500×500 có khung treo, cân nặng, điểm treo; (3) bật lại Show: luồng đèn xuyên haze, pan/tilt/zoom/prism, cue; (4) AI render img2img từ ảnh 3D (cần API key của anh).
- Nguồn số liệu chuẩn dùng chung = Google Sheet "Danh mục thiết bị (nguồn chuẩn)" (id 12nGLWprr_Y-yF0GctXO7bmFIlOebdOwz5dSITLmkA3Y) trong folder Drive "Show Planner – Thư viện thiết bị" (id 1PrIeSPYLu4DJTIwNt7URghAU59Lso3Bu, 5 nhóm con 01–05) — để cả team dùng một bộ số; tool sẽ đọc từ sheet.
- Theo quy chuẩn Tags 01_TRUSS…06_CABLING và gốc toạ độ (đèn ở tim cùm, LED góc dưới-trái-sau) trong doc của James — để xuất sang SketchUp khớp layer.
- Việc đã xong trong phiên: số dài nhập = thanh ngang, cao tháp = truss đứng; ghép ngang Cube/Lồng; báo giá Excel 4 mẫu, màu #1D4E89 + #FFCE54, font Be Vietnam Pro, chỉ hạng mục lớn; nút New, Esc bỏ chọn, tắt tô đỏ khi đè, PDF đen trắng luôn chụp giao diện sáng.

**Rejected alternatives:**
- Dùng số trong ảnh/sheet/doc của James — ảnh AI, sai nặng (Sharpy ghi 2,77 kg, thật 19 kg; F34 ghi 400 mm, thật 290; bảng tải nhịp dài chịu nhiều hơn; sheet có #VALUE! và tự ghi "đủ điều kiện phê duyệt"). Không gửi sheet đó cho ai.
- Tải model từ 3D Warehouse trong cloud — mạng chặn + bản quyền; anh tự tải bằng SketchUp, xuất .dae vào Drive.
- Tạo folder trên máy anh — DESKTOP-24BOUGM/BIM không cho cloud session dùng; chuyển sang Drive.

**Open / blocked:**
- Chờ anh: danh sách model thật AZ đang có (đèn, loa, LED pitch/hãng, pa lăng) để tra datasheet điền sheet.
- HDL 20-A cân 29 hay 30,2 kg và kích thước Sharpy chưa đối chiếu datasheet hãng ("Cần xác minh").
- Library còn thiếu số thật: ống truss VN, tải cho phép lồng/cùm, cân lồng/cube; tool chưa dùng cho show thật nào.
- PDF "đơ" ở v47 chưa xác nhận đã hết sau v48.
- AI render: chưa có API key (để sau). Bước kế tiếp: bắt đầu đợt 1 ở chat mới.

**Conventions noted:**
- Tiếng Việt, xưng em (Hoon) – anh (JiN); thẳng, gọn, không rào đón; không bịa số — số tham khảo phải ghi nguồn.
- Mỗi thay đổi: lưu bản cũ vào `archive/` nếu thay đổi lớn, test Playwright (có ảnh), commit + push nhánh trên + publish cùng URL artifact; báo link, phiên bản, commit, chỗ còn thiếu.
- Tên file YYMMDD_Loại_Khách_vX; không đưa dữ liệu công ty/đơn giá vào artifact public (logo/thông tin công ty chỉ lưu localStorage).
- Ưu tiên: đồ án tốt nghiệp → báo giá/hợp đồng AZ → tool; mỗi việc một chat.
