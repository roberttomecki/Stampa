"""Lokalny serwer jednego pliku XDAT. Wymaga Pythona 3.9 lub nowszego."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re

HOST = "127.0.0.1"
NAME = "newActivation.xdat"
DEFAULT_FILE = Path(__file__).with_name(NAME)
DOWNLOAD = re.compile(r"/cgi-bin/WebObjects/nam\.woa/wo/[A-Za-z0-9_-]+/2\.5\.1\.1\.0")


class Handler(BaseHTTPRequestHandler):
    server_version = "LocalXDAT/1"
    sys_version = ""
    timeout = 8

    def log_message(self, format, *args):
        # Adres żądania może zawierać dane sesji.
        pass

    def log_request(self, code="-", size="-"):
        method = self.command if self.command in ("HEAD", "GET") else "INNE"
        print(f"{self.log_date_time_string()}  {method}  HTTP {code}", flush=True)

    def do_GET(self):
        port = self.server.server_port
        hosts = {f"{HOST}:{port}", f"localhost:{port}"}
        if port == 80:
            hosts.update({HOST, "localhost"})
        host = self.headers.get("Host", "").lower()
        origin = self.headers.get("Origin")
        if (host not in hosts or (origin and origin != "http://" + host)
                or self.headers.get("Sec-Fetch-Site") not in (None, "none", "same-origin")):
            self.send_error(403)
            return

        path = self.path.partition("?")[0]
        if path != "/" + NAME and not DOWNLOAD.fullmatch(path):
            self.send_error(404)
            return

        # Ścieżka z URL nigdy nie służy do wybierania pliku na dysku.
        try:
            data = self.server.xdat.read_bytes()
        except OSError:
            data = b""
        if not data:
            self.send_error(503, "XDAT unavailable")
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/xdat")
        self.send_header("Content-Disposition", "attachment;filename=" + NAME)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "private, no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.end_headers()
        if self.command == "GET":
            self.wfile.write(data)

    do_HEAD = do_GET


def create_server(file, port):
    server = ThreadingHTTPServer((HOST, port), Handler)
    server.xdat = file
    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plik", nargs="?", type=Path, default=DEFAULT_FILE)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("Port musi być w zakresie 1–65535.")
    file = args.plik.absolute()
    if file.suffix.lower() != ".xdat":
        parser.error("Wybierz plik z rozszerzeniem .xdat.")
    try:
        if not file.is_file() or file.stat().st_size == 0:
            parser.error(f"Brak pliku lub plik jest pusty. Sprawdź {file}")
        server = create_server(file, args.port)
    except OSError as exc:
        parser.error(str(exc))
    with server:
        print(f"Plik: {file}\nAdres: http://{HOST}:{server.server_port}/{NAME}", flush=True)
        print("Dostęp lokalny bez hasła. Zatrzymanie klawiszami Ctrl+C.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
