#!/usr/bin/env python3
"""Giám sát di chuột có bật/tắt.

  python mouse_watch.py on       # bật giám sát
  python mouse_watch.py off      # tắt giám sát
  python mouse_watch.py status   # xem đang bật hay tắt
  python mouse_watch.py run      # chạy nền, in 1 dòng mỗi lần chuột bắt đầu di chuyển

Mỗi dòng "[CHUOT] ..." in ra là một sự kiện; Claude Code (lệnh /giam-sat-chuot)
đọc dòng đó và đẩy thông báo về app Claude trên điện thoại.
Tùy chọn: đặt MOUSE_WATCH_NTFY=<topic> để gửi thêm qua ntfy.sh.
"""
import os
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

STATE_FILE = Path.home() / ".mouse_watch_state"
POLL_SECONDS = 0.5
MIN_PIXELS = 5  # bỏ qua rung nhẹ
COOLDOWN_SECONDS = int(os.environ.get("MOUSE_WATCH_COOLDOWN", "60"))
WEEKDAYS = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật"]


def make_position_reader():
    if sys.platform == "win32":
        import ctypes
        from ctypes import wintypes

        point = wintypes.POINT()

        def read():
            ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
            return point.x, point.y

        return read
    try:
        from pynput.mouse import Controller
    except ImportError:
        sys.exit("Thiếu thư viện: chạy `pip install pynput` (macOS/Linux).")
    mouse = Controller()
    return lambda: tuple(int(v) for v in mouse.position)


def is_on():
    return STATE_FILE.exists() and STATE_FILE.read_text().strip() == "on"


def set_state(value):
    STATE_FILE.write_text(value)
    print(f"Giám sát chuột: {'BẬT' if value == 'on' else 'TẮT'}")


def describe(now):
    return f"{now:%H:%M:%S} — {WEEKDAYS[now.weekday()]} {now:%d/%m/%Y}"


def notify_ntfy(message):
    topic = os.environ.get("MOUSE_WATCH_NTFY")
    if not topic:
        return
    try:
        req = urllib.request.Request(
            f"https://ntfy.sh/{topic}",
            data=message.encode("utf-8"),
            headers={"Title": "Chuot vua di chuyen"},
        )
        urllib.request.urlopen(req, timeout=5)
    except Exception as exc:
        print(f"[LOI] Không gửi được ntfy: {exc}", file=sys.stderr, flush=True)


def run():
    read = make_position_reader()
    last_pos = read()
    last_move = 0.0
    was_on = None
    print(f"Đang chạy. Cooldown {COOLDOWN_SECONDS}s. Ctrl+C để thoát.", flush=True)
    while True:
        on = is_on()
        if on != was_on:
            print(f"[TRANGTHAI] Giám sát {'BẬT' if on else 'TẮT'} lúc {describe(datetime.now())}", flush=True)
            was_on = on
            last_pos = read()
        if on:
            pos = read()
            if abs(pos[0] - last_pos[0]) + abs(pos[1] - last_pos[1]) >= MIN_PIXELS:
                now_ts = time.time()
                # Chỉ báo khi chuột bắt đầu di chuyển lại sau ít nhất COOLDOWN giây đứng yên
                if now_ts - last_move >= COOLDOWN_SECONDS:
                    message = f"[CHUOT] Chuột di chuyển lúc {describe(datetime.now())}"
                    print(message, flush=True)
                    notify_ntfy(message)
                last_move = now_ts
                last_pos = pos
        time.sleep(POLL_SECONDS)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd in ("on", "off"):
        set_state(cmd)
    elif cmd == "status":
        print(f"Giám sát chuột: {'BẬT' if is_on() else 'TẮT'}")
    elif cmd == "run":
        try:
            run()
        except KeyboardInterrupt:
            pass
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
