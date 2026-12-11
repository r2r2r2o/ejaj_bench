"""Pełny przebieg warstwy jakości na atrapie serwera: odpowiedź dobierana PO TRESCI PROMPTU."""
import sys, threading, json, re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))))

from localbench.tasks import TASKS
from localbench.client import LLMClient
from localbench.config import ModelConfig, Settings
from localbench.quality import run_quality

FENCE={"code":"python","sql":"sql","cs":"csharp","postgres":"sql","kotlin":"kotlin",
       "c":"c","cpp":"cpp","java":"java","ts":"typescript","tf":"hcl","json":"json"}
BEZ_OGRODZENIA={"text"}   # proza: grader licza slowa albo kotwicza od pierwszego znaku
# Te same klucze, ktore wyjmuje test_0607: ich grader ocenia uklad podanego tekstu,
# wiec jakakolwiek oprawa kodu jest bledna niezaleznie od `kind`.
WYJATKI_KLUCZY={"instrukcje-h-liczba-od-tylu","instr-json","instr-format-tabela",
                "adv-h-srednia-z-niczego","algorytmika-h-zachlanne-nie-optymalne",
                "logika-u-zdanie-o-sobie","llm-json-out","fil-v-kwant-istnienie"}

def opakuj(t):
    # To samo rozstrzygniecie co w tests/test_0607_reference_answers_score_high.py.
    # Dawniej `.get(t.kind,"python")` — czyli „proza" i „nie mam pojecia" znaczyly
    # to samo, a ten skrypt (atrapa „wzorcowego" przebiegu) doklejal ogrodzenie
    # Pythona do 1648 odpowiedzi rejestru i potem nazywal rozjazd wynikami modelu.
    # Zmierzono 2026-12-11: 11 rozjazdow, wszystkie `kind="text"`, bez ogrodzenia
    # kazde 1,00 (log ~/triage0607-20261211T020857Z.log).
    s=(t.solution or "").strip()
    if s.lstrip().startswith("```"): return s
    if t.kind in BEZ_OGRODZENIA or t.key in WYJATKI_KLUCZY: return s
    fence=FENCE.get(t.kind)
    if fence is None:
        raise SystemExit(f"kind bez decyzji o ogrodzeniu: {t.kind!r} (zadanie {t.key})")
    return f"```{fence}\n{s}\n```"

# najdłuższy prompt wygrywa (prompt może być opakowany instrukcją czyszczenia kontekstu)
PARY=sorted(((t.prompt, opakuj(t)) for t in TASKS), key=lambda x: -len(x[0]))
NIETRA=(0)

class H(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(self, *a): pass
    def _json(self, obj, code=200):
        body=json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        global NIETRA
        NIETRA+=1
        return self._json({"status":"ok","n_ctx":4096,"model":"wzorzec"})
    def do_POST(self):
        global NIETRA
        n=int(self.headers.get("Content-Length",0))
        payload=json.loads(self.rfile.read(n) or b"{}")
        msgs=payload.get("messages",[])
        # bierzemy OSTATNIĄ wiadomość usera — tam jest treść zadania
        tresc=""
        for m in reversed(msgs):
            if m.get("role")=="user":
                tresc=m.get("content",""); break
        tekst=re.sub(r"\s+"," ",tresc).strip()
        odp=None
        for p,o in PARY:
            if re.sub(r"\s+"," ",p).strip()==tekst:
                odp=o; break
        if odp is None:   # awaryjnie: zawieranie
            for p,o in PARY:
                if re.sub(r"\s+"," ",p).strip() in tekst:
                    odp=o; break
        if odp is None:
            NIETRA+=1
            odp="(nie dopasowano promptu)"
        timings={"prompt_n":20,"predicted_n":10,"prompt_ms":50.0,"prompt_per_second":400.0,
                 "predicted_ms":200.0,"predicted_per_second":50.0}
        if payload.get("stream"):
            self.send_response(200)
            self.send_header("Content-Type","text/event-stream")
            self.send_header("Connection","close"); self.end_headers()
            for ch in ({"choices":[{"delta":{"content":odp[:20]}}]},
                       {"choices":[{"delta":{"content":odp[20:]},"finish_reason":"stop"}],
                        "timings":timings}):
                data=f"data: {json.dumps(ch, ensure_ascii=False)}\n\n".encode()
                self.wfile.write(data)
            self.wfile.write(b"data: [DONE]\n\n")
            self.close_connection=True
            return
        return self._json({"choices":[{"message":{"role":"assistant","content":odp},
                                       "finish_reason":"stop"}],
                           "usage":{"prompt_tokens":20,"completion_tokens":10},"timings":timings})

srv=ThreadingHTTPServer(("127.0.0.1",0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
url=f"http://127.0.0.1:{srv.server_address[1]}"
client=LLMClient(url); model=ModelConfig(name="wzorzec", base_url=url)
out=run_quality(client, model, Settings(), keys=[t.key for t in TASKS],
                concurrency=1, shuffle=False, progress=False)
srv.shutdown()
import os
os.makedirs('results', exist_ok=True)
with open('results/e2e.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False)
print("score:", out.get("score"), "max:", out.get("max"), "pct:", out.get("pct"))
print("nie dopasowano promptów:", NIETRA)
zle=[r for r in out['tasks'] if float(r.get('score') or 0) < 1.0-1e-9]
print("bez pełnego punktu:", len(zle), "/", len(out['tasks']))
