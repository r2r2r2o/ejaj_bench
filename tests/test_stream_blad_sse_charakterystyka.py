"""Charakterystyka syntetycznych błędów SSE; brak prawdziwego serwera/modelu."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from localbench.client import LLMClient
from localbench.config import ModelConfig, Settings
from localbench.quality import _run_one_task
from localbench.scoring import summarize
from localbench.tasks import TASKS
from proc_zegar import zegar


@pytest.mark.parametrize('content', ['', 'Wynik: 43'])
def test_fikcyjny_sse_error_nie_jest_obecnie_zaliczany_jako_blad_infra(monkeypatch, content):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_POST(self):
            self.rfile.read(int(self.headers.get('Content-Length', 0)))
            events = []
            if content:
                events.append({'choices': [{'delta': {'content': content}}]})
            events.append({'error': {'message': 'fictional backend failure'}})
            body = b''.join(b'data: ' + json.dumps(e).encode() + b'\n\n' for e in events) + b'data: [DONE]\n\n'
            self.send_response(200); self.send_header('Content-Type', 'text/event-stream')
            self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try:
        monkeypatch.setenv('LOCALBENCH_V3', '0')
        client = LLMClient(f'http://127.0.0.1:{server.server_address[1]}'); client.use_v0 = False
        task = next(t for t in TASKS if t.key == 'basic-dodawanie')
        result = _run_one_task(client, ModelConfig(name='fake'),
                               Settings(reset_context_per_task=False), task,
                               cs_compile=False, max_tokens_cap=64)
        assert result['answer'] == content
        assert result['channel_b_sse_error_event'] is True
        assert 'fictional backend failure' not in json.dumps(result)
        assert not result.get('error') and not result.get('_infra')
        assert result['score'] == (1.0 if content else 0.0)
        summary = summarize([result], planned=1)
        assert summary['answered_tasks'] == 1
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


def test_raport_zastrzega_mozliwe_ignorowanie_bledow_sse(tmp_path):
    from localbench.report import write_markdown
    out = tmp_path / 'r.md'
    write_markdown({'meta': {}, 'models': []}, str(out))
    limitations = out.read_text(encoding='utf-8').split('## 7.')[1]
    assert 'SSE' in limitations and '`error`' in limitations
    assert 'może' in limitations.lower() and 'log' in limitations.lower()


def test_raport_wskazuje_zadanie_z_sygnałem_bez_zmiany_wyniku(tmp_path):
    from localbench.report import write_markdown
    result = {'meta': {}, 'models': [{'name': 'A', 'quality': {'pct': 100,
              'tasks': [{'key': 'fake-task', 'score': 1, 'channel_b_sse_error_event': True}]}}]}
    out = tmp_path / 'r.md'; write_markdown(result, str(out))
    text = out.read_text(encoding='utf-8')
    assert 'fake-task' in text and 'sygnał SSE' in text
    assert 'nie dowodzi' in text.lower() and 'nie zmienia' in text.lower()
    assert result['models'][0]['quality']['pct'] == 100


@pytest.mark.parametrize('event, expected', [({}, False), ({'error': None}, False),
                                              ({'error': False}, True), ({'error': {'message': 'SECRET'}}, True)])
def test_stream_flag_jest_obserwacja_pola_a_nie_weryfikacja_bledu(event, expected):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_POST(self):
            self.rfile.read(int(self.headers.get('Content-Length', 0)))
            parts = [{'choices': [{'delta': {'content': 'ok'}, 'finish_reason': 'stop'}]}, event]
            body = b''.join(b'data: ' + json.dumps(e).encode() + b'\n\n' for e in parts) + b'data: [DONE]\n\n'
            self.send_response(200); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try:
        client = LLMClient(f'http://127.0.0.1:{server.server_address[1]}'); client.use_v0 = False
        response = client.chat('fake', [{'role': 'user', 'content': 'x'}], stream=True)
        assert response.text == 'ok' and response.raw_meta['stream_error_event'] is expected
        assert 'SECRET' not in json.dumps(response.raw_meta)
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


def test_nonstream_nie_twiedzi_ze_obserwowal_sse():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_POST(self):
            self.rfile.read(int(self.headers.get('Content-Length', 0)))
            body = b'{"choices":[{"message":{"content":"ok"},"finish_reason":"stop"}]}'
            self.send_response(200); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try:
        client = LLMClient(f'http://127.0.0.1:{server.server_address[1]}'); client.use_v0 = False
        response = client.chat('fake', [{'role': 'user', 'content': 'x'}], stream=False)
        assert response.raw_meta['stream_error_event'] is None
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


@pytest.mark.parametrize('v3_enabled', [False, True])
def test_prawdziwy_przeplyw_quality_zapisuje_sygnal_i_nie_zmienia_score(monkeypatch, tmp_path, v3_enabled):
    from localbench import runner
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def answer(self, status, body, kind='application/json'):
            self.send_response(status); self.send_header('Content-Type', kind)
            self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            data, status = ({'status':'ok'}, 200) if self.path == '/health' else ({'data':[]}, 200) if self.path == '/v1/models' else ({}, 404)
            self.answer(status, json.dumps(data).encode())
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            if not payload.get('stream'):
                system = payload['messages'][0]['content']
                if system.startswith('LOCALBENCH_V3_CHANNEL_A'):
                    content = json.dumps({'wynik': 43, 'pewnosc': 0.8})
                elif system.startswith('LOCALBENCH_V3_SELF_GRADE'):
                    content = json.dumps({'ocena_1': 80, 'ocena_2': 80, 'ocena_3': 80})
                else:
                    content = 'gotowe'
                self.answer(200, json.dumps({'choices': [{'message': {'content': content},
                                                           'finish_reason': 'stop'}]}).encode())
                return
            objects = [{'choices': [{'delta': {'content': 'Wynik: 43'}}]},
                       {'error': {'message': 'SECRET_TEST_VALUE'}}]
            body = b''.join(b'data: ' + json.dumps(e).encode() + b'\n\n' for e in objects) + b'data: [DONE]\n\n'
            self.answer(200, body, 'text/event-stream')
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try:
        monkeypatch.setenv('LOCALBENCH_V3', '1' if v3_enabled else '0')
        monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
        monkeypatch.setattr(runner, '_task_set_version', lambda: {})
        model = ModelConfig(name='fake', base_url=f'http://127.0.0.1:{server.server_address[1]}')
        result = runner.run_all([model], Settings(reset_context_per_task=False, shuffle=False),
                                ['quality'], str(tmp_path), task_keys=['basic-dodawanie'], quiet=True)
        q = result['models'][0]['quality']
        assert q['pct'] == 100 and q['answered_tasks'] == 1
        assert q['tasks'][0]['channel_b_sse_error_event'] is True
        assert q['tasks'][0]['v3_enabled'] is v3_enabled
        if v3_enabled:
            assert q['tasks'][0]['channel_a_valid'] is True
            assert q['tasks'][0]['self_grade_pct'] == 80
            assert q['tasks'][0]['self_grade_weight_in_ranking'] == 0.0
        saved = json.loads(next(tmp_path.glob('bench-*.json')).read_text(encoding='utf-8'))
        assert saved == result and 'SECRET_TEST_VALUE' not in json.dumps(saved)
        text = next(tmp_path.glob('raport-*.md')).read_text(encoding='utf-8')
        assert 'sygnał SSE' in text and 'basic-dodawanie' in text
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


def test_zmiana_sygnału_nie_zmienia_scorera_stanu_i_porownania_v3(monkeypatch):
    from copy import deepcopy
    from localbench.runspec import state_for_record
    from localbench.v3 import reporter
    monkeypatch.setattr(reporter, 'BOOTSTRAP_REPS', 40)
    records = [{'key': 'basic-dodawanie', 'domain': 'matematyka', 'level': 1,
                'score': 1.0, 'channel_b_sse_error_event': True},
               {'key': 'basic-mnozenie', 'domain': 'matematyka', 'level': 1,
                'score': 0.0, 'channel_b_sse_error_event': False}]
    changed = deepcopy(records)
    for row in changed: row['channel_b_sse_error_event'] = not row['channel_b_sse_error_event']
    first = summarize(records, planned=2); second = summarize(changed, planned=2)
    assert first.pop('tasks') != second.pop('tasks')  # pole diagnostyczne pozostaje w danych
    assert first == second
    assert [state_for_record(r) for r in records] == [state_for_record(r) for r in changed]
    doc = {'models': [{'name': 'A', 'quality': {'tasks': records}},
                      {'name': 'B', 'quality': {'tasks': deepcopy(records)}}]}
    altered = deepcopy(doc)
    altered['models'][0]['quality']['tasks'] = changed
    before = reporter.comparison_report(doc, pair=('A', 'B'))
    after = reporter.comparison_report(altered, pair=('A', 'B'))
    assert before['ogolem'] == after['ogolem'] and before['grupy'] == after['grupy']


def test_error_w_gołej_linii_json_nie_jest_przedstawiany_jako_zaobserwowane_data_sse():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_POST(self):
            self.rfile.read(int(self.headers.get('Content-Length', 0)))
            body = (b'data: {"choices":[{"delta":{"content":"ok"},"finish_reason":"stop"}]}\n\n'
                    b'{"error":{"message":"fake"}}\n\n' b'data: [DONE]\n\n')
            self.send_response(200); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try:
        client = LLMClient(f'http://127.0.0.1:{server.server_address[1]}'); client.use_v0 = False
        response = client.chat('fake', [{'role': 'user', 'content': 'x'}], stream=True)
        assert response.text == 'ok' and response.raw_meta['stream_error_event'] is False
    finally:
        server.shutdown(); server.server_close(); thread.join(timeout=5)


@pytest.mark.parametrize('flag', [False, None, 1, 'true', {}, []])
def test_raport_nie_uznaje_nieboolowskiego_lub_brakujacego_sygnalu_za_true(tmp_path, flag):
    from localbench.report import write_markdown
    data = {'meta': {}, 'models': [{'name': 'A', 'quality': {'tasks': [
        {'key': 'fake-task', 'score': 0, 'channel_b_sse_error_event': flag}]}}]}
    out = tmp_path / 'r.md'; write_markdown(data, str(out))
    assert '**Możliwy sygnał SSE:**' not in out.read_text(encoding='utf-8')


def test_raport_ogranicza_podglad_zadan_sygnalu_do_pieciu(tmp_path):
    from localbench.report import write_markdown
    rows = [{'key': f'task-{i}', 'score': 0, 'channel_b_sse_error_event': True} for i in range(6)]
    data = {'models': [{'name': 'A', 'quality': {'tasks': rows}}]}
    out = tmp_path / 'r.md'; write_markdown(data, str(out))
    line = next(ln for ln in out.read_text(encoding='utf-8').splitlines() if '**Możliwy sygnał SSE:**' in ln)
    assert '6 zapisanych' in line
    assert all(f'task-{i}' in line for i in range(5))
    assert 'task-5' not in line


def test_answers_errors_only_ostrzega_o_sygnale_nie_dodajac_go_do_listy(tmp_path):
    import subprocess
    import sys
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [
        {'name': 'A', 'quality': {'tasks': [
            {'key': 'signal-only', 'channel_b_sse_error_event': True},
            {'key': 'infra', 'error': 'timeout'},
            {'key': 'numeric', 'channel_b_sse_error_event': 1},
        ]}},
        {'name': 'B', 'quality': {'tasks': [
            {'key': 'signal-only', 'channel_b_sse_error_event': True},
        ]}},
    ]}), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source), '--errors-only'],
                       capture_output=True, text=True, timeout=zegar(30))
    assert p.returncode == 0, p.stderr
    assert 'SSE' in p.stdout and '2' in p.stdout and 'rekord' in p.stdout
    assert 'nie jest' in p.stdout.lower() or 'nie oznacza' in p.stdout.lower()
    assert 'Zadania z błędem infrastruktury (1)' in p.stdout
    assert '  infra\n' in p.stdout and 'signal-only' not in p.stdout and 'numeric' not in p.stdout
    assert '--task infra' in p.stdout


def test_answers_errors_only_sygnal_bez_infra_nie_dodaje_zadania(tmp_path):
    import subprocess
    import sys
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [{'quality': {'tasks': [
        {'key': 'tylko-sygnal', 'channel_b_sse_error_event': True}]}}]}), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source), '--errors-only'],
                       capture_output=True, text=True, timeout=zegar(30))
    assert p.returncode == 0 and 'SSE' in p.stdout
    assert 'Brak zadań sklasyfikowanych z błędem infrastruktury' in p.stdout
    assert 'nic do dokończenia' not in p.stdout
    assert '--task' not in p.stdout and 'tylko-sygnal' not in p.stdout


@pytest.mark.parametrize('flag', [None, False, 1, 'true', [], {}])
def test_answers_errors_only_nie_rozpoznaje_innych_typow_jako_true(tmp_path, flag):
    import subprocess
    import sys
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [{'quality': {'tasks': [
        {'key': 'z', 'channel_b_sse_error_event': flag}]}}]}), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source), '--errors-only'],
                       capture_output=True, text=True, timeout=zegar(30))
    assert p.returncode == 0 and 'SSE' not in p.stdout
    assert 'Brak zadań z błędem infrastruktury' in p.stdout


@pytest.mark.parametrize('base_error, base_flag, patch_flag, expected_answer', [
    (False, True, False, 'stara'),
    (False, False, True, 'stara'),
    (True, False, True, 'nowa'),
    (True, True, False, 'nowa'),
])
def test_resume_konflikt_sygnalu_sse_ostrzega_nie_zmienia_reguly(
        tmp_path, base_error, base_flag, patch_flag, expected_answer):
    import subprocess
    import sys
    def document(flag, error, answer, score):
        rec = {'key': 'fixture', 'domain': 'git', 'level': 1,
               'score': score, 'answer': answer, 'channel_b_sse_error_event': flag}
        if error:
            # `resume` wymaga wartości logicznej (`README`: „error, jeśli podano,
            # musi być wartością logiczną”), więc tekst odrzucał walidator i test
            # kończył się kodem 2, zanim sprawdził konflikt flagi SSE.
            rec['error'] = True
        return {'meta': {}, 'models': [{'name': 'fake', 'quality': {'run_spec_id':'id-fake','planned_keys':['fixture'],'tasks': [rec]}}]}
    base, patch, output = (tmp_path / name for name in ('b.json', 'p.json', 'o.json'))
    base.write_text(json.dumps(document(base_flag, base_error, 'stara', 0)), encoding='utf-8')
    patch.write_text(json.dumps(document(patch_flag, False, 'nowa', 1)), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(base), str(patch),
                        '--out', str(output)], capture_output=True, text=True, timeout=zegar(40))
    assert p.returncode == 0, (p.stdout, p.stderr)
    record = json.loads(output.read_text(encoding='utf-8'))['models'][0]['quality']['tasks'][0]
    assert record['answer'] == expected_answer
    assert record['score'] == (0 if expected_answer == 'stara' else 1)
    assert record['channel_b_sse_error_event'] is (base_flag if expected_answer == 'stara' else patch_flag)
    assert 'SSE' in p.stdout and 'konflikt' in p.stdout.lower()
    assert 'nie zmienia' in p.stdout.lower() and '1' in p.stdout


def test_resume_liczy_proby_kolizji_sse_a_nie_liczbe_kluczy(tmp_path):
    import subprocess
    import sys
    def r(key, flag, score=0):
        return {'key': key, 'domain': 'git', 'level': 1, 'score': score,
                'channel_b_sse_error_event': flag}
    def doc(a, b):
        return {'meta': {}, 'models': [{'name': 'A', 'quality': {'run_spec_id':'id-A','planned_keys':['x','y','z'],'tasks': a}},
                                       {'name': 'B', 'quality': {'run_spec_id':'id-B','planned_keys':['x'],'tasks': b}}]}
    base, p1, p2, out = (tmp_path / f'{s}.json' for s in ('base', 'p1', 'p2', 'out'))
    base.write_text(json.dumps(doc([r('x', True), r('y', False)], [r('x', True)])), encoding='utf-8')
    p1.write_text(json.dumps(doc([r('x', False), r('y', 1), r('z', True)], [r('x', False)])), encoding='utf-8')
    p2.write_text(json.dumps(doc([r('x', False)], [])), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(base), str(p1), str(p2),
                        '--out', str(out)], capture_output=True, text=True, timeout=zegar(40))
    assert p.returncode == 0, (p.stdout, p.stderr)
    assert '3 konfliktów rekordów z sygnałem SSE' in p.stdout
    data = json.loads(out.read_text(encoding='utf-8'))
    assert [r['key'] for r in data['models'][0]['quality']['tasks']] == ['x', 'y', 'z']
    assert data['models'][0]['quality']['tasks'][0]['channel_b_sse_error_event'] is True
    assert data['models'][1]['quality']['tasks'][0]['channel_b_sse_error_event'] is True


def test_resume_bez_konfliktu_flaga_nie_daje_ostrzezenia_kolizji(tmp_path):
    import subprocess
    import sys
    def doc(key):
        return {'meta': {}, 'models': [{'name': 'A', 'quality': {'run_spec_id':'id-A','planned_keys':['x','y'],'tasks': [
            {'key': key, 'domain': 'git', 'level': 1, 'score': 1,
             'channel_b_sse_error_event': True}]}}]}
    base, patch, out = (tmp_path / f'{s}.json' for s in ('base', 'patch', 'out'))
    base.write_text(json.dumps(doc('x')), encoding='utf-8')
    patch.write_text(json.dumps(doc('y')), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(base), str(patch),
                        '--out', str(out)], capture_output=True, text=True, timeout=zegar(40))
    assert p.returncode == 0, (p.stdout, p.stderr)
    assert 'konfliktów rekordów z sygnałem SSE' not in p.stdout
    assert len(json.loads(out.read_text(encoding='utf-8'))['models'][0]['quality']['tasks']) == 2


@pytest.mark.parametrize('only_wrong', [True, False])
def test_raport_odpowiedzi_ostrzega_o_sygnale_nawet_po_filtrowaniu(tmp_path, only_wrong):
    from localbench.answers_report import write_details
    def rec(key, score, flag):
        return {'key': key, 'domain': 'test', 'level': 1, 'score': score,
                'answer': 'fixture', 'channel_b_sse_error_event': flag}
    data = {'meta': {}, 'models': [{'name': 'A', 'quality': {'tasks': [
        rec('poprawna', 1, True), rec('bledna', 0, False), rec('liczba', 1, 1),
    ]}}]}
    output = tmp_path / 'details.md'
    write_details(data, str(output), only_wrong=only_wrong)
    text = output.read_text(encoding='utf-8')
    assert 'SSE' in text and '1' in text and 'rekord' in text
    assert 'nie zmienia' in text.lower() and 'nie dowodzi' in text.lower()
    assert '### `poprawna`' not in text if only_wrong else '### `poprawna`' in text
    assert '### `bledna`' in text
    if only_wrong:
        assert 'filtr' in text.lower() and 'ukry' in text.lower()


def test_raport_odpowiedzi_nie_rozpoznaje_liczby_jako_true(tmp_path):
    from localbench.answers_report import write_details
    data = {'meta': {}, 'models': [{'name': 'A', 'quality': {'tasks': [
        {'key': 'x', 'domain': 'test', 'level': 1, 'score': 1,
         'answer': 'x', 'channel_b_sse_error_event': 1}]}}]}
    output = tmp_path / 'details.md'
    write_details(data, str(output))
    assert 'SSE' not in output.read_text(encoding='utf-8')


def test_ostrzezenie_sse_nie_zmienia_wierszy_csv_ani_verdict(tmp_path):
    from copy import deepcopy
    from localbench.answers_report import build_rows, write_csv
    data = {'meta': {}, 'models': [{'name': 'A', 'quality': {'tasks': [
        {'key': 'basic-dodawanie', 'domain': 'basic', 'level': 1, 'score': 1,
         'answer': 'Wynik: 43', 'channel_b_sse_error_event': False}]}}]}
    changed = deepcopy(data)
    changed['models'][0]['quality']['tasks'][0]['channel_b_sse_error_event'] = True
    assert build_rows(data) == build_rows(changed)
    p1, p2 = tmp_path / 'a.csv', tmp_path / 'b.csv'
    write_csv(data, str(p1)); write_csv(changed, str(p2))
    assert p1.read_bytes() == p2.read_bytes()


@pytest.mark.parametrize('data, expected', [
    (None, 0), ({'models': None}, 0), ({'models': 'x'}, 0),
    ({'models': [None, {}, {'quality': []}, {'quality': {'tasks': 'x'}}]}, 0),
    ({'models': [{'quality': {'tasks': [None, {}, {'channel_b_sse_error_event': 1},
                 {'channel_b_sse_error_event': True}]}}]}, 1),
])
def test_liczenie_sse_toleruje_wadliwe_kontenery_i_liczy_bool(data, expected):
    from localbench.result_reader import _liczba_sygnalow_sse
    assert _liczba_sygnalow_sse(data) == expected


def test_prawdziwe_cli_answers_zapisuje_odrebne_md_i_csv_z_sygnalem(tmp_path):
    import csv
    import subprocess
    import sys
    source, md, csv_path = (tmp_path / n for n in ('wynik.json', 'wynik.md', 'wynik.csv'))
    source.write_text(json.dumps({'meta': {}, 'models': [{'name': 'A', 'quality': {'tasks': [
        {'key': 'basic-dodawanie', 'domain': 'basic', 'level': 1, 'score': 1,
         'answer': 'Wynik: 43', 'channel_b_sse_error_event': True}]}}]}), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source),
                        '--out', str(md), '--csv', str(csv_path)],
                       capture_output=True, text=True, timeout=zegar(40))
    assert p.returncode == 0, (p.stdout, p.stderr)
    assert 'SSE' in md.read_text(encoding='utf-8')
    with csv_path.open(encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.DictReader(fh, delimiter=';'))
    assert len(rows) == 1 and rows[0]['score'] == '1.0'
    assert 'channel_b_sse_error_event' not in rows[0]


@pytest.mark.parametrize('key', ['a;echo INJECTED', 'x$(echo INJECTED)', 'x\necho INJECTED',
                                 '--models-file=evil', 'x\x1b[31m', 'x|evil', 'a b',
                                 ['bad'], {'bad': 'value'}, 5])
def test_errors_only_nie_generuje_polecenia_dla_niebezpiecznego_klucza(tmp_path, key):
    import subprocess
    import sys
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [{'quality': {'tasks': [
        {'key': 'valid-task', 'error': True}, {'key': key, 'error': True}]}}]}), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source), '--errors-only'],
                       capture_output=True, text=True, timeout=zegar(30))
    assert p.returncode == 2, (p.stdout, p.stderr)
    assert 'Traceback' not in p.stderr and '\x1b' not in p.stdout
    assert 'python -m localbench run --layers' not in p.stdout
    assert 'INJECTED' not in p.stdout and 'evil' not in p.stdout
    assert 'klucz' in p.stdout.lower()


def test_errors_only_dopuszcza_biezace_klucze_unicode_i_zachowuje_argumenty(tmp_path):
    import shlex
    import subprocess
    import sys
    from localbench.tasks import TASKS
    from localbench.cli_types import _bezpieczny_klucz_polecenia
    assert all(_bezpieczny_klucz_polecenia(t.key) for t in TASKS)
    keys = ['basic-dodawanie', 'wiedza-h-jednostki-ciśnienie', 'wiedza-v-fizykа-podstawy']
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [{'quality': {'tasks': [
        {'key': k, 'error': True} for k in keys]}}]}, ensure_ascii=False), encoding='utf-8')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source), '--errors-only'],
                       capture_output=True, text=True, timeout=zegar(30))
    assert p.returncode == 0, (p.stdout, p.stderr)
    command = next(line.strip() for line in p.stdout.splitlines() if line.strip().startswith('python -m localbench run'))
    assert shlex.split(command)[-len(keys):] == keys
