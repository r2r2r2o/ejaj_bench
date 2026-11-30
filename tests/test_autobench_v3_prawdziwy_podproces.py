"""Autobench i podprocesy CLI z lokalną atrapą HTTP, bez prawdziwych modeli."""
import csv
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

import pytest

from localbench import autobench
from localbench.config import Settings


@pytest.mark.parametrize('mode', ['api-default', 'api-forwarded', 'cli-parent',
    pytest.param('api-raw-path', marks=pytest.mark.skipif(__import__('os').name == 'nt',
        reason='testuje odwrotny ukośnik jako znak nazwy pliku POSIX'))])
def test_autobench_podprocesy_v3_i_eksport_na_fikcyjnym_http(monkeypatch, tmp_path, mode):
    requests_seen = []
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def send_body(self, status, body, content_type='application/json'):
            self.send_response(status)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def do_GET(self):
            if self.path == '/health':
                self.send_body(200, b'{"status":"ok"}')
            elif self.path == '/v1/models':
                self.send_body(200, b'{"data":[]}')
            else:
                self.send_body(404, b'{}')
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            system = payload['messages'][0]['content']
            model = payload['model']
            if system.startswith('LOCALBENCH_V3_CHANNEL_A'):
                stage = 'A'
                value = 43 if model == 'A' else 999
                text = json.dumps({'wynik': value, 'pewnosc': 0.8})
            elif system.startswith('LOCALBENCH_V3_SELF_GRADE'):
                stage = 'self'
                text = '{"ocena_1":80,"ocena_2":80,"ocena_3":80}'
            elif len(payload['messages']) == 1:
                stage = 'warmup'
                text = 'gotowe'
            else:
                stage = 'B'
                text = 'Wynik: 43' if model == 'A' else 'Wynik: 999'
            requests_seen.append((model, stage, payload.get('cache_prompt'),
                                  payload.get('temperature'), payload.get('seed')))
            if payload.get('stream'):
                chunks = [ {'choices':[{'delta':{'content':text}}]},
                           {'choices':[{'delta':{},'finish_reason':'stop'}]} ]
                body = ''.join('data: ' + json.dumps(c) + '\n\n' for c in chunks).encode() + b'data: [DONE]\n\n'
                self.send_body(200, body, 'text/event-stream')
            else:
                body = json.dumps({'choices':[{'message':{'content':text},'finish_reason':'stop'}]}).encode()
                self.send_body(200, body)

    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f'http://127.0.0.1:{server.server_address[1]}'
    found = [SimpleNamespace(stem=n, path=f'/fikcja/{n}.gguf', parent='', is_moe=False,
                             shards=[], parse_error=None, size_gb=1, arch='fake') for n in ('A', 'B')]
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    monkeypatch.setattr(autobench, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(autobench, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(autobench, 'free_port', lambda *_: 12345)
    monkeypatch.setattr(autobench, '_scan_running_servers', lambda: url)
    monkeypatch.setattr(autobench, '_server_has_model', lambda *a: True)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    for name in ('BENCH_TIMEOUT', 'BENCH_TEMPERATURE', 'BENCH_SEED', 'BENCH_MAX_TOKENS',
                 'BENCH_ANSWER_CHARS', 'BENCH_RESULTS_DIR', 'BENCH_SWE_STEPS', 'BENCH_SWE_TEST_TIMEOUT'):
        monkeypatch.delenv(name, raising=False)
    try:
        out = tmp_path / 'out'
        import shlex
        settings_file = tmp_path / ("settings\\ o'config.yaml" if mode == 'api-raw-path'
                                    else 'settings config.yaml')
        settings_file.write_text('temperature: 0.37\nseed: 13\n')
        args = ['--task', 'basic-dodawanie', '--no-shuffle', '--quiet']
        if mode == 'api-forwarded':
            args += ['--settings-file', shlex.quote(str(settings_file))]
        if mode == 'api-raw-path':
            args += ['--settings-file', str(settings_file)]
        if mode == 'cli-parent':
            from localbench import cli
            rc = cli.main(['autobench', '--models-dir', str(tmp_path), '--llama-server', 'fake-binary',
                           '--layers', 'quality', '--output', str(out), '--settings-file', str(settings_file),
                           '--bench-args', *args])
            assert rc == 0
            result = json.loads(next(out.glob('bench-autobench-*.json')).read_text(encoding='utf-8'))
        else:
            result = autobench.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                                         str(out), Settings(temperature=0.37, seed=13), skip_loaded=True,
                                         bench_args=args)
        assert [m['name'] for m in result['models']] == ['A', 'B']
        assert [m['quality']['tasks'][0]['score'] for m in result['models']] == [1, 0]
        assert [m['quality']['tasks'][0]['self_grade_pct'] for m in result['models']] == [80, 80]
        assert all(m['quality']['tasks'][0]['self_grade_weight_in_ranking'] == 0 for m in result['models'])
        assert all(m['config']['base_url'] == url for m in result['models'])
        assert [(n, stage, cache) for n, stage, cache, _, _ in requests_seen] == [
            (n, stage, False) for n in ('A', 'B') for stage in ('warmup', 'B', 'A', 'self')]
        # Obiekt Settings przekazany przez API nadal nie jest serializowany do dziecka.
        # Przypadki z jawnym plikiem pokazują skutki API i rodzica CLI.
        assert result['meta']['settings']['temperature'] == 0.37
        assert result['meta']['settings']['seed'] == 13
        expected = (0.0, 42) if mode == 'api-default' else (0.37, 13)
        assert [(temperature, seed) for _, stage, _, temperature, seed in requests_seen if stage == 'B'] == [
            expected, expected]
        merged = next(out.glob('bench-autobench-*.json'))
        assert json.loads(merged.read_text(encoding='utf-8')) == result
        report = next(out.glob('raport-autobench-*.md')).read_text(encoding='utf-8')
        assert 'Ustawienia rodzica autobench' in report
        assert f'| A | {expected[0]} | {expected[1]} | deklarowana pełna |' in report
        assert f'| B | {expected[0]} | {expected[1]} | deklarowana pełna |' in report
        assert '| A | null |' in report and '| B | null |' in report
        with next(out.glob('szczegoly-*.csv')).open(encoding='utf-8-sig', newline='') as f:
            rows = list(csv.DictReader(f, delimiter=';'))
        assert {row['model'] for row in rows} == {'A', 'B'}
        assert len(list((out / 'przebiegi').glob('podproces-*/bench-*.json'))) == 2
        for entry in result['models']:
            assert entry['child_run_options'] == {'source': 'child.meta.requested_run_options',
                                                  'scope': 'original_child_only',
                                                  'values': {'swe_steps': None}}
            declared = entry['child_settings_snapshot']
            assert declared['source'] == 'child.meta.settings' and declared['scope'] == 'original_child_only'
            assert declared['selected_fields_complete'] is True
            assert (declared['values']['temperature'], declared['values']['seed']) == expected
            assert 'results_dir' not in declared['values'] and 'models' not in declared['values']
            q = entry['quality']
            assert Path(q['checkpoint']).is_file() and Path(q['runspec_path']).is_file()
            assert json.loads(Path(q['checkpoint']).read_text())['run_spec_id'] == q['run_spec_id']
            spec = json.loads(Path(q['runspec_path']).read_text())
            assert (spec['settings']['temperature'], spec['settings']['seed']) == expected
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_cli_przekazuje_plik_ustawien_rodzica_do_bench_args(monkeypatch, tmp_path):
    """Jawny plik rodzica trafia do dziecka; brak uruchomienia benchmarku."""
    from localbench import cli
    settings_file = tmp_path / 'settings.yaml'
    settings_file.write_text('temperature: 0.37\nseed: 13\n')
    for name in ('BENCH_TEMPERATURE', 'BENCH_SEED'):
        monkeypatch.delenv(name, raising=False)
    seen = {}
    def fake_autobench(**kwargs):
        seen.update(kwargs)
        return {'models': []}
    monkeypatch.setattr(autobench, 'autobench', fake_autobench)
    rc = cli.main(['autobench', '--models-dir', str(tmp_path), '--settings-file', str(settings_file),
                   '--output', str(tmp_path / 'out')])
    assert rc == 0
    assert (seen['settings'].temperature, seen['settings'].seed) == (0.37, 13)
    assert autobench._flatten_args(seen['bench_args']) == [f'--settings-file={settings_file}']
