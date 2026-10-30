# Giám sát di chuột (bật/tắt)

Khi bật, mỗi lần chuột **bắt đầu di chuyển** (sau ≥ 60 giây đứng yên) sẽ có thông báo
về app Claude trên điện thoại: `Chuột di chuyển lúc 14:32:05 — Thứ Sáu 30/10/2026`.

## Cài (trên máy tính cần giám sát)
- Windows: chỉ cần Python 3, không cần cài thêm gì.
- macOS/Linux: `pip install pynput` (macOS cần cấp quyền Accessibility cho Terminal).

## Dùng qua Claude (thông báo về điện thoại)
1. Mở Claude Code trong thư mục repo này trên máy tính, bật Remote Control và thông báo đẩy
   để phiên hiện trên app Claude điện thoại.
2. Gõ `/giam-sat-chuot bat` → bật. `/giam-sat-chuot tat` → tắt. `/giam-sat-chuot trangthai` → xem.
3. Để máy tính bật, phiên Claude Code mở.

## Dùng tay (không qua Claude)
```
python mouse-watch/mouse_watch.py on|off|status|run
```
- `MOUSE_WATCH_COOLDOWN=30` — đổi số giây đứng yên trước khi báo lại.
- `MOUSE_WATCH_NTFY=<topic-bi-mat>` — gửi thêm qua app ntfy (miễn phí, không tốn token).
