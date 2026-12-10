# Thư viện thiết bị Show Planner

Nguồn chuẩn dùng chung cho cả team: **Google Sheet "Danh mục thiết bị (nguồn chuẩn)"** trong thư mục Drive
"Show Planner – Thư viện thiết bị". Tool đọc từ bảng đó; không sửa số trực tiếp trong code.

## Quy tắc
- Mỗi thiết bị một dòng, có **Mã** cố định (vd `SPK-HDL20A`), không đổi sau khi dùng.
- Kích thước (mm), cân nặng (kg), công suất (W) lấy từ **datasheet hãng**; ghi nguồn ở cột "Nguồn số liệu".
- Số từ cửa hàng / bài viết / ảnh AI: để trạng thái **"Cần xác minh"**. Cân thực tế tại kho thì ghi "Cân kho AZ, ngày …".
- Ảnh thật, datasheet PDF, model 3D đặt trong thư mục con theo nhóm (01_Truss_Rigging … 05_Dien_Distro), tên file theo Mã.
- Model 3D: tải từ 3D Warehouse bằng SketchUp, xuất `.dae` (hoặc `.glb`), gốc toạ độ ở điểm treo; tên file theo Mã.

## Nạp danh mục vào Show Planner
1. Mở Google Sheet danh mục > File > Download > Comma-separated values (.csv).
2. Show Planner > Equipment > kéo file .csv vào ô "Tra khối lượng thiết bị".
3. Mỗi dòng thành một thiết bị trong thư viện, nhóm theo "Nhóm · Hãng". Nạp lại file mới thì cập nhật số theo Mã, không nhân đôi.
   Dòng chưa có kg bị bỏ qua. Dòng chưa có đủ kích thước thì tool dùng hình khối mẫu.

## Gắn model 3D
Library > dòng thiết bị > "+ Model 3D" > chọn .glb / .gltf / .dae (SketchUp: File > Export > 3D Model > COLLADA).
Model được thu đều cho vừa khối Rộng × Cao × Sâu của thiết bị, đỉnh model ở điểm kẹp; không méo tỉ lệ.
Model lưu trong trình duyệt đang dùng (IndexedDB), không nằm trong file .json dự án: máy khác cần gắn lại.
