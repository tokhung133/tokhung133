# Kế hoạch: Truss Rigging Planner (v1, 25/10/2026)

Công cụ của AZ Soundtech để lên phương án khung truss: dựng venue, đặt khung, xem tải tại điểm bất kỳ, bóc item cần mang.
Bản mô phỏng hiện tại: `truss-planner/index.html`.

## 1. Bản MVP hiện có làm được gì

| Phần | Nội dung |
|---|---|
| Venue | Rộng × sâu × cao thông thủy, sân khấu, có/không điểm treo trần, người tham chiếu 1,75 m |
| Kiểu khung | Treo motor (flown, N pa lăng), Goalpost 2 chân, Ground support 4 chân |
| Truss | Thang 2 ống, tam giác, vuông 290/400/520 (nhôm), sắt vuông 300/400 (hàng VN) |
| Vật liệu | Nhôm 6082-T6 (có giảm vùng hàn HAZ), thép Q235/SS400 |
| Cách nối | Khớp côn + chốt côn + R-clip; ngàm chạc (fork) + chốt; bu lông M12 (giảm 85%) |
| Tải | Tự trọng truss, tải mối nối, thiết bị điểm (đèn, loa), tải phân bố (LED, cáp), hệ số động |
| Đọc tải | Bấm vào truss trong 3D hoặc kéo trên biểu đồ: M, V, võng, tận dụng %, **tải còn treo thêm được tại điểm đó** |
| Kiểm tra | Quá tải thanh, pa lăng vượt WLL, tháp, võng, khoảng không trần, chạm sàn, ngoài mặt bằng, chiều dài không ghép được |
| Bóc item | Đoạn truss theo chiều dài kho, góc/sleeve/đế, côn/chốt/R-clip hoặc bu lông, pa lăng, sling, ma ní, cáp an toàn, kẹp, thanh treo LED → copy CSV dán Excel |
| Gửi venue | Bảng tải tĩnh từng điểm treo trần và chân tháp |

Về "đóng đinh": truss không dùng đinh. Đinh không chịu cắt lặp lại và không tháo lắp an toàn. Truss chỉ nối bằng **chốt (pin)** (khớp côn, ngàm chạc) hoặc **bu lông** (hay gặp ở truss sắt).

## 1b. Bản v2 (thêm theo yêu cầu 25/10)

- Dựng theo **từng item thật**: truss 30×30 / 40×40 / 52×52 / sắt 30, 40 theo từng chiều dài, cube, lồng (sleeve block), đầu tháp, đế, chân choãi, pa lăng, đèn, LED cabinet.
- Thêm kiểu **khung vuông treo motor** (4 cube + 4 pa lăng).
- **Ground support**: lồng ôm tháp, pa lăng trong đầu tháp kéo lồng; thanh "Nâng grid" mô phỏng kéo lên.
- **Chân choãi**: tính chống lật (lực ngang % tải đứng + gió ngoài trời, hệ số 1,5), chọn chiều dài choãi trong kho, thiếu thì báo ballast.
- **Đề xuất pa lăng**: cỡ nhỏ nhất có tải động ≤ 80% WLL, cùng cỡ cho cả khung.
- **Bung item**: toàn bộ item bay ra bãi tập kết, xếp hàng theo loại, ghi số lượng và kg từng nhóm.
- **Tra khối lượng thiết bị**: nhập .gdtf (đọc Weight), .mvr (đếm số đèn từng loại + đọc GDTF bên trong), .csv hoặc dán "Tên; kg; số lượng".
- **Xuất SketchUp**: file .zip chứa .dae (COLLADA, mỗi loại item là một Component), bảng bóc item .csv và hướng dẫn import.

## 2. Giới hạn hiện tại (phải biết trước khi dùng)

- Khả năng chịu tải **suy ra từ hình học ống và vật liệu**, không phải bảng tải nhà sản xuất. Chỉ dùng để lên phương án, không dùng làm hồ sơ an toàn.
- Mỗi cạnh grid tính độc lập, chưa tính khung không gian.
- Chưa tính gió (ngoài trời), tải ngang, lệch tâm, sàn chịu lực, ballast.
- Chưa đối chiếu tồn kho thật.

## 3. Lộ trình

### Giai đoạn 0 — Đổ dữ liệu thật (làm trước khi xây thêm)
1. Kiểm kê kho truss AZ: hãng, loại (F34, sắt 30…), chiều dài từng đoạn, số lượng, kiểu khớp, tình trạng.
2. Lấy bảng tải (load table) PDF của từng loại truss từ nhà sản xuất / nhà cung cấp.
3. Cân hoặc tra spec thật các thiết bị hay treo: moving head, line array, LED cabinet.
4. Danh sách venue hay làm: kích thước, chiều cao, điểm treo, tải cho phép mỗi điểm.
5. Pa lăng của AZ: số lượng, WLL, chuẩn D8 / D8+ / C1.

### Giai đoạn 1 — Dùng thật cho 2–3 show
- Nhập dữ liệu giai đoạn 0 vào tab Thư viện.
- So kết quả tool với bảng tải nhà sản xuất cho cùng nhịp, chỉnh hệ số nếu lệch.
- Ghi lại chỗ nào thiếu khi dùng ngoài hiện trường.

### Giai đoạn 2 — Nâng cấp
- Thay công thức bằng **nội suy bảng tải nhà sản xuất** (UDL, CPL, TPL, QPL theo nhịp).
- Tồn kho: cảnh báo thiếu đoạn, gợi ý ghép thay thế.
- Lưu nhiều dự án dùng chung cho team (lưu trên cloud thay vì trình duyệt).
- Xuất bóc item sang báo giá AZ (nối với quy trình báo giá).
- Thêm kiểu khung: box truss, tháp loa, khung LED đứng, mái ground support.

### Giai đoạn 3 — Kỹ thuật nâng cao
- Tính khung không gian (grid nhiều nhịp, truss cross).
- Tải gió ngoài trời, ballast, dây chằng.
- Xuất mô hình sang SketchUp / MVR để làm bản vẽ hiện trường.

## 4. Tiêu chuẩn tham chiếu khi chuyển sang tính chính thức
- EN 17115 — thiết kế và chế tạo truss nhôm/thép cho giải trí.
- ANSI E1.2 — thiết kế, chế tạo và sử dụng truss/tháp nhôm.
- Pa lăng: phân loại D8, D8+, C1 (BGV/DGUV).
