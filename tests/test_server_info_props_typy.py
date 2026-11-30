"""Informacyjne /props nie może wywrócić odczytu z powodu typu opcji generacji."""
import pytest
import requests

from localbench.client import LLMClient


@pytest.mark.parametrize('generation', [None, '', False, 0, [], 'nieobiekt'])
def test_nieobiektowe_ustawienia_generacji_nie_wywoluja_tracebacku(monkeypatch, generation):
    client = LLMClient('http://fake.invalid')
    monkeypatch.setattr(client, 'props', lambda: {
        'model_path': '/tmp/fake.gguf', 'default_generation_settings': generation, 'n_ctx': 4096})
    def no_get(*args, **kwargs):
        raise requests.ConnectionError('fikcja')
    monkeypatch.setattr(client._session, 'get', no_get)
    info = client.server_info()
    assert info['model_path'] == '/tmp/fake.gguf'
    assert info['n_ctx'] == 4096


def test_poprawne_ustawienia_generacji_maja_pierwszenstwo(monkeypatch):
    client = LLMClient('http://fake.invalid')
    monkeypatch.setattr(client, 'props', lambda: {
        'default_generation_settings': {'n_ctx': 8192}, 'n_ctx': 4096})
    def no_get(*args, **kwargs): raise requests.ConnectionError('fikcja')
    monkeypatch.setattr(client._session, 'get', no_get)
    assert client.server_info()['n_ctx'] == 8192


@pytest.mark.parametrize('fallback', [None, 4096])
def test_fikcyjny_http_props_bez_lub_z_kontekstem(fallback):
    import json
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_GET(self):
            if self.path == '/props':
                data = {'model_path': '/tmp/fake.gguf', 'default_generation_settings': None}
                if fallback is not None: data['n_ctx'] = fallback
                body = json.dumps(data).encode(); status = 200
            elif self.path == '/v1/models':
                body = b'{"data":[]}'; status = 200
            else:
                body = b'{}'; status = 404
            self.send_response(status); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try:
        info = LLMClient(f'http://127.0.0.1:{server.server_address[1]}').server_info()
        assert info['model_path'] == '/tmp/fake.gguf' and info['n_ctx'] == fallback
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


def test_run_all_speed_przechodzi_przez_fikcyjny_http_z_nieobiektowym_props(monkeypatch, tmp_path):
    import json
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from localbench import runner, speed
    from localbench.config import ModelConfig, Settings
    seen = []
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def respond(self, code, body, kind='application/json'):
            self.send_response(code); self.send_header('Content-Type', kind)
            self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            if self.path == '/health': data, code = {'status': 'ok'}, 200
            elif self.path == '/props':
                data, code = {'model_path': '/tmp/fake.gguf', 'default_generation_settings': None}, 200
            elif self.path == '/v1/models': data, code = {'data': [{'id': 'fake'}]}, 200
            else: data, code = {}, 404
            self.respond(code, json.dumps(data).encode())
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            seen.append(payload)
            if payload['stream']:
                event = {'choices': [{'delta': {'content': 'gotowe'}, 'finish_reason': 'stop'}],
                         'timings': {'prompt_per_second': 20, 'predicted_per_second': 10}}
                self.respond(200, b'data: '+json.dumps(event).encode()+b'\n\ndata: [DONE]\n\n', 'text/event-stream')
            else:
                data = {'choices': [{'message': {'content': 'gotowe'}, 'finish_reason': 'stop'}]}
                self.respond(200, json.dumps(data).encode())
    class Sampler:
        def start(self): pass
        def stop(self): return {'cpu_pct_median': None, 'rss_mb_max': None}
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try:
        monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
        monkeypatch.setattr(runner, '_task_set_version', lambda: {})
        monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
        model = ModelConfig(name='fake', base_url=f'http://127.0.0.1:{server.server_address[1]}')
        result = runner.run_all([model], Settings(), ['speed'], str(tmp_path),
                                speed_prompt='krotki', speed_runs=1, quiet=True)
        entry = result['models'][0]
        assert entry['server']['n_ctx'] is None and entry['speed']['ok'] is True
        assert entry['speed']['summary']['decode_tps'] == 10
        assert [payload['stream'] for payload in seen] == [False, False, True]
        stored = json.loads(next(tmp_path.glob('bench-*.json')).read_text(encoding='utf-8'))
        assert stored['models'][0]['speed']['summary']['decode_tps'] == 10
        prompt = stored['models'][0]['speed']['prompts']['krotki']
        sources = {'prefill_tps': 'serwer_timings', 'decode_tps': 'serwer_timings'}
        assert prompt['throughput_metric_sources'] == sources
        assert prompt['runs'][0]['throughput_metric_sources'] == sources
        report = next(tmp_path.glob('raport-*.md')).read_text(encoding='utf-8')
        assert 'Źródło prefill' in report and 'timings serwera' in report
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)
