"""Atrapa LM Studio: OpenAI-compatible, BEZ /props, /completion ani timings.

Służy tylko do sprawdzenia, co harness zrobi z serwerem, który nie jest llama-serverem.
"""
import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

MODEL = "bielik-4.5b-v3.0-instruct"
ALSO = ["sage-a1.5", "qwen3.5-4b", "qwen3.5-9b-coder", "qwen3-coder-30b-a3b-instruct"]
# jak w LM Studio: usage przychodzi TYLKO gdy klient poprosi (stream_options) albo wcale
SEND_USAGE = True


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.rstrip("/") == "/api/v0/models":
            return self._json(200, {"data": [{"id": MODEL, "type": "llm", "state": "loaded",
                                              "max_context_length": 32768}]})
        if self.path.rstrip("/") == "/v1/models":
            return self._json(200, {"object": "list", "data":
                [{"id": m, "object": "model", "owned_by": "organization_owner"} for m in [MODEL] + ALSO]})
        # TAK ZACHOWUJE SIĘ LM STUDIO: nieznany endpoint => 200 (nie 404!)
        return self._json(200, {"error": f"Unexpected endpoint or method. "
                                         f"(GET {self.path}). Returning 200 anyway"})

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        payload = json.loads(self.rfile.read(n) or b"{}")
        # LM Studio: /api/v0/models daje metadane; /props nie istnieje
        if self.path.rstrip("/").endswith("/chat/completions"):
            if payload.get("model") != MODEL:
                return self._json(400, {"error": {"message": f"model '{payload.get('model')}' not found"}})
            answer = "Wynik: 43"
            if payload.get("stream"):
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Transfer-Encoding", "chunked")
                self.end_headers()
                for i, tok in enumerate(["Wynik", ":", " 43"]):
                    chunk = json.dumps({"choices": [{"delta": {"content": tok}, "index": 0}]})
                    data = f"data: {chunk}\n\n".encode()
                    self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
                    self.wfile.flush()
                    time.sleep(0.005)
                # usage w ostatnim chunku tylko gdy klient o nie poprosił
                if not payload.get("stream_options", {}).get("include_usage"):
                    self.wfile.write(b"0\r\n\r\n"); self.wfile.flush(); return
                last = json.dumps({"choices": [], "usage": {"prompt_tokens": 26,
                                                           "completion_tokens": 3,
                                                           "total_tokens": 29}})
                data = f"data: {last}\n\n".encode()
                self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
                self.wfile.flush()
                done = b"data: [DONE]\n\n"
                self.wfile.write(b"%x\r\n%s\r\n" % (len(done), done))
                self.wfile.write(b"0\r\n\r\n")
                self.wfile.flush()
                return
            return self._json(200, {
                "id": "chatcmpl-1", "object": "chat.completion", "model": MODEL,
                "choices": [{"index": 0, "message": {"role": "assistant", "content": answer},
                             "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 26, "completion_tokens": 4, "total_tokens": 30},
            })
        # TAK ZACHOWUJE SIĘ LM STUDIO: nieznany endpoint => 200 (nie 404!)
        return self._json(200, {"error": f"Unexpected endpoint or method. "
                                         f"(POST {self.path}). Returning 200 anyway"})


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 1234), H).serve_forever()
