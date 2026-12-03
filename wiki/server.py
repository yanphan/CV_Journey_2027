"""Server nhỏ cho wiki: phục vụ index.html và lưu tiến độ ôn thẻ vào SQLite.

Chạy:  python server.py            (mặc định cổng 8000)
       python server.py 8080       (đổi cổng)
Rồi mở http://localhost:8000 trên máy tính, hoặc địa chỉ LAN in ra trên điện thoại
(điện thoại phải dùng chung Wi-Fi với máy tính).

Chỉ dùng thư viện chuẩn của Python, không cần cài thêm gì.
"""
import json
import socket
import sqlite3
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

WIKI_DIR = Path(__file__).resolve().parent
DB_PATH = WIKI_DIR / "tien-do-on.db"
_lock = threading.Lock()  # SQLite + nhiều luồng: ghi tuần tự cho chắc


def db():
    con = sqlite3.connect(DB_PATH)
    con.execute(
        "CREATE TABLE IF NOT EXISTS cards ("
        " id TEXT PRIMARY KEY, box INTEGER NOT NULL, due TEXT NOT NULL,"
        " updated TEXT NOT NULL DEFAULT (datetime('now','localtime')))"
    )
    return con


class Handler(SimpleHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        # Không cache data.js / index.html để build xong là thấy trang mới ngay
        if not self.path.startswith("/api/"):
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_GET(self):
        if self.path == "/api/cards":
            with _lock, db() as con:
                rows = con.execute("SELECT id, box, due FROM cards").fetchall()
            return self._json(200, {i: {"box": b, "due": d} for i, b, d in rows})
        return super().do_GET()

    def do_POST(self):
        # Body: {"<card id>": {"box": 2, "due": "2026-12-06"}, ...}  (chỉ các thẻ vừa đổi)
        if self.path != "/api/cards":
            return self._json(404, {"error": "not found"})
        try:
            n = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(n) or b"{}")
            rows = [(k, int(v["box"]), str(v["due"])) for k, v in data.items()]
        except Exception as e:  # dữ liệu hỏng thì báo lỗi, không ghi bừa
            return self._json(400, {"error": str(e)})
        with _lock, db() as con:
            con.executemany(
                "INSERT INTO cards(id, box, due) VALUES(?,?,?) "
                "ON CONFLICT(id) DO UPDATE SET box=excluded.box, due=excluded.due,"
                " updated=datetime('now','localtime')",
                rows,
            )
        return self._json(200, {"saved": len(rows)})

    def log_message(self, fmt, *args):
        if "/api/" in (args[0] if args else ""):
            super().log_message(fmt, *args)


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))  # không gửi gì, chỉ để biết card mạng nào đang dùng
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    db().close()
    srv = ThreadingHTTPServer(("0.0.0.0", port), partial(Handler, directory=str(WIKI_DIR)))
    ip = lan_ip()
    print(f"Wiki đang chạy. Tiến độ ôn lưu ở: {DB_PATH}")
    print(f"  Máy tính : http://localhost:{port}")
    if ip:
        print(f"  Điện thoại (cùng Wi-Fi): http://{ip}:{port}")
    print("Nhấn Ctrl+C để tắt.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
