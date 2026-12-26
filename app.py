"""로컬 웹 프로토타입 및 Python 타깃 구성 API (표준 라이브러리만 사용)."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from pathlib import Path
import argparse, json
from plans import select_plan, validate_plans

WEB = Path(__file__).resolve().parent / "web"

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)
    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/api/plan":
            q = parse_qs(url.query)
            try:
                data = select_plan(q.get("purpose", ["date"])[0], q.get("age", ["20"])[0])
                status = 200
            except ValueError as exc:
                data, status = {"error":str(exc)}, 400
            payload = json.dumps(data, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type","application/json; charset=utf-8")
            self.send_header("Content-Length",str(len(payload)))
            self.send_header("Cache-Control","no-store")
            self.end_headers()
            self.wfile.write(payload)
            return
        super().do_GET()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    validate_plans()
    with ThreadingHTTPServer(("127.0.0.1",args.port),Handler) as server:
        print(f"ShortsMong 2.0: http://127.0.0.1:{args.port}", flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: pass

if __name__ == "__main__": main()
