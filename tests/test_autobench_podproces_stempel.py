"""Fikcyjne podprocesy; bez serwera, modelu i prawdziwego benchmarku."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace

import pytest

from localbench import server_ctl


def _output(cmd):
    index = cmd.index('--output')
    return Path(cmd[index + 1])


def test_powtorzony_stempel_zachowuje_oba_wyniki(monkeypatch, tmp_path):
    names = iter(['A', 'B'])
    dirs = []
    def fake_run(cmd, **kwargs):
        out = _output(cmd)
        dirs.append(out)
        out.mkdir(parents=True, exist_ok=True)
        (out / 'bench-20260101-000000.json').write_text(
            json.dumps({'models': [{'name': next(names)}]}), encoding='utf-8')
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    a = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['quality'], [])
    b = server_ctl.run_one_bench('b.yaml', str(tmp_path), ['quality'], [])
    assert a == {'name': 'A'} and b == {'name': 'B'}
    assert len(set(dirs)) == 2
    assert all(d.parent == tmp_path for d in dirs)
    assert [json.loads((d / 'bench-20260101-000000.json').read_text())['models'][0]['name']
            for d in dirs] == ['A', 'B']


def test_sukces_z_wieloma_wynikami_nie_wybiera_dowolnego(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        out = _output(cmd)
        out.mkdir(parents=True, exist_ok=True)
        for i in (1, 2):
            (out / f'bench-{i}.json').write_text(json.dumps({'models': [{'name': str(i)}]}))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    assert server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], []) is None


@pytest.mark.parametrize('code,create_file', [(0, False), (1, True)])
def test_podproces_bez_wyniku_lub_z_bledem_nie_zwraca_sukcesu(monkeypatch, tmp_path, code, create_file):
    def fake_run(cmd, **kwargs):
        out = _output(cmd)
        out.mkdir(parents=True, exist_ok=True)
        if create_file:
            (out / 'bench-test.json').write_text('{"models":[{"name":"not-success"}]}')
        return SimpleNamespace(returncode=code)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    assert server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], []) is None


@pytest.mark.parametrize('args', [['--output', 'elsewhere'], ['--output=elsewhere'],
                                  ['--out', 'elsewhere'], ['--o=elsewhere']])
def test_extra_args_nie_przekierowuja_outputu(monkeypatch, tmp_path, args):
    def forbidden(*a, **kw):
        raise AssertionError('podproces nie powinien wystartować')
    monkeypatch.setattr(server_ctl.subprocess, 'run', forbidden)
    with pytest.raises(ValueError, match='--output'):
        server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], args)
    assert not list(tmp_path.iterdir())


def test_przerwanie_zachowuje_katalog_i_checkpoint(monkeypatch, tmp_path):
    dirs = []
    def fake_run(cmd, **kwargs):
        out = _output(cmd)
        dirs.append(out)
        out.mkdir(parents=True, exist_ok=True)
        (out / 'checkpoint-partial.json').write_text('{"partial":true}')
        raise KeyboardInterrupt
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    with pytest.raises(KeyboardInterrupt):
        server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], [])
    assert dirs[0].parent == tmp_path
    assert json.loads((dirs[0] / 'checkpoint-partial.json').read_text())['partial'] is True


def test_rownolegle_wywolania_maja_rozne_katalogi(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        out = _output(cmd)
        out.mkdir(parents=True, exist_ok=True)
        name = Path(cmd[cmd.index('--models-file') + 1]).stem
        (out / 'bench-same.json').write_text(json.dumps({'models': [{'name': name}]}))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda i: server_ctl.run_one_bench(
            f'm{i}.yaml', str(tmp_path), ['quality'], []), range(4)))
    assert {r['name'] for r in results} == {f'm{i}' for i in range(4)}
    files = list(tmp_path.glob('podproces-*/bench-same.json'))
    assert len(files) == 4


def test_cli_odrzuca_output_z_bench_args_przed_skanowaniem(monkeypatch, tmp_path, capsys):
    from localbench import autobench, cli
    from localbench.config import Settings
    monkeypatch.setattr(cli, 'load_settings', lambda _: Settings())
    monkeypatch.setattr(autobench, 'find_ggufs', lambda _: pytest.fail('nie powinno skanować'))
    rc = cli.main(['autobench', '--models-dir', str(tmp_path),
                   '--output', str(tmp_path / 'out'), '--bench-args', '--out=inne'])
    assert rc == 2
    assert '--output' in capsys.readouterr().out


def test_rzeczywiste_podprocesy_cli_na_atrapie_http_z_tym_samym_stemplem(monkeypatch, tmp_path):
    """Dwa prawdziwe procesy runnera, jeden task statyczny i lokalna atrapa HTTP."""
    import subprocess
    import sys
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    requests_seen = []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def _send(self, code, body, content_type='application/json'):
            self.send_response(code)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def do_GET(self):
            if self.path == '/health':
                self._send(200, b'{"status":"ok"}')
            elif self.path == '/v1/models':
                self._send(200, b'{"data":[]}')
            else:
                self._send(404, b'{}')
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            if self.path == '/v1/chat/completions':
                requests_seen.append((payload.get('reasoning_effort'),
                                      payload.get('reasoning_budget_tokens'),
                                      payload.get('max_tokens')))
            if payload.get('stream'):
                body = ('data: {"choices":[{"delta":{"content":"Wynik: 43"}}]}\n\n'
                        'data: {"choices":[{"delta":{},"finish_reason":"stop"}]}\n\n'
                        'data: [DONE]\n\n').encode()
                self._send(200, body, 'text/event-stream')
            else:
                self._send(200, b'{"choices":[{"message":{"content":"gotowe"},"finish_reason":"stop"}]}')
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    port = server.server_address[1]
    real_run = subprocess.run
    def actual_run_with_frozen_stamp(cmd, **kwargs):
        # Kontrolujemy tylko zegar nazw; CLI, runner i HTTP działają w podprocesie.
        bootstrap = ('import sys; from localbench import cli, runner; '
                     'runner.now_stamp=lambda: "20260101-000000"; '
                     'sys.exit(cli.main(sys.argv[1:]))')
        return real_run([sys.executable, '-u', '-c', bootstrap, *cmd[4:]], **kwargs)
    monkeypatch.setattr(server_ctl.subprocess, 'run', actual_run_with_frozen_stamp)
    monkeypatch.setenv('LOCALBENCH_V3', '0')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    try:
        out = tmp_path / 'przebiegi'
        settings_file = tmp_path / 'settings.yaml'
        settings_file.write_text('reasoning_effort: low\n', encoding='utf-8')
        entries = []
        for name, overrides in [('A', []), ('B', ['--reasoning-effort', 'medium'])]:
            config = tmp_path / f'{name}.yaml'
            config.write_text(f'models:\n  - name: {name}\n    base_url: http://127.0.0.1:{port}\n')
            entries.append(server_ctl.run_one_bench(str(config), str(out), ['quality'],
                                                   ['--task', 'basic-dodawanie', '--no-shuffle', '--quiet',
                                                    '--settings-file', str(settings_file), *overrides]))
        assert [x['name'] for x in entries] == ['A', 'B']
        assert requests_seen == [
            ('low', 512, 520), ('low', 512, 768),
            ('medium', 1024, 1032), ('medium', 1024, 1280),
        ]
        assert all(x['quality']['tasks'][0]['score'] == 1 for x in entries)
        paths = list(out.glob('podproces-*/bench-20260101-000000.json'))
        assert len(paths) == 2
        for entry, (effort, budget, total) in zip(entries, requests_seen[1::2]):
            q = entry['quality']
            checkpoint = Path(q['checkpoint'])
            runspec = Path(q['runspec_path'])
            assert checkpoint.is_file() and runspec.is_file()
            assert checkpoint.parent == runspec.parent and checkpoint.parent.parent == out
            assert json.loads(checkpoint.read_text())['run_spec_id'] == q['run_spec_id']
            spec = json.loads(runspec.read_text(encoding='utf-8'))
            for settings in (entry['child_settings_snapshot']['values'], spec['settings']):
                assert settings['reasoning_effort'] == effort
                assert settings['reasoning_budget_tokens'] == budget
            row = q['tasks'][0]
            assert row['max_tokens'] == spec['prompts'][row['key']]['max_tokens'] == total
            assert 'reasoning_budget_tokens' not in row
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_zagniezdzone_pliki_podprocesu_sa_kopiowane_przez_mirror(tmp_path):
    """Lokalna próba mirror(), bez WSL i bez realnych danych."""
    from tools.uruchom_wsl import mirror
    source = tmp_path / 'source'
    dest = tmp_path / 'dest'
    child = source / 'przebiegi' / 'podproces-fikcyjny'
    child.mkdir(parents=True)
    dest.mkdir()
    (child / 'bench-20260101-000000.json').write_bytes(b'{"a":1}')
    (child / 'checkpoint-20260101.json').write_bytes(b'{"b":2}')
    mirror(source, dest)
    assert (dest / 'przebiegi' / child.name / 'bench-20260101-000000.json').read_bytes() == b'{"a":1}'
    assert (dest / 'przebiegi' / child.name / 'checkpoint-20260101.json').read_bytes() == b'{"b":2}'


def test_wzgledne_sciezki_liczone_przed_zmiana_cwd_dziecka(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    Path('models.yaml').write_text('models: []')
    seen = {}
    def fake_run(cmd, **kwargs):
        seen['models'] = Path(cmd[cmd.index('--models-file') + 1])
        seen['output'] = _output(cmd)
        seen['cwd'] = Path(kwargs['cwd'])
        (seen['output'] / 'bench-test.json').write_text('{"models":[{"name":"A"}]}')
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    assert server_ctl.run_one_bench('models.yaml', 'wyniki', ['quality'], []) == {'name': 'A'}
    assert seen['models'] == tmp_path / 'models.yaml'
    assert seen['output'].parent == tmp_path / 'wyniki'
    assert seen['cwd'] != tmp_path


def test_brak_katalogu_tymczasowego_nie_uruchamia_dziecka(monkeypatch, tmp_path):
    sentinel = tmp_path / 'bench-test.json'
    sentinel.write_text('cudzy plik')
    def fail_mkdtemp(*args, **kwargs):
        raise PermissionError('odmowa utworzenia katalogu')
    monkeypatch.setattr(server_ctl.tempfile, 'mkdtemp', fail_mkdtemp)
    monkeypatch.setattr(server_ctl.subprocess, 'run', lambda *a, **k: pytest.fail('nie uruchamiaj'))
    with pytest.raises(PermissionError):
        server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], [])
    assert sentinel.read_text() == 'cudzy plik'


@pytest.mark.parametrize('args', [['--models-file', 'inne.yaml'],
                                  ['--models-file=inne.yaml'], ['--model=inne.yaml'],
                                  ['--mo', 'inne.yaml'], ['--m=inne.yaml']])
def test_extra_args_nie_podmieniaja_modeli(monkeypatch, tmp_path, args):
    monkeypatch.setattr(server_ctl.subprocess, 'run', lambda *a, **k: pytest.fail('nie startuj'))
    with pytest.raises(ValueError, match='--models-file'):
        server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], args)
    assert not list(tmp_path.iterdir())


def test_cli_odrzuca_models_file_z_bench_args_przed_skanowaniem(monkeypatch, tmp_path, capsys):
    from localbench import autobench, cli
    from localbench.config import Settings
    monkeypatch.setattr(cli, 'load_settings', lambda _: Settings())
    monkeypatch.setattr(autobench, 'find_ggufs', lambda _: pytest.fail('nie powinno skanować'))
    try:
        rc = cli.main(['autobench', '--models-dir', str(tmp_path),
                       '--output', str(tmp_path / 'out'), '--bench-args', '--model=inne.yaml'])
    except SystemExit as exc:
        # Python 3.11 argparse wykrywa niejednoznaczny skrót już podczas
        # parsowania REMAINDER; nowszy parser oddaje go walidatorowi dziecka.
        assert exc.code == 2
    else:
        assert rc == 2
    captured = capsys.readouterr()
    assert '--models-file' in captured.out + captured.err


def test_zwykle_opcje_zostaja_do_wolnego_przekazania(monkeypatch, tmp_path):
    extra = ['--max-tokens-cap', '128', '--task', 'basic-dodawanie', '--no-shuffle']
    calls = []
    def child(cmd, **kwargs):
        calls.append(cmd)
        (_output(cmd) / 'bench-ok.json').write_text('{"models":[{"name":"A"}]}')
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', child)
    assert server_ctl.run_one_bench('a.yaml', str(tmp_path), ['quality'], extra) == {'name':'A'}
    assert calls[0][-len(extra):] == extra


def test_mirror_kopiuje_pliki_ale_nie_przepisuje_bezwzglednych_odnosnikow(tmp_path):
    """Syntetyczna próba przenośności bez uruchamiania WSL."""
    from tools.uruchom_wsl import mirror
    source, dest = tmp_path / 'source', tmp_path / 'dest'
    child = source / 'przebiegi' / 'podproces-example'
    child.mkdir(parents=True)
    dest.mkdir()
    spec = child / 'runspec-abc.json'
    spec.write_text('{"spec_id":"abc"}')
    checkpoint = child / 'checkpoint-example.json'
    checkpoint.write_text(json.dumps({'run_spec_id': 'abc', 'runspec_path': str(spec)}))
    mirror(source, dest)
    copied = dest / 'przebiegi' / child.name / checkpoint.name
    path_in_json = Path(json.loads(copied.read_text())['runspec_path'])
    assert path_in_json == spec and path_in_json != copied.parent / spec.name
    source.rename(tmp_path / 'source-moved')
    assert not path_in_json.exists()
    assert (copied.parent / spec.name).is_file()


@pytest.mark.parametrize('raw', ['{', 'null', '[]', '{}', '{"models":null}',
                                  '{"models":[]}', '{"models":{}}',
                                  '{"models":["tekst"]}', '{"models":[{}]}',
                                  '{"models":[{"name":""}]}', '{"models":[{},{}]}'])
def test_niepoprawny_wynik_dziecka_nie_udaje_jednego_modelu(monkeypatch, tmp_path, raw):
    written = []
    def fake_run(cmd, **kwargs):
        file = _output(cmd) / 'bench-broken.json'
        file.write_text(raw, encoding='utf-8')
        written.append(file)
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    assert server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], []) is None
    assert written[0].read_text(encoding='utf-8') == raw


def test_niepoprawne_utf8_jest_odmowa_i_plik_zostaje(monkeypatch, tmp_path, capsys):
    files = []
    def fake_run(cmd, **kwargs):
        file = _output(cmd) / 'bench-invalid.json'
        file.write_bytes(b'\xff\xfeTAJNA-ZAWARTOSC')
        files.append(file)
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    assert server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], []) is None
    assert files[0].read_bytes() == b'\xff\xfeTAJNA-ZAWARTOSC'
    assert 'TAJNA-ZAWARTOSC' not in capsys.readouterr().out


def test_utrata_uprawnien_odczytu_jest_odmowa(monkeypatch, tmp_path, capsys):
    def fake_run(cmd, **kwargs):
        (_output(cmd) / 'bench-error.json').write_text('{}')
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    def denied(*a, **kw): raise PermissionError('sekret')
    monkeypatch.setattr(server_ctl, 'open', denied, raising=False)
    assert server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], []) is None
    out = capsys.readouterr().out
    assert 'PermissionError' in out and 'sekret' not in out


@pytest.mark.parametrize('extra', [['--layers', 'swe'], ['--lay=quality'], ['--l', 'speed']])
def test_extra_args_nie_zmieniaja_warstw(monkeypatch, tmp_path, extra):
    monkeypatch.setattr(server_ctl.subprocess, 'run', lambda *a, **kw: pytest.fail('nie startuj'))
    with pytest.raises(ValueError, match='--layers'):
        server_ctl.run_one_bench('m.yaml', str(tmp_path), ['quality'], extra)
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize('layers', [[], ['quality', '--models-file', 'inne.yaml'],
                                     ['quality', '--output=inne'], ['nieznana'], 'quality'])
def test_warstwy_api_nie_sa_argumentami_cli(monkeypatch, tmp_path, layers):
    monkeypatch.setattr(server_ctl.subprocess, 'run', lambda *a, **kw: pytest.fail('nie startuj'))
    with pytest.raises(ValueError, match='warstw'):
        server_ctl.run_one_bench('m.yaml', str(tmp_path), layers, [])
    assert not list(tmp_path.iterdir())


def test_warstwy_api_odmowa_przed_skanowaniem_i_serwerem(monkeypatch, tmp_path):
    from localbench import autobench
    from localbench.config import Settings
    monkeypatch.setattr(autobench, 'find_ggufs', lambda *a: pytest.fail('nie skanuj'))
    with pytest.raises(ValueError, match='warstw'):
        autobench.autobench(str(tmp_path), None, 'fake', ['quality', '--output=inne'],
                            str(tmp_path / 'out'), Settings())
    assert not (tmp_path / 'out').exists()


def test_cli_odrzuca_bench_args_layers_przed_skanowaniem(monkeypatch, tmp_path, capsys):
    from localbench import autobench, cli
    monkeypatch.setattr(autobench, 'find_ggufs', lambda *a: pytest.fail('nie powinno skanować'))
    rc = cli.main(['autobench', '--models-dir', str(tmp_path), '--layers', 'quality',
                   '--output', str(tmp_path / 'out'), '--bench-args', '--lay=swe'])
    out = capsys.readouterr().out
    assert rc == 2 and '--layers' in out
    # CLI tworzy katalog wyjściowy przed walidacją; nie startuje serwera ani dziecka.
    assert list((tmp_path / 'out').iterdir()) == []


def test_zbiera_deklarowane_ustawienia_dziecka_bez_nieznanych_pol(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        data = {'meta': {'settings': {'temperature': .37, 'seed': 13, 'shuffle': False,
                                      'api_key': 'SECRET', 'results_dir': '/private',
                                      'models': [{'api_key': 'SECRET'}]}},
                'models': [{'name': 'A', 'quality': {'pct': 70}}]}
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps(data), encoding='utf-8')
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    entry = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['quality'], [])
    assert entry['quality']['pct'] == 70
    child = entry['child_settings_snapshot']
    assert child['source'] == 'child.meta.settings' and child['scope'] == 'original_child_only'
    assert child['selected_fields_complete'] is False
    assert child['values'] == {'temperature': .37, 'seed': 13, 'shuffle': False}
    assert 'SECRET' not in json.dumps(child)
    assert '/private' not in json.dumps(child)


@pytest.mark.parametrize('meta', [None, {}, {'settings': None}, {'settings': []}, {'settings': 'x'}])
def test_brak_wiarygodnej_migawki_dziecka_nie_jest_zastepowany_rodzicem(monkeypatch, tmp_path, meta):
    def fake_run(cmd, **kwargs):
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps({'meta': meta, 'models': [{'name': 'A'}]}))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    entry = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['quality'], [])
    assert 'child_settings_snapshot' not in entry


def test_niepoprawne_wartosci_migawki_sa_pomijane_bez_dopowiadania(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        meta = {'settings': {'temperature': float('nan'), 'seed': True,
                             'shuffle_seed': None, 'concurrency': '2', 'shuffle': 0}}
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps({'meta': meta, 'models': [{'name': 'A'}]}))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    child = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['quality'], [])['child_settings_snapshot']
    assert child['values'] == {'shuffle_seed': None}
    assert child['selected_fields_complete'] is False


def test_pole_pochodzenia_w_wpisie_modelu_nie_jest_traktowane_jako_meta_dziecka(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps({'models': [{'name': 'A',
                    'child_settings_snapshot': {'source': 'spoof', 'values': {'seed': 999}}}]}))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    entry = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['quality'], [])
    assert 'child_settings_snapshot' not in entry


def test_deklaracja_dziecka_moze_byc_pelna_bez_sciezek_i_sekretow(monkeypatch, tmp_path):
    from dataclasses import asdict
    from localbench.config import Settings, ModelConfig
    settings = Settings(seed=None, shuffle_seed=None, results_dir='/secret/folder',
                        models=[ModelConfig(name='A', api_key='SECRET')])
    def fake_run(cmd, **kwargs):
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps({'meta': {'settings': asdict(settings)},
                                                              'models': [{'name': 'A'}]}))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    snapshot = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['speed'], [])['child_settings_snapshot']
    assert snapshot['selected_fields_complete'] is True
    assert snapshot['values']['seed'] is None and snapshot['values']['shuffle_seed'] is None
    assert len(snapshot['values']) == 15
    assert 'SECRET' not in json.dumps(snapshot) and '/secret' not in json.dumps(snapshot)


def test_skrajna_temperatura_w_cudzej_deklaracji_jest_pomijana(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        data = {'meta': {'settings': {'temperature': 10 ** 400}}, 'models': [{'name': 'A'}]}
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps(data))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    snapshot = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['speed'], [])['child_settings_snapshot']
    assert snapshot['values'] == {} and snapshot['selected_fields_complete'] is False


def test_po_dolaczeniu_warstwy_pochodzenie_nadal_dotyczy_tylko_pierwotnego_dziecka():
    from localbench.merge_utils import _scal_wpisy
    first = {'name': 'A', 'speed': {'ok': True},
             'child_settings_snapshot': {'source': 'child.meta.settings',
                 'scope': 'original_child_only', 'selected_fields_complete': False,
                 'values': {'seed': 1}}}
    second = {'name': 'A', 'quality': {'pct': 50},
              'child_settings_snapshot': {'source': 'child.meta.settings',
                  'scope': 'original_child_only', 'selected_fields_complete': False,
                  'values': {'seed': 2}}}
    merged = [first]
    assert _scal_wpisy(merged, [second]) == (0, 1)
    assert merged[0]['quality']['pct'] == 50
    assert merged[0]['child_settings_snapshot']['values']['seed'] == 1
    assert merged[0]['child_settings_snapshot']['scope'] == 'original_child_only'


def test_raport_autobench_oddziela_rodzica_i_deklaracje_dzieci(tmp_path):
    from localbench.report import write_markdown
    snapshot = {'source': 'child.meta.settings', 'scope': 'original_child_only',
                'selected_fields_complete': False, 'values': {'temperature': 0.0, 'seed': 42}}
    result = {'meta': {'app': 'localbench-autobench', 'settings': {'temperature': .37, 'seed': 13}},
              'models': [{'name': 'A', 'child_settings_snapshot': snapshot}, {'name': 'B'}]}
    path = tmp_path / 'report.md'
    write_markdown(result, str(path))
    methodology = path.read_text(encoding='utf-8').split('## 6.')[1].split('## 7.')[0]
    assert 'rodzica' in methodology.lower()
    assert 'pierwotnego dziecka' in methodology.lower()
    assert 'nie potwierdza' in methodology.lower()
    assert '| A | 0.0 | 42 | częściowa |' in methodology
    assert '| B | — | — | brak |' in methodology


def test_raport_nie_uzupelnia_pustej_migawki_ustawieniami_rodzica(tmp_path):
    from localbench.report import write_markdown
    snapshot = {'source': 'child.meta.settings', 'scope': 'original_child_only',
                'selected_fields_complete': False, 'values': {'seed': None}}
    result = {'meta': {'app': 'localbench-autobench', 'settings': {'temperature': .37, 'seed': 13}},
              'models': [{'name': 'A', 'child_settings_snapshot': snapshot}]}
    path = tmp_path / 'report.md'; write_markdown(result, str(path))
    text = path.read_text(encoding='utf-8').split('## 6.')[1].split('## 7.')[0]
    assert '| A | — | null | częściowa |' in text


def test_raport_nie_wypisuje_wadliwych_wartosci_migawki_jako_liczb(tmp_path):
    from localbench.report import write_markdown
    snap = {'source': 'child.meta.settings', 'scope': 'original_child_only',
            'selected_fields_complete': True, 'values': {'temperature': float('nan'), 'seed': True}}
    result = {'meta': {'app': 'localbench-autobench'}, 'models': [{'name': 'A', 'child_settings_snapshot': snap}]}
    path = tmp_path / 'report.md'; write_markdown(result, str(path))
    text = path.read_text(encoding='utf-8').split('## 6.')[1].split('## 7.')[0]
    assert '| A | — | — | deklarowana pełna |' in text


@pytest.mark.parametrize('value', [None, 0, -3, 3])
def test_jawny_zadany_budzet_swe_zachowany_z_meta_dziecka(monkeypatch, tmp_path, value):
    def fake_run(cmd, **kwargs):
        data = {'meta': {'requested_run_options': {'scope': 'original_run_only', 'swe_steps': value, 'api_key': 'SECRET'}},
                'models': [{'name': 'A'}]}
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps(data))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    entry = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['swe'], [])
    assert entry['child_run_options'] == {'source': 'child.meta.requested_run_options',
                                          'scope': 'original_child_only',
                                          'values': {'swe_steps': value}}
    assert 'SECRET' not in json.dumps(entry['child_run_options'])


@pytest.mark.parametrize('value', [True, 1.5, '3', [], {}])
def test_zle_otypowana_opcja_swe_dziecka_nie_jest_zastepowana_null(monkeypatch, tmp_path, value):
    def fake_run(cmd, **kwargs):
        data = {'meta': {'requested_run_options': {'scope': 'original_run_only', 'swe_steps': value}}, 'models': [{'name': 'A'}]}
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps(data))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    entry = server_ctl.run_one_bench('a.yaml', str(tmp_path), ['swe'], [])
    assert 'child_run_options' not in entry


def test_opcje_dziecka_bez_zadeklarowanego_zakresu_nie_sa_przypisywane_pierwotnemu_run(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        data = {'meta': {'requested_run_options': {'swe_steps': 3}}, 'models': [{'name': 'A'}]}
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps(data))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    assert 'child_run_options' not in server_ctl.run_one_bench('a.yaml', str(tmp_path), ['swe'], [])


def test_raport_pokazuje_zadany_override_dziecka_bez_dopowiadania(tmp_path):
    from localbench.report import write_markdown
    opt = {'source': 'child.meta.requested_run_options', 'scope': 'original_child_only',
           'values': {'swe_steps': 3}}
    no_override = {'source': 'child.meta.requested_run_options', 'scope': 'original_child_only',
                   'values': {'swe_steps': None}}
    data = {'meta': {'app': 'localbench-autobench'}, 'models': [
        {'name': 'A', 'child_run_options': opt},
        {'name': 'B', 'child_run_options': no_override}, {'name': 'C'}]}
    path = tmp_path / 'r.md'; write_markdown(data, str(path))
    section = path.read_text(encoding='utf-8').split('## 6.')[1].split('## 7.')[0]
    assert '| A | 3 |' in section and '| B | null |' in section and '| C | — |' in section
    assert 'nie potwierdza wykonania' in section.lower()


def test_zastrzezona_opcja_dziecka_nie_pochodzi_z_wpisu_modelu(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        data = {'meta': {}, 'models': [{'name': 'A', 'child_run_options': {
            'source': 'child.meta.requested_run_options', 'scope': 'original_child_only',
            'values': {'swe_steps': 5}}}]}
        (_output(cmd) / 'bench-ok.json').write_text(json.dumps(data))
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(server_ctl.subprocess, 'run', fake_run)
    assert 'child_run_options' not in server_ctl.run_one_bench('a.yaml', str(tmp_path), ['swe'], [])


def test_zwiazanie_opcji_z_pierwszym_dzieckiem_przy_dolaczeniu_warstwy():
    from localbench.merge_utils import _scal_wpisy
    def option(n):
        return {'source': 'child.meta.requested_run_options', 'scope': 'original_child_only',
                'values': {'swe_steps': n}}
    first = {'name': 'A', 'speed': {'ok': True}, 'child_run_options': option(None)}
    second = {'name': 'A', 'swe': {'pct': 50}, 'child_run_options': option(3)}
    merged = [first]
    assert _scal_wpisy(merged, [second]) == (0, 1)
    assert merged[0]['child_run_options'] == option(None)
    assert merged[0]['swe'] == {'pct': 50}
