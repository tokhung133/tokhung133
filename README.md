# binhtd-az

Kho mã các công cụ nội bộ của AZ Soundtech. Hiện có một công cụ: **Show Planner**.

## Show Planner

Công cụ 3D lên phương án khung truss cho sự kiện: dựng venue, dựng khung, treo đèn / loa / màn LED, đọc tải tại điểm bất kỳ, bóc item mang đi show, xuất PDF, Excel báo giá và file SketchUp.

- **Dùng ngay (không cần cài):** https://claude.ai/artifact/2YFeTDzYoyYrVcyVNrMKog
- **Mã nguồn:** [`show-planner/index.html`](show-planner/index.html), một file HTML duy nhất; mở bằng trình duyệt là chạy (cần Internet để tải three.js và font).
- **Kế hoạch và giới hạn:** [`docs/261025_KeHoach_TrussPlanner_v1.md`](docs/261025_KeHoach_TrussPlanner_v1.md)
- **Quy tắc thư viện thiết bị:** [`show-planner/library/README.md`](show-planner/library/README.md)

### Làm được gì

| Nhóm | Nội dung |
|---|---|
| Khung | Thanh treo motor, khung vuông treo motor, goalpost, ground support 4 chân, thanh bắt cùm |
| Truss | Global Truss, Prolyte, Eurotruss, Milos, Litec, Tomcat, James Thomas, hàng TQ, nhôm / sắt VN |
| Tải | Mô men, lực cắt, võng, tận dụng %, tải còn treo thêm được, pa lăng, lồng, cùm, ma ní, chân choãi |
| Thiết bị | Đèn, loa, LED; nạp danh mục chuẩn từ Google Sheet (CSV); gắn model 3D .glb / .dae; nhập .gdtf / .mvr |
| Kiểm tra | Quá tải, đè nhau trong không gian, khoảng trần, chạm sàn, ngoài mặt bằng |
| Xuất | Bóc item (CSV / Excel báo giá), PDF bản vẽ, SketchUp (.dae theo component) |

### Lưu ý an toàn

Khả năng chịu tải trong tool **suy ra từ hình học ống và vật liệu**, chưa phải bảng tải nhà sản xuất. Chỉ dùng để lên phương án và so sánh; hồ sơ an toàn, phê duyệt treo phải theo bảng tải hãng và người có thẩm quyền ký.

### Nguồn số liệu

- Mọi thông số thiết bị lấy từ **datasheet hãng** và ghi nguồn. Số chưa đối chiếu ghi "Cần xác minh".
- Danh mục dùng chung: Google Sheet "Danh mục thiết bị (nguồn chuẩn)" trong thư mục Drive "Show Planner – Thư viện thiết bị". Sửa số ở sheet, không sửa trong code.
- Không đưa đơn giá, thông tin khách hàng, dữ liệu nhân sự vào repo hoặc vào link artifact (link đang để công khai).

### Quy ước làm việc

- Sửa trên nhánh riêng rồi mở pull request vào `main`; thay đổi lớn thì lưu bản cũ vào `show-planner/archive/` (tên `YYMMDD_ShowPlanner_vXX.html`).
- Dữ liệu người dùng lưu trong trình duyệt (localStorage khoá `truss-planner-*`, model 3D trong IndexedDB): đổi cấu trúc thì phải chuyển đổi dữ liệu cũ, không xoá.
- Link artifact chỉ cập nhật khi được publish lại; sửa trên GitHub chưa làm link đổi theo.

### Lộ trình

1. ✅ Bắt điểm cho Dim, nạp danh mục từ sheet, model 3D .glb / .dae. Còn: loa / sub / monitor theo datasheet.
2. Màn LED module 500×500 có khung treo, cân nặng, điểm treo.
3. Chế độ Show: tia đèn xuyên khói, pan / tilt / zoom / prism, cue.
4. Render ảnh minh hoạ từ cảnh 3D.
