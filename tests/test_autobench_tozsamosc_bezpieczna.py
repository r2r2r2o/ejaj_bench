"""Trójstanowa identyfikacja: atrapy HTTP i procesów; bez prawdziwych modeli."""
import json
from types import SimpleNamespace

import pytest
import requests

from localbench import autobench as a
from localbench.config import Settings


class Response:
    def __init__(self, payload, ok=True):
        self.ok = ok
        self.status_code = 200 if ok else 500
        self.payload = payload
    def json(self):
        if isinstance(self.payload, Exception):
            raise self.payload
        return self.payload


@pytest.mark.parametrize('served,target,expected', [
    ('/models/A.gguf', '/models/A.gguf', True),
    ('C:\\models\\A.gguf', 'C:\\models\\A.gguf', True),
    ('C:/models/A.gguf', 'C:\\models\\A.gguf', None),
    ('\\\\server\\share\\A.gguf', '\\\\server\\share\\A.gguf', True),
    ('\\models\\A.gguf', '\\models\\A.gguf', None),
    ('/models/back\\slash.gguf', '/models/back\\slash.gguf', None),
    ('/other/A.gguf', '/models/A.gguf', None),
    ('/models/a.gguf', '/models/A.gguf', None),
    ('/models/B.gguf', '/models/A.gguf', False),
    ('A.gguf', '/models/A.gguf', None),
    ('/models/A.gguf', 'models/A.gguf', None),
    ('/models/A.gguf', '/models/../models/A.gguf', None),
    ('/models/A.gguf', '/models/A.gguf\x00', None),
    ('', '/models/A.gguf', None),
    (42, '/models/A.gguf', None),
])
def test_stan_sciezek(monkeypatch, served, target, expected):
    monkeypatch.setattr(requests, 'get', lambda *args, **kw: Response({'model_path': served}))
    assert a._server_has_model('http://fake', target) is expected


@pytest.mark.parametrize('payload,ok', [(None, True), ([], True), ('text', True),
    (4, True), (True, True), ({}, True), ({'model_path': '/models/A.gguf'}, False),
    (ValueError('invalid JSON'), True)])
def test_niepoprawna_odpowiedz_jest_nieznana(monkeypatch, payload, ok):
    monkeypatch.setattr(requests, 'get', lambda *args, **kw: Response(payload, ok))
    assert a._server_has_model('http://fake', '/models/A.gguf') is None


def test_nieznana_awaria_polaczenia_i_brak_serwera(monkeypatch):
    def fail(*args, **kw): raise requests.ConnectionError('fake')
    monkeypatch.setattr(requests, 'get', fail)
    assert a._server_has_model('http://fake', '/models/A.gguf') is None
    assert a._server_has_model(None, '/models/A.gguf') is False


def test_nieznana_tozsamosc_pomija_start_i_benchmark_oraz_zapisuje_blad(monkeypatch, tmp_path):
    model = SimpleNamespace(stem='A', path='/models/A.gguf', parent='', is_moe=False,
                            shards=[], parse_error=None, size_gb=1, arch='fake')
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    monkeypatch.setattr(a, 'find_ggufs', lambda _: [model])
    monkeypatch.setattr(a, 'derive_params', lambda *args, **kw: Params())
    monkeypatch.setattr(a, '_scan_running_servers', lambda: 'http://fake')
    monkeypatch.setattr(requests, 'get', lambda *args, **kw:
                        Response({'model_path': '/other/A.gguf'}))
    def forbidden(*args, **kw): pytest.fail('nie można uruchomić procesu ani benchmarku')
    monkeypatch.setattr(a, 'start_server', forbidden)
    monkeypatch.setattr(a, '_bench_existing', forbidden)
    monkeypatch.setattr(a, 'free_port', forbidden)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    out = tmp_path / 'out'
    result = a.autobench(str(tmp_path), None, 'fake', ['quality'], str(out), Settings())
    entry = result['models'][0]
    assert entry['quality'] is None
    assert entry['config']['file'] == '/models/A.gguf'
    assert 'tożsamości' in entry['errors'][0]
    saved = json.loads(next(out.glob('bench-autobench-*.json')).read_text(encoding='utf8'))
    assert saved['models'] == result['models']


def test_trzy_modele_w_jednym_przebiegu(monkeypatch, tmp_path):
    import yaml
    paths = ['/models/A.gguf', '/models/B.gguf', '/other/A.gguf']
    found = [SimpleNamespace(stem=n, path=path, parent='', is_moe=False,
                            shards=[], parse_error=None, size_gb=1, arch='fake', meta_name='')
             for n, path in zip(['A', 'B', 'C'], paths)]
    class Params:
        reasons = []
        ctx = 4096
        def as_text(self): return 'fake'
        def to_flags(self): return []
    class Proc:
        pid = 123
        def poll(self): return 0
    class Client:
        def __init__(self, *args, **kw): pass
        def server_info(self): return {}
    monkeypatch.setattr(a, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(a, 'derive_params', lambda *args, **kw: Params())
    monkeypatch.setattr(a, '_scan_running_servers', lambda: 'http://fake')
    monkeypatch.setattr(requests, 'get', lambda *args, **kw:
                        Response({'model_path': '/models/A.gguf'}))
    monkeypatch.setattr(a, 'free_port', lambda *_: 12345)
    started = []
    def start(binary, path, port, flags, extras):
        started.append(path)
        return Proc(), '/fake/log', []
    monkeypatch.setattr(a, 'start_server', start)
    monkeypatch.setattr(a, 'wait_healthy', lambda *args, **kw: (True, None))
    monkeypatch.setattr(a, 'stop_server', lambda *args, **kw: None)
    monkeypatch.setattr(a, 'LLMClient', Client)
    monkeypatch.setattr(a, '_probe', lambda *args: (True, None))
    calls = []
    def bench(path, *args):
        config = yaml.safe_load(open(path, encoding='utf8'))['models'][0]
        calls.append((config['name'], config['base_url']))
        return {'name': config['name'], 'config': config, 'speed': None, 'swe': None,
                'quality': None, 'errors': [], 'timings': {'total_s': 0}}
    monkeypatch.setattr(a, 'run_one_bench', bench)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = a.autobench(str(tmp_path), None, 'fake', ['quality'], str(tmp_path / 'out'), Settings())
    assert calls == [('A', 'http://fake'), ('B', 'http://127.0.0.1:12345')]
    assert started == ['/models/B.gguf']
    assert [m['name'] for m in result['models']] == ['A', 'B', 'C']
    assert [bool(m['errors']) for m in result['models']] == [False, False, True]


def test_restart_loaded_omija_skan_i_kontrole(monkeypatch, tmp_path):
    model = SimpleNamespace(stem='A', path='/models/A.gguf', parent='', is_moe=False,
                            shards=[], parse_error=None, size_gb=1, arch='fake')
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    class Proc:
        pid = 123
        def poll(self): return 0
    monkeypatch.setattr(a, 'find_ggufs', lambda _: [model])
    monkeypatch.setattr(a, 'derive_params', lambda *args, **kw: Params())
    def forbidden(*args, **kw): pytest.fail('restart-loaded nie powinien skanować')
    monkeypatch.setattr(a, '_scan_running_servers', forbidden)
    monkeypatch.setattr(a, '_server_has_model', forbidden)
    monkeypatch.setattr(a, 'free_port', lambda *_: 12345)
    started = []
    monkeypatch.setattr(a, 'start_server', lambda *args: (started.append(args[1]) or Proc(), '/fake/log', []))
    monkeypatch.setattr(a, 'wait_healthy', lambda *args, **kw: (False, 'fake awaria'))
    monkeypatch.setattr(a, 'stop_server', lambda *args, **kw: None)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = a.autobench(str(tmp_path), None, 'fake', ['quality'], str(tmp_path / 'out'),
                         Settings(), skip_loaded=False)
    assert started == ['/models/A.gguf']
    assert result['models'][0]['errors'] == ['fake awaria']


def test_http_lokalny_nie_jest_serwerem_modelu():
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    class Handler(BaseHTTPRequestHandler):
        status = 200
        body = b'{"model_path":"/models/A.gguf"}'
        def log_message(self, *args): pass
        def do_GET(self):
            self.send_response(self.status)
            self.send_header('Content-Length', str(len(self.body)))
            self.end_headers()
            self.wfile.write(self.body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f'http://127.0.0.1:{server.server_address[1]}'
        assert a._server_has_model(url, '/models/A.gguf') is True
        assert a._server_has_model(url, '/other/A.gguf') is None
        assert a._server_has_model(url, '/models/B.gguf') is False
        Handler.status = 500
        assert a._server_has_model(url, '/models/A.gguf') is None
        Handler.status = 200
        Handler.body = b'[]'
        assert a._server_has_model(url, '/models/A.gguf') is None
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_cli_z_blednym_modelem_nadal_zwraca_zero_jako_charakterystyka(monkeypatch, tmp_path):
    from localbench import cli
    result = {'models': [{'name': 'A', 'errors': ['Nie można ustalić tożsamości']}], 'meta': {}}
    calls = []
    monkeypatch.setattr(a, 'autobench', lambda **kwargs: (calls.append(kwargs) or result))
    rc = cli.main(['autobench', '--models-dir', str(tmp_path), '--llama-server', 'fake',
                   '--layers', 'quality', '--output', str(tmp_path / 'out')])
    assert len(calls) == 1
    assert rc == 0  # Informacja, nie rekomendacja dla systemów automatyzujących.


def test_skan_wybiera_pierwszy_endpoint_z_odpowiedzia_ok(monkeypatch):
    seen = []
    def get(url, timeout, allow_redirects):
        assert allow_redirects is False
        seen.append(url)
        return Response({}, ok=':8081/' in url or ':8082/' in url)
    monkeypatch.setattr(requests, 'get', get)
    assert a._scan_running_servers(range(8080, 8083)) == 'http://127.0.0.1:8081'
    assert seen == ['http://127.0.0.1:8080/props', 'http://127.0.0.1:8081/props']


def test_przekierowanie_props_nie_potwierdza_tozsamosci_ani_nie_jest_sledzone():
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    seen = []
    class Handler(BaseHTTPRequestHandler):
        use_location = False
        def log_message(self, *args): pass
        def do_GET(self):
            seen.append(self.path)
            body = b'{"model_path":"/models/A.gguf"}'
            self.send_response(302 if self.path == '/props' else 200)
            if self.path == '/props' and self.use_location:
                self.send_header('Location', '/redirected')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f'http://127.0.0.1:{server.server_address[1]}'
        assert a._server_has_model(url, '/models/A.gguf') is None
        assert seen == ['/props']
        seen.clear()
        Handler.use_location = True
        assert a._server_has_model(url, '/models/A.gguf') is None
        assert seen == ['/props']
        seen.clear()
        assert a._scan_running_servers(range(server.server_address[1], server.server_address[1] + 1)) == url
        assert seen == ['/props']
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
