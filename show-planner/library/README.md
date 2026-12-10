# Thư viện thiết bị Show Planner

Nguồn chuẩn dùng chung cho cả team: **Google Sheet "Danh mục thiết bị (nguồn chuẩn)"** trong thư mục Drive
"Show Planner – Thư viện thiết bị". Tool đọc từ bảng đó; không sửa số trực tiếp trong code.

## Quy tắc
- Mỗi thiết bị một dòng, có **Mã** cố định (vd `SPK-HDL20A`), không đổi sau khi dùng.
- Kích thước (mm), cân nặng (kg), công suất (W) lấy từ **datasheet hãng**; ghi nguồn ở cột "Nguồn số liệu".
- Số từ cửa hàng / bài viết / ảnh AI: để trạng thái **"Cần xác minh"**. Cân thực tế tại kho thì ghi "Cân kho AZ, ngày …".
- Ảnh thật, datasheet PDF, model 3D đặt trong thư mục con theo nhóm (01_Truss_Rigging … 05_Dien_Distro), tên file theo Mã.
- Model 3D: tải từ 3D Warehouse bằng SketchUp, xuất `.dae` (hoặc `.glb`), gốc toạ độ ở điểm treo; tên file theo Mã.
