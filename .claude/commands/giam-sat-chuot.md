---
description: Bật/tắt giám sát di chuột, báo về app Claude trên điện thoại
argument-hint: bat | tat | trangthai
---

Tham số: $ARGUMENTS

- `tat`: chạy `python mouse-watch/mouse_watch.py off`, dừng Monitor đang theo dõi `mouse_watch.py run` (nếu có), báo lại một dòng.
- `trangthai`: chạy `python mouse-watch/mouse_watch.py status` và báo lại.
- `bat` hoặc để trống:
  1. Chạy `python mouse-watch/mouse_watch.py on`.
  2. Nếu chưa có Monitor nào đang chạy `mouse_watch.py run`, dùng tool Monitor chạy `python mouse-watch/mouse_watch.py run` (chạy lâu dài, không timeout ngắn).
  3. Mỗi dòng bắt đầu bằng `[CHUOT]` là một sự kiện: gọi PushNotification với đúng nội dung dòng đó (giờ, thứ, ngày) — không thêm bình luận, không làm việc gì khác. Dòng `[TRANGTHAI]` và `[LOI]` thì chỉ ghi chú ngắn trong chat.
