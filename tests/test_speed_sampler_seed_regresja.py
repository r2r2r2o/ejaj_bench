"""Warstwa speed na atrapach; żadnych prawdziwych modeli ani systemowego ps."""
from types import SimpleNamespace

import pytest

from localbench.client import LLMError, ProcessLoadSampler
from localbench.config import ModelConfig, Settings
from localbench import speed


def fake_response():
    return SimpleNamespace(prompt_tokens=20, predicted_tokens=10, prefill_tps=100.,
                           decode_tps=50., ttft_s=.1, wall_s=.2, raw_meta={})


class Sampler:
    instances = []
    def __init__(self):
        self.started = False
        self.stopped = False
        self.instances.append(self)
    def start(self): self.started = True
    def stop(self):
        self.stopped = True
        return {'cpu_pct_median': None, 'rss_mb_max': None}


def test_thread_sampler_join_nie_nadpisuje_prywatnej_metody_thread(monkeypatch):
    sampler = ProcessLoadSampler()
    monkeypatch.setattr(sampler, 'run', lambda: None)  # prawdziwy wątek, bez ps
    sampler.start()
    assert sampler.stop() == {'cpu_pct_median': None, 'rss_mb_max': None}
    assert not sampler.is_alive()


@pytest.mark.parametrize('seed,expected', [(None, [None, None]), (7, [7, 8])])
def test_speed_seed_dopuszczony_none_i_powtorzenia(monkeypatch, seed, expected):
    Sampler.instances = []
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        use_v0 = False
        def __init__(self): self.calls = []
        def chat(self, *args, **kwargs):
            self.calls.append(kwargs)
            return fake_response()
        def server_info(self): return {}
    client = Client()
    result = speed.run_speed(client, ModelConfig(name='test'), Settings(seed=seed),
                             prompt_key='krotki', runs=2)
    assert result['ok']
    assert [call['seed'] for call in client.calls[1:]] == expected
    assert all(s.started and s.stopped for s in Sampler.instances)


@pytest.mark.parametrize('error', [LLMError('fake'), RuntimeError('fake'), KeyboardInterrupt()])
def test_sampler_jest_zatrzymany_takze_po_bledzie_i_przerwaniu(monkeypatch, error):
    Sampler.instances = []
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        def __init__(self): self.calls = 0
        def chat(self, *args, **kwargs):
            self.calls += 1
            if self.calls == 1: return fake_response()
            raise error
    if isinstance(error, LLMError):
        result = speed.run_speed(Client(), ModelConfig(name='test'), Settings(),
                                 prompt_key='krotki', runs=1)
        assert result['ok'] is False
    else:
        with pytest.raises(type(error)):
            speed.run_speed(Client(), ModelConfig(name='test'), Settings(),
                            prompt_key='krotki', runs=1)
    assert len(Sampler.instances) == 1 and Sampler.instances[0].stopped


def test_sampler_nie_zastepuje_prywatnej_metody_stop_w_starszym_cpython():
    sampler = ProcessLoadSampler()
    assert '_stop' not in vars(sampler)


@pytest.mark.parametrize('seed,expected', [(None, [None, None]), (13, [13, 14])])
def test_speed_seed_przez_prawdziwy_klient_fikcyjny_http(monkeypatch, seed, expected):
    import json
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from localbench.client import LLMClient
    seen = []
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_GET(self):
            self.send_response(404)
            self.send_header('Content-Length', '0')
            self.end_headers()
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            seen.append(payload)
            data = json.dumps({'choices': [{'message': {'content': 'fikcja'}}],
                               'usage': {'prompt_tokens': 20, 'completion_tokens': 10},
                               'stats': {'tokens_per_second': 50.0, 'time_to_first_token': 0.1}}).encode()
            self.send_response(200)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    try:
        url = f'http://127.0.0.1:{server.server_address[1]}'
        client = LLMClient(url)
        client.use_v0 = True
        result = speed.run_speed(client, ModelConfig(name='fiction'), Settings(seed=seed),
                                 prompt_key='krotki', runs=2)
        assert result['ok'] and len(seen) == 3
        assert [item.get('seed') for item in seen[1:]] == expected
        if seed is None:
            assert all('seed' not in item for item in seen[1:])
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.mark.parametrize('runs', [0, -1, True, 1.5, '2'])
def test_speed_nie_mierzy_ani_nie_rozgrzewa_dla_nieprawidlowej_liczby_prob(runs):
    class Client:
        def chat(self, *args, **kwargs): pytest.fail('rozgrzewka przy błędnym runs')
    with pytest.raises(ValueError, match='runs'):
        speed.run_speed(Client(), ModelConfig(name='test'), Settings(), runs=runs)


@pytest.mark.parametrize('value', ['0', '-2'])
def test_cli_speed_runs_musi_byc_dodatnie(value):
    from localbench.cli import build_parser
    with pytest.raises(SystemExit) as exc:
        build_parser().parse_args(['run', '--speed-runs', value])
    assert exc.value.code == 2


def test_speed_mediana_nie_usuwa_zerowych_pomiarow(monkeypatch):
    class ZeroSampler:
        data = iter([0.0, 10.0])
        def start(self): pass
        def stop(self): return {'cpu_pct_median': next(self.data), 'rss_mb_max': 0.0}
    monkeypatch.setattr(speed, 'ProcessLoadSampler', ZeroSampler)
    class Client:
        calls = 0
        def chat(self, *args, **kwargs):
            self.calls += 1
            response = fake_response()
            if self.calls > 1:
                response.prompt_tokens = 0
                response.predicted_tokens = 0
            return response
        def server_info(self): return {}
    result = speed.run_speed(Client(), ModelConfig(name='test'), Settings(), prompt_key='krotki', runs=2)
    summary = result['prompts']['krotki']
    assert summary['cpu_pct_median'] == 5.0
    assert summary['rss_mb_max'] == 0.0
    assert summary['prompt_tokens'] == 0
    assert summary['predicted_tokens'] == 0


@pytest.mark.parametrize('rows, expected', [
    ('PCPU PMEM RSS COMMAND\n0.0 0.0 0 nginx\n', None),
    ('PCPU PMEM RSS COMMAND\n0.0 0.1 1024 llama-server\n', 0.0),
])
def test_sampler_brak_procesu_to_nie_pomiar_zerowy(monkeypatch, rows, expected):
    import os
    import subprocess
    import threading
    if os.name != 'posix': pytest.skip('sampler używa ps tylko na POSIX')
    sampler = ProcessLoadSampler()
    called = threading.Event()
    def fake_ps(*args, **kwargs):
        sampler._stop_event.set()
        called.set()
        return SimpleNamespace(stdout=rows)
    monkeypatch.setattr(subprocess, 'run', fake_ps)
    sampler.start()
    assert called.wait(5), 'sampler nie wywołał ps'
    result = sampler.stop()
    assert result['cpu_pct_median'] == expected
    if expected is None:
        assert result['rss_mb_max'] is None


def test_sampler_mediana_parzystej_liczby_probek(monkeypatch):
    sampler = ProcessLoadSampler()
    monkeypatch.setattr(sampler, 'run', lambda: sampler.samples.extend([
        {'cpu_pct': 0., 'rss_mb': 3., 'nproc': 1.},
        {'cpu_pct': 10., 'rss_mb': 5., 'nproc': 1.},
    ]))
    sampler.start()
    result = sampler.stop()
    assert result == {'cpu_pct_median': 5., 'rss_mb_max': 5.}


def test_zrodlo_speed_pochodzi_z_pomiarow_nie_rozgrzewki(monkeypatch):
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        use_v0 = False
        calls = 0
        def chat(self, *args, **kwargs):
            self.calls += 1
            r = fake_response()
            r.raw_meta['throughput_source'] = ('serwer (timings)' if self.calls == 1
                                                else 'szacunek z zegara (tokeny z usage)')
            return r
        def server_info(self): return {}
    result = speed.run_speed(Client(), ModelConfig(name='test'), Settings(), prompt_key='krotki', runs=2)
    assert result['throughput_source'] == 'szacunek z zegara (tokeny z usage)'
    assert result['throughput_source_scope'] == 'measured_requests'
    p = result['prompts']['krotki']
    assert p['throughput_source'] == 'szacunek z zegara (tokeny z usage)'
    assert all(r['throughput_source'] == p['throughput_source'] for r in p['runs'])


def test_niejednorodne_zrodla_speed_sa_jawnie_mieszane(monkeypatch):
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        calls = 0
        def chat(self, *args, **kwargs):
            self.calls += 1
            r = fake_response()
            r.raw_meta['throughput_source'] = 'serwer (timings)' if self.calls < 3 else None
            return r
        def server_info(self): return {}
    result = speed.run_speed(Client(), ModelConfig(name='test'), Settings(), prompt_key='krotki', runs=2)
    assert result['throughput_source'] == 'mieszane'
    assert result['prompts']['krotki']['throughput_source'] == 'mieszane'
    assert [r['throughput_source'] for r in result['prompts']['krotki']['runs']] == ['serwer (timings)', None]


def test_zrodlo_speed_odpowiada_streamowi_przy_fikcyjnym_http(monkeypatch, tmp_path):
    import json
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from localbench.client import LLMClient
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def send_bytes(self, body, content_type):
            self.send_response(200)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def do_GET(self):
            self.send_response(404); self.send_header('Content-Length', '0'); self.end_headers()
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            if not payload.get('stream'):
                obj = {'choices': [{'message': {'content': 'gotowe'}, 'finish_reason': 'stop'}],
                       'timings': {'prompt_n': 8, 'predicted_n': 4, 'predicted_per_second': 100}}
                self.send_bytes(json.dumps(obj).encode(), 'application/json')
            else:
                parts = [{'choices': [{'delta': {'content': 'wynik'}}]},
                         {'choices': [{'delta': {}, 'finish_reason': 'stop'}],
                          'usage': {'prompt_tokens': 20, 'completion_tokens': 10}}]
                payload = ''.join('data: ' + json.dumps(p) + '\n\n' for p in parts) + 'data: [DONE]\n\n'
                self.send_bytes(payload.encode(), 'text/event-stream')
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    try:
        client = LLMClient(f'http://127.0.0.1:{server.server_address[1]}')
        result = speed.run_speed(client, ModelConfig(name='fake'), Settings(), prompt_key='krotki', runs=1)
        assert result['throughput_source'] == 'szacunek z zegara (tokeny z usage)'
        assert result['throughput_source_scope'] == 'measured_requests'
        section = _speed_report_fragment(tmp_path, [{'name': 'fake', 'speed': result}])
        assert 'szacunek' in section.lower() and 'starszy format' not in section.lower()
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


def _speed_report_fragment(tmp_path, models):
    from localbench.report import write_markdown
    path = tmp_path / 'report.md'
    write_markdown({'meta': {}, 'models': models}, str(path))
    return path.read_text(encoding='utf-8').split('## 3.')[1].split('## 4.')[0]


def _model_source(name, source, scope='measured_requests'):
    return {'name': name, 'speed': {'throughput_source': source, 'throughput_source_scope': scope,
                                    'prompts': {'sredni': {'decode_tps': 10, 'throughput_source': source}}}}


def test_raport_rozroznia_zrodla_dla_roznych_modeli(tmp_path):
    text = _speed_report_fragment(tmp_path, [_model_source('A', 'serwer (timings)'),
                                             _model_source('B', 'szacunek z zegara (tokeny z usage)')])
    assert 'źródła mieszane' in text.lower()
    a = next(line for line in text.splitlines() if '| A |' in line)
    b = next(line for line in text.splitlines() if '| B |' in line)
    assert 'timings' in a.lower() and 'szacunek' in b.lower()
    assert 'tok/s są liczone z zegara po stronie klienta' not in text


def test_raport_brak_zrodla_nie_deklaruje_timingow(tmp_path):
    text = _speed_report_fragment(tmp_path, [_model_source('A', 'brak')])
    assert 'brak' in text.lower()
    assert 'Wartości pochodzą z obiektu `timings`' not in text


def test_raport_stara_deklaracja_dotyczy_rozgrzewki(tmp_path):
    model = _model_source('A', 'serwer (timings)')
    model['speed'].pop('throughput_source_scope')
    model['speed']['prompts']['sredni'].pop('throughput_source')
    text = _speed_report_fragment(tmp_path, [model])
    assert 'rozgrzewk' in text.lower()
    assert 'nie potwierdza' in text.lower()


def test_raport_nie_nazywa_nieznanego_zrodla_szacunkiem(tmp_path):
    text = _speed_report_fragment(tmp_path, [_model_source('A', 'inne-nieznane')])
    assert 'nieznane' in text.lower()
    assert 'tok/s są liczone z zegara po stronie klienta' not in text


def test_werdykt_predkosci_ostrzega_o_porownywalnosci_zrodel(tmp_path):
    from localbench.report import write_markdown
    a = _model_source('A', 'serwer (timings)')
    b = _model_source('B', 'szacunek z zegara (tokeny z usage)')
    for model, tps in ((a, 10), (b, 20)):
        model['speed']['summary'] = {'decode_tps': tps}
        model['quality'] = {'pct': 50, 'tasks': []}
    path = tmp_path / 'report.md'
    write_markdown({'meta': {}, 'models': [a, b]}, str(path))
    verdict = path.read_text(encoding='utf-8').split('## 2.')[1].split('## 3.')[0]
    assert '**Najszybszy (decode):** `B`' in verdict
    line = next(line for line in verdict.splitlines() if '**Najszybszy (decode):**' in line)
    assert 'nie dowodzi porównywalności' in line
    line = next(line for line in verdict.splitlines() if '**Maksimum opisowe jakość×szybkość:**' in line)
    assert 'nie dowodzi porównywalności' in line


def test_raport_nie_twiedzi_ze_nie_uruchomiono_speed_gdy_byl_blad(tmp_path):
    from localbench.report import write_markdown
    data = {'meta': {'layers': ['speed']}, 'models': [{'name': 'A',
              'speed': {'ok': False, 'error': 'timeout', 'prompt': 'sredni'},
              'errors': ['speed: timeout']}]}
    path = tmp_path / 'r.md'; write_markdown(data, str(path))
    section = path.read_text(encoding='utf-8').split('## 3.')[1].split('## 4.')[0]
    assert 'nie była uruchamiana' not in section
    assert 'brak szczegółowych wyników' in section.lower()


def test_raport_jakosci_nie_ukrywa_bledu_speed_gdy_brakuje_prob(tmp_path):
    from localbench.report import write_markdown
    data = {'meta': {'layers': ['speed', 'quality']}, 'models': [{'name': 'A',
              'speed': {'ok': False, 'error': 'timeout', 'prompt': 'sredni'},
              'errors': ['speed: timeout'], 'quality': {'tokens_out_total': 10,
              'tokens_in_total': 20, 'avg_decode_tps': 8}}]}
    path = tmp_path / 'r.md'; write_markdown(data, str(path))
    section = path.read_text(encoding='utf-8').split('## 3.')[1].split('## 4.')[0]
    assert 'nie była uruchamiana' not in section
    assert 'brak szczegółowych wyników' in section.lower()


def test_raport_sygnalizuje_niepelna_tabele_przy_roznych_modelach(tmp_path):
    from localbench.report import write_markdown
    a = _model_source('A', 'serwer (timings)')
    b = {'name': 'B', 'speed': {'ok': False, 'error': 'timeout'}}
    path = tmp_path / 'r.md'; write_markdown({'meta': {}, 'models': [a, b]}, str(path))
    section = path.read_text(encoding='utf-8').split('## 3.')[1].split('## 4.')[0]
    assert 'brak szczegółowych wyników' in section.lower()
    assert 'B' in section


def test_raport_lmstudio_wyjasnia_ze_prefill_jest_pochodny_i_deklaracja_ogolna(tmp_path):
    model = _model_source('A', 'serwer (LM Studio /api/v0 stats)')
    text = _speed_report_fragment(tmp_path, [model])
    assert 'prefill' in text.lower() and 'usage' in text.lower() and 'ttft' in text.lower()
    assert 'nie potwierdza obecności' in text.lower()
    assert 'oddzielnie' in text.lower()


def test_dwie_rozgrzewki_w_run_all_podczas_speed_i_uczciwy_opis(monkeypatch, tmp_path):
    from localbench import runner
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    monkeypatch.setattr(runner, '_task_set_version', lambda: {})
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        instances = []
        def __init__(self, *args, **kwargs): self.calls = []; self.instances.append(self)
        def health(self): return 'ok'
        def server_info(self): return {}
        def lmstudio_v0(self): return False
        def chat(self, model, messages, **kwargs):
            self.calls.append((messages[-1]['content'], kwargs))
            return fake_response()
    monkeypatch.setattr(runner, 'LLMClient', Client)
    result = runner.run_all([ModelConfig(name='A')], Settings(), ['speed'], str(tmp_path),
                            speed_prompt='krotki', speed_runs=1, quiet=True)
    assert len(Client.instances[0].calls) == 3
    prompts = [c[0] for c in Client.instances[0].calls]
    assert 'Odpowiedz jednym słowem: gotowe.' in prompts[0]
    assert 'Napisz słowo: gotowe.' in prompts[1]
    assert prompts[2] == speed.SPEED_PROMPTS[0]['prompt']
    assert result['models'][0]['speed']['ok'] is True
    report = next(tmp_path.glob('raport-*.md')).read_text(encoding='utf-8')
    methodology = report.split('## 6.')[1].split('## 7.')[0]
    assert 'rozgrzewki runnera' in methodology.lower()
    assert 'oddzielna rozgrzewka speed' in methodology.lower()
    assert 'nie dowodzi' in methodology.lower()


def test_speed_deklaruje_pochodzenie_osobno_dla_prefill_i_decode(monkeypatch):
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        use_v0 = True
        def __init__(self): self.i = 0
        def chat(self, *args, **kwargs):
            self.i += 1
            r = fake_response()
            r.raw_meta = {'throughput_source': 'serwer (LM Studio /api/v0 stats)',
                          'throughput_metric_sources': {'prefill_tps': 'lmstudio_usage_ttft',
                                                        'decode_tps': 'lmstudio_stats'}}
            return r
        def server_info(self): return {}
    result = speed.run_speed(Client(), ModelConfig(name='x'), Settings(), prompt_key='krotki', runs=2)
    p = result['prompts']['krotki']
    expected = {'prefill_tps': 'lmstudio_usage_ttft', 'decode_tps': 'lmstudio_stats'}
    assert p['throughput_metric_sources'] == expected
    assert all(r['throughput_metric_sources'] == expected for r in p['runs'])
    assert p['prefill_tps'] == 100 and p['decode_tps'] == 50


def test_speed_nie_wywodzi_zrodel_metryk_z_ogolnej_etykiety(monkeypatch):
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        use_v0 = False
        def chat(self, *args, **kwargs):
            r = fake_response(); r.raw_meta = {'throughput_source': 'serwer (timings)'}
            return r
        def server_info(self): return {}
    result = speed.run_speed(Client(), ModelConfig(name='x'), Settings(), prompt_key='krotki', runs=1)
    p = result['prompts']['krotki']
    assert p['throughput_metric_sources'] == {'prefill_tps': None, 'decode_tps': None}
    assert p['runs'][0]['throughput_metric_sources'] == p['throughput_metric_sources']
    assert p['prefill_tps'] == 100 and p['decode_tps'] == 50


def test_speed_zrodlo_mieszane_gdy_probka_ma_znane_i_nieznane(monkeypatch):
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        use_v0 = False
        def __init__(self): self.i = 0
        def chat(self, *args, **kwargs):
            self.i += 1
            r = fake_response()
            r.raw_meta = {'throughput_metric_sources': {'prefill_tps': 'serwer_timings',
                                                          'decode_tps': 'serwer_timings'} if self.i == 2 else {}}
            return r
        def server_info(self): return {}
    result = speed.run_speed(Client(), ModelConfig(name='x'), Settings(), prompt_key='krotki', runs=2)
    p = result['prompts']['krotki']
    assert p['throughput_metric_sources'] == {'prefill_tps': 'mieszane', 'decode_tps': 'mieszane'}
    assert p['prefill_tps'] == 100 and p['decode_tps'] == 50


def test_raport_rozdziela_zrodlo_prefill_od_decode_i_nie_odgaduje_starych(tmp_path):
    new = _model_source('nowy', 'serwer (LM Studio /api/v0 stats)')
    new['speed']['prompts']['sredni']['throughput_metric_sources'] = {
        'prefill_tps': 'lmstudio_usage_ttft', 'decode_tps': 'lmstudio_stats'}
    old = _model_source('stary', 'serwer (timings)')
    section = _speed_report_fragment(tmp_path, [new, old])
    assert 'usage/TTFT' in section and 'LM Studio stats' in section
    assert 'nieznane' in section.lower() and 'serii' in section.lower()
    assert 'nie' in section.lower() and 'mediany' in section.lower()


def test_raport_nie_podstawia_nieznanego_typu_zrodla_metryki(tmp_path):
    model = _model_source('fake', 'serwer (timings)')
    model['speed']['prompts']['sredni']['throughput_metric_sources'] = {
        'prefill_tps': {'tekst': 'synthetic-secret'}, 'decode_tps': 'not-allowed-secret'}
    section = _speed_report_fragment(tmp_path, [model])
    assert 'synthetic-secret' not in section and 'not-allowed-secret' not in section
    assert 'nieznane' in section.lower()


@pytest.mark.parametrize('mode, expected_sources, expected_values', [
    ('timings', ('serwer_timings', 'serwer_timings'), (200., 40.)),
    ('partial', (None, 'serwer_timings'), (None, 40.)),
    ('usage', ('szacunek_usage_zegar', 'szacunek_usage_zegar'), (20., 4.5)),
    ('fragments', (None, 'szacunek_fragmenty_zegar'), (None, 0.5)),
    ('one_token', ('szacunek_usage_zegar', None), (20., None)),
])
def test_zrodla_v1_odpowiadaja_wyliczonym_metrykom_przez_fikcyjne_http(
        mode, expected_sources, expected_values, monkeypatch):
    import json
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    import localbench.client as client_mod
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_POST(self):
            self.rfile.read(int(self.headers.get('Content-Length', 0)))
            parts = [{'choices': [{'delta': {'content': 'a'}}]},
                     {'choices': [{'delta': {'content': 'b'}, 'finish_reason': 'stop'}]}]
            if mode == 'timings': parts[-1]['timings'] = {'prompt_per_second': 200., 'predicted_per_second': 40.}
            if mode == 'partial': parts[-1]['timings'] = {'predicted_per_second': 40.}
            if mode == 'usage': parts[-1]['usage'] = {'prompt_tokens': 20, 'completion_tokens': 10}
            if mode == 'one_token': parts[-1]['usage'] = {'prompt_tokens': 20, 'completion_tokens': 1}
            body = (''.join('data: ' + json.dumps(p) + '\n\n' for p in parts) + 'data: [DONE]\n\n').encode()
            self.send_response(200); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    clock = iter([10., 11., 13.])
    monkeypatch.setattr(client_mod, 'time', SimpleNamespace(perf_counter=lambda: next(clock)))
    try:
        c = client_mod.LLMClient(f'http://127.0.0.1:{server.server_address[1]}'); c.use_v0 = False
        r = c.chat('fake', [{'role': 'user', 'content': 'x'}], stream=True)
        assert (r.prefill_tps, r.decode_tps) == expected_values
        sources = r.raw_meta['throughput_metric_sources']
        assert (sources['prefill_tps'], sources['decode_tps']) == expected_sources
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


def test_speed_brak_wartosci_nie_dostaje_zrodla_nawet_przy_deklaracji(monkeypatch):
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        use_v0 = False
        def __init__(self): self.calls = 0
        def chat(self, *args, **kwargs):
            self.calls += 1
            r = fake_response()
            r.raw_meta = {'throughput_metric_sources': {'prefill_tps': 'serwer_timings',
                                                        'decode_tps': 'serwer_timings'}}
            if self.calls == 3: r.prefill_tps = None
            return r
        def server_info(self): return {}
    p = speed.run_speed(Client(), ModelConfig(name='x'), Settings(), prompt_key='krotki', runs=2)['prompts']['krotki']
    assert p['prefill_tps'] == 100 and p['decode_tps'] == 50
    assert p['runs'][1]['throughput_metric_sources']['prefill_tps'] is None
    assert p['throughput_metric_sources'] == {'prefill_tps': 'mieszane', 'decode_tps': 'serwer_timings'}


def test_deklaracja_zrodel_metryk_nie_zmienia_istniejacych_wartosci_speed(monkeypatch):
    from copy import deepcopy
    monkeypatch.setattr(speed, 'ProcessLoadSampler', Sampler)
    class Client:
        use_v0 = False
        def __init__(self, declaration): self.declaration = declaration
        def chat(self, *args, **kwargs):
            r = fake_response()
            r.raw_meta = {'throughput_source': 'serwer (timings)',
                          'throughput_metric_sources': self.declaration}
            return r
        def server_info(self): return {}
    a = speed.run_speed(Client({'prefill_tps': 'serwer_timings', 'decode_tps': 'serwer_timings'}),
                        ModelConfig(name='x'), Settings(), prompt_key='krotki', runs=2)
    b = speed.run_speed(Client({}), ModelConfig(name='x'), Settings(), prompt_key='krotki', runs=2)
    assert a['prompts']['krotki']['throughput_metric_sources'] != b['prompts']['krotki']['throughput_metric_sources']
    def without_new_fields(value):
        data = deepcopy(value)
        for prompt in data['prompts'].values():
            prompt.pop('throughput_metric_sources')
            for run in prompt['runs']:
                run.pop('throughput_metric_sources')
        return data
    assert without_new_fields(a) == without_new_fields(b)
