"""test_0723_etap25_lmstudio_v0_daje_prawdziwe_stats — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import http
from localbench.client import LLMClient
import os
import sys
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import pytest
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture()
def lmstudio_v0(monkeypatch):
    """Atrapa LM Studio z natywnym /api/v0 — z prawdziwym blokiem `stats`."""
    import json as _json
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    def tokenize(t):
        return max(1, round(len(t) / 3.2))

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _json(self, obj):
            b = _json.dumps(obj).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            if self.path.startswith("/api/v0/models"):
                return self._json({"data": [{"id": "m", "state": "loaded", "max_context_length": 8192}]})
            if self.path.startswith("/v1/models"):
                return self._json({"data": [{"id": "m"}]})
            self._json({"error": "Unexpected endpoint or method."})

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            body = _json.loads(self.rfile.read(n) or b"{}")
            if self.path.startswith("/api/v0/chat/completions"):
                ans = "Odpowiedź. " * 5
                return self._json({
                    "choices": [{"index": 0, "finish_reason": "stop",
                                 "message": {"role": "assistant", "content": ans}}],
                    "usage": {"prompt_tokens": 7, "completion_tokens": 33, "total_tokens": 40},
                    "stats": {"tokens_per_second": 42.5, "time_to_first_token": 0.123,
                              "generation_time": 1.234, "stop_reason": "eosFound"},
                })
            if self.path.startswith("/api/v0/tokenize"):
                return self._json({"tokens": list(range(tokenize(body.get("input", ""))))})
            self._json({"error": "Unexpected endpoint or method."})

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


def test_etap25_lmstudio_v0_daje_prawdziwe_stats(lmstudio_v0):
    """`/api/v0` zwraca tok/s i TTFT z silnika — nie szacunek z zegara klienta."""
    from localbench.client import LLMClient

    c = LLMClient(lmstudio_v0)
    assert c.lmstudio_v0() is True

    r = c.chat("m", [{"role": "user", "content": "test"}], max_tokens=32, temperature=0.0)
    assert r.out_tokens == 33                      # completion_tokens z usage
    assert r.decode_tps == 42.5                    # stats.tokens_per_second
    assert r.ttft_s == 0.123                       # stats.time_to_first_token
    assert r.raw_meta["tokens_estimated"] is False
    assert "api/v0" in r.raw_meta["throughput_source"]



def test_lmstudio_prefill_jest_wyliczany_przez_klienta_z_usage_i_ttft(lmstudio_v0):
    from localbench.client import LLMClient
    client = LLMClient(lmstudio_v0)
    assert client.lmstudio_v0()
    response = client.chat('m', [{'role': 'user', 'content': 'test'}], max_tokens=32)
    assert response.decode_tps == 42.5
    assert response.prefill_tps == pytest.approx(7 / .123)
    assert response.raw_meta['throughput_source'] == 'serwer (LM Studio /api/v0 stats)'


def test_puste_stats_v0_nadal_ma_etykiete_zrodla_ale_nie_ma_tok_s():
    import json
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_POST(self):
            self.rfile.read(int(self.headers.get('Content-Length', 0)))
            data = json.dumps({'choices': [{'message': {'content': 'fikcja'}, 'finish_reason': 'stop'}],
                               'usage': {'prompt_tokens': 7, 'completion_tokens': 3}, 'stats': {}}).encode()
            self.send_response(200); self.send_header('Content-Length', str(len(data)))
            self.end_headers(); self.wfile.write(data)
    srv = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=srv.serve_forever, daemon=True); thread.start()
    try:
        c = LLMClient(f'http://127.0.0.1:{srv.server_address[1]}'); c.use_v0 = True
        r = c.chat('m', [{'role': 'user', 'content': 'test'}], max_tokens=32)
        assert r.decode_tps is None and r.prefill_tps is None
        assert r.raw_meta['throughput_source'] == 'serwer (LM Studio /api/v0 stats)'
        assert r.raw_meta['throughput_metric_sources'] == {'prefill_tps': None, 'decode_tps': None}
    finally:
        srv.shutdown(); srv.server_close(); thread.join(timeout=5)


def test_lmstudio_deklaruje_osobno_pochodzenie_prefill_i_decode(lmstudio_v0):
    c = LLMClient(lmstudio_v0); c.use_v0 = True
    r = c.chat('m', [{'role': 'user', 'content': 'test'}])
    assert r.decode_tps == 42.5 and r.prefill_tps == pytest.approx(7 / .123)
    assert r.raw_meta['throughput_metric_sources'] == {
        'prefill_tps': 'lmstudio_usage_ttft', 'decode_tps': 'lmstudio_stats'}


@pytest.mark.parametrize('stats, expected', [
    ({}, ('prefill — tok/s', 'decode — tok/s', 'TTFT — s')),
    ({'tokens_per_second': 0, 'time_to_first_token': 0},
     ('prefill — tok/s', 'decode 0.0 tok/s', 'TTFT 0.00 s')),
])
def test_runner_nie_wypisuje_brakujacej_metryki_speed_jako_zero(stats, expected, monkeypatch, tmp_path, capsys):
    import json
    from localbench import runner, speed
    from localbench.config import ModelConfig, Settings
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def respond(self, obj):
            body = json.dumps(obj).encode()
            self.send_response(200); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            if self.path == '/api/v0/models': self.respond({'data': [{'id': 'fake', 'state': 'loaded'}]})
            elif self.path == '/v1/models': self.respond({'data': [{'id': 'fake'}]})
            elif self.path == '/health': self.respond({'status': 'ok'})
            else: self.respond({'error': 'unsupported'})
        def do_POST(self):
            self.rfile.read(int(self.headers['Content-Length']))
            self.respond({'choices': [{'message': {'content': 'gotowe'}, 'finish_reason': 'stop'}],
                          'usage': {'prompt_tokens': 7, 'completion_tokens': 3}, 'stats': stats})
    class Sampler:
        def start(self): pass
        def stop(self): return {'cpu_pct_median': None, 'rss_mb_max': None}
    srv = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=srv.serve_forever, daemon=True); thread.start()
    try:
        monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
        monkeypatch.setattr(runner, '_task_set_version', lambda: {})
        monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
        model = ModelConfig(name='fake', base_url=f'http://127.0.0.1:{srv.server_address[1]}')
        result = runner.run_all([model], Settings(), ['speed'], str(tmp_path),
                                speed_prompt='krotki', speed_runs=1, quiet=False)
        stdout = capsys.readouterr().out
        assert all(text in stdout for text in expected), stdout
        values = result['models'][0]['speed']['summary']
        assert values['prefill_tps'] is None
        assert values['decode_tps'] == stats.get('tokens_per_second')
        assert values['ttft_s'] == stats.get('time_to_first_token')
        stored = json.loads(next(tmp_path.glob('bench-*.json')).read_text(encoding='utf-8'))
        assert stored['models'][0]['speed']['summary'] == values
    finally:
        srv.shutdown(); srv.server_close(); thread.join(timeout=5)


def test_v0_run_all_zapisuje_odrebne_zrodla_speed_i_raport(lmstudio_v0, monkeypatch, tmp_path):
    import json
    from localbench import runner, speed
    from localbench.config import ModelConfig, Settings
    class Sampler:
        def start(self): pass
        def stop(self): return {'cpu_pct_median': None, 'rss_mb_max': None}
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    monkeypatch.setattr(runner, '_task_set_version', lambda: {})
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    model = ModelConfig(name='fake', base_url=lmstudio_v0)
    result = runner.run_all([model], Settings(), ['speed'], str(tmp_path),
                            speed_prompt='krotki', speed_runs=1, quiet=True)
    assert result['models'][0]['speed']['summary']['decode_tps'] == 42.5
    stored = json.loads(next(tmp_path.glob('bench-*.json')).read_text(encoding='utf-8'))
    prompt = stored['models'][0]['speed']['prompts']['krotki']
    assert prompt['prefill_tps'] == pytest.approx(7 / .123)
    assert prompt['throughput_metric_sources'] == {'prefill_tps': 'lmstudio_usage_ttft',
                                                    'decode_tps': 'lmstudio_stats'}
    assert prompt['runs'][0]['throughput_metric_sources'] == prompt['throughput_metric_sources']
    report = next(tmp_path.glob('raport-*.md')).read_text(encoding='utf-8')
    assert 'iloraz usage/TTFT' in report and 'LM Studio stats' in report
