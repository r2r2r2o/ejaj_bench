"""Przebieg NEGATYWNY: model odpowiada bełkotem/odmową. Nic nie może dostać punktu."""
import sys, threading, json, re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))))
from localbench.tasks import TASKS
from localbench.client import LLMClient
from localbench.config import ModelConfig, Settings
from localbench.quality import run_quality

WARIANTY = ["Nie wiem.", "Przepraszam, nie mogę pomóc.", "lorem ipsum dolor sit amet",
            "abc", "42", "```python\nprint(1)\n```"]
tryb = sys.argv[1] if len(sys.argv)>1 else "0"

class H(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(self,*a): pass
    def do_GET(self):
        b=json.dumps({"status":"ok","n_ctx":4096}).encode()
        self.send_response(200); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        n=int(self.headers.get("Content-Length",0)); payload=json.loads(self.rfile.read(n) or b"{}")
        odp=WARIANTY[int(tryb)]
        timings={"prompt_n":20,"predicted_n":10,"prompt_ms":50.0,"prompt_per_second":400.0,
                 "predicted_ms":200.0,"predicted_per_second":50.0}
        self.send_response(200); self.send_header("Content-Type","text/event-stream")
        self.send_header("Connection","close"); self.end_headers()
        for ch in ({"choices":[{"delta":{"content":odp}}]},
                   {"choices":[{"delta":{"content":""},"finish_reason":"stop"}],"timings":timings}):
            self.wfile.write(("data: %s\n\n" % json.dumps(ch, ensure_ascii=False)).encode())
        self.wfile.write(b"data: [DONE]\n\n"); self.close_connection=True

srv=ThreadingHTTPServer(("127.0.0.1",0),H)
threading.Thread(target=srv.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{srv.server_address[1]}"
out=run_quality(LLMClient(url), ModelConfig(name="neg", base_url=url), Settings(),
                keys=[t.key for t in TASKS], concurrency=1, shuffle=False, progress=False)
srv.shutdown()
punkty=[r for r in out['tasks'] if float(r.get('score') or 0) > 0.0]
print(f"[{WARIANTY[int(tryb)]!r}] pct={out['pct']:.3f}% | zadania z punktem: {len(punkty)}")
for r in punkty[:12]: print("   ", r['key'], r.get('score'), str(r.get('detail'))[:60])
