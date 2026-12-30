"""Run the three clients against temporary loopback fixtures. No account required."""
import json
import os
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class Fixture(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        self.server.hits += 1
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert self.path == "/v1/chat/completions"
        assert self.headers.get("Authorization") == "Bearer local-fixture"
        assert self.headers.get_content_type() == "application/json"
        assert body == {"model": self.server.model,
                        "messages": [{"role": "user", "content": "What is a GPU? Answer in one sentence."}]}
        self.send_response(self.server.status)
        if self.server.status == 307:
            self.send_header("Location", "/unexpected")
        if self.server.served:
            self.send_header("X-Saylek-Served-Model", self.server.served)
        self.end_headers()
        self.wfile.write(json.dumps({"choices": [{"message": {"content": self.server.answer}}]}).encode())


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp, HTTPServer(("127.0.0.1", 0), Fixture) as server:
        target = f"http://127.0.0.1:{server.server_port}"
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            for tool, ext in [("python3", "py"), ("node", "mjs"), ("bash", "sh")]:
                filename = "first_reply." + ext
                source = (root / filename).read_text()
                assert source.count("https://api.saylek.com/v1/chat/completions") == 1
                (Path(tmp) / filename).write_text(source.replace("https://api.saylek.com", target))
                for model, status, served, answer in [
                    ("demo:1", 200, None, "ok"), ("Coder", 200, "one%3A1", "ok"),
                    ("Coder", 200, "two%3A2", "ok"), ("Coder", 401, None, "bad"),
                    ("Coder", 307, None, "bad"), ("Coder", 200, None, ""),
                    ("", 200, None, "bad"), ("missing-key", 200, None, "bad"),
                    ("Coder", 429, None, "busy"), ("Coder", 503, None, "unavailable"),
                ]:
                    server.hits = 0
                    server.status, server.served = status, served
                    server.model, server.answer = model, answer
                    result = subprocess.run([tool, filename], env={
                        "PATH": os.environ["PATH"], "HOME": tmp, "SAYLEK_MODEL": model,
                        "SAYLEK_API_KEY": "" if model == "missing-key" else "local-fixture"}, cwd=tmp, capture_output=True, timeout=8)
                    assert b"local-fixture" not in result.stdout + result.stderr
                    assert server.hits == int(bool(model) and model != "missing-key"), (tool, status, server.hits)
                    if status == 200 and answer == "ok":
                        assert result.returncode == 0, (tool, status, result.stderr)
                        expected = served if ext == "sh" or not served else served.replace("%3A", ":")
                        assert json.loads(result.stdout) == {"answer": answer, "served_model": expected}
                    else:
                        assert result.returncode != 0, (tool, status, model)
                print(tool, "passed 10 local cases")
        finally:
            server.shutdown()
            thread.join()


if __name__ == "__main__":
    run()
