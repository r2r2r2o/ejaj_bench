"""Pionowy test dwóch atrap; brak serwera/modelu i brak rzeczywistych wyników."""
import csv
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from localbench.config import ModelConfig, Settings
from localbench import runner


class _FakeClient:
    instances = []

    def __init__(self, base_url, api_key, timeout):
        self.calls = []
        self.last_answer = None
        self.instances.append(self)

    def health(self):
        return 'ok-fikcyjny'

    def server_info(self):
        return {}

    def lmstudio_v0(self):
        return False

    def reset_context(self):
        # To wyłącznie deklaracja makiety, nie dowód zachowania serwera.
        return {'slots_total': 1, 'slots_erased': 1, 'slots_erase_confirmed': True}

    def chat(self, model, messages, **kwargs):
        system = messages[0]['content']
        user = messages[-1]['content']
        if system.startswith('LOCALBENCH_V3_CHANNEL_A'):
            stage = 'A'
            text = json.dumps({'wynik': self.last_answer, 'pewnosc': 0.8})
        elif system.startswith('LOCALBENCH_V3_SELF_GRADE'):
            stage = 'self'
            # Jednakowe wartości, aby wynik testu nie zależał od maskowanej kolejności.
            text = '{"ocena_1":80,"ocena_2":80,"ocena_3":80}'
        elif len(messages) == 1 and 'gotowe' in user:
            stage = 'warmup'
            text = 'gotowe'
        elif '17 + 26' in user:
            stage = 'B'
            self.last_answer = 43
            text = 'Wynik: 43'
        elif '12 × 12' in user:
            stage = 'B'
            self.last_answer = 999 if model == 'B' else 144
            text = f'Wynik: {self.last_answer}'
        else:
            raise AssertionError('nieoczekiwany prompt w fikcyjnym kliencie')
        self.calls.append(stage)
        return SimpleNamespace(text=text, out_tokens=1, prompt_tokens=1, usage={},
                               decode_tps=1., prefill_tps=1., ttft_s=.1,
                               wall_s=.2, finish_reason='stop', reasoning='')


def _run(monkeypatch, outdir, enabled):
    _FakeClient.instances = []
    monkeypatch.setattr(runner, 'LLMClient', _FakeClient)
    monkeypatch.setenv('LOCALBENCH_V3', '1' if enabled else '0')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = runner.run_all(
        [ModelConfig(name='A'), ModelConfig(name='B')],
        Settings(max_tokens_quality=64, shuffle=False, concurrency=1),
        ['quality'], str(outdir), task_keys=['basic-dodawanie', 'basic-mnozenie'], quiet=True,
    )
    return result, [client.calls for client in _FakeClient.instances]


def _single(directory, pattern):
    paths = list(directory.glob(pattern))
    assert len(paths) == 1, (pattern, paths)
    return paths[0]


def test_run_all_v3_eksport_i_checkpoint_bez_zmiany_score(monkeypatch, tmp_path):
    v3_dir, old_dir = tmp_path / 'v3', tmp_path / 'legacy'
    current, current_calls = _run(monkeypatch, v3_dir, True)
    legacy, legacy_calls = _run(monkeypatch, old_dir, False)
    assert all(calls == ['warmup', 'B', 'A', 'self', 'B', 'A', 'self']
               for calls in current_calls)
    assert all(calls == ['warmup', 'B', 'B'] for calls in legacy_calls)

    persisted = json.loads(_single(v3_dir, 'bench-*.json').read_text(encoding='utf-8'))
    assert persisted == current
    assert len(current['models']) == len(legacy['models']) == 2
    for model, old in zip(current['models'], legacy['models']):
        assert model['name'] == old['name'] and not model['errors'] and not old['errors']
        q, q0 = model['quality'], old['quality']
        assert (q['score'], q['max'], q['pct']) == (q0['score'], q0['max'], q0['pct'])
        assert [(r['key'], r['score']) for r in q['tasks']] == [
            (r['key'], r['score']) for r in q0['tasks']]
        assert len(q['tasks']) == 2 and all(r['v3_enabled'] for r in q['tasks'])
        assert all(r['self_grade_pct'] == 80 and r['channel_a_valid'] for r in q['tasks'])
        assert q['self_grade_weight_in_ranking'] == 0
        checkpoint = json.loads(Path(q['checkpoint']).read_text(encoding='utf-8'))
        assert [(r['key'], r['score']) for r in checkpoint['tasks']] == [
            (r['key'], r['score']) for r in q['tasks']]
        assert checkpoint['v3']['protocol'] == 'two-channel-default'
        assert checkpoint['run_spec_id'] == q['run_spec_id']
        spec = json.loads(Path(q['runspec_path']).read_text(encoding='utf-8'))
        assert spec['spec_id'] == q['run_spec_id']
    assert current['models'][0]['quality']['pct'] > current['models'][1]['quality']['pct']
    with _single(v3_dir, 'szczegoly-*.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f, delimiter=';'))
    assert len(rows) == 4 and {r['model'] for r in rows} == {'A', 'B'}
    assert all(r['self_grade_pct'] == '80.0' for r in rows)
    assert all(r['channel_a_answer'] for r in rows)
    assert 'samoocen' in _single(v3_dir, 'raport-*.md').read_text(encoding='utf-8').lower()
    assert '80' in _single(v3_dir, 'szczegoly-*.md').read_text(encoding='utf-8')
    assert not list(v3_dir.glob('latest*'))


@pytest.mark.parametrize('broken_stage', ['A', 'self'])
def test_awaria_warstwy_dodatkowej_zapisana_bez_utraty_oceny_b(monkeypatch, tmp_path, broken_stage):
    class FailingClient(_FakeClient):
        instances = []

        def chat(self, model, messages, **kwargs):
            marker = messages[0]['content']
            stage = ('A' if marker.startswith('LOCALBENCH_V3_CHANNEL_A') else
                     'self' if marker.startswith('LOCALBENCH_V3_SELF_GRADE') else None)
            if stage == broken_stage:
                self.calls.append(stage)
                raise RuntimeError('fikcyjna awaria warstwy')
            return super().chat(model, messages, **kwargs)

    monkeypatch.setattr(runner, 'LLMClient', FailingClient)
    # Globalne tests/conftest.py ustawia 0; sprawdzamy produkcyjną wartość bez zmiennej.
    monkeypatch.delenv('LOCALBENCH_V3', raising=False)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    outdir = tmp_path / broken_stage
    result = runner.run_all([ModelConfig(name='A')],
                            Settings(max_tokens_quality=64, shuffle=False, concurrency=1),
                            ['quality'], str(outdir), task_keys=['basic-dodawanie'], quiet=True)
    assert FailingClient.instances[0].calls == ['warmup', 'B', 'A', 'self']
    model = result['models'][0]
    assert not model['errors']
    q = model['quality']
    rec = q['tasks'][0]
    assert q['pct'] == 100.0 and rec['score'] == 1.0 and rec['v3_enabled'] is True
    error_field = 'channel_a_error' if broken_stage == 'A' else 'self_grade_error'
    assert 'fikcyjna awaria warstwy' in rec[error_field]
    if broken_stage == 'A':
        assert rec['channel_a_valid'] is False and rec['self_grade_pct'] == 80
    else:
        assert rec['channel_a_valid'] is True and rec['self_grade_pct'] is None
    persisted = json.loads(_single(outdir, 'bench-*.json').read_text(encoding='utf-8'))
    assert persisted['models'][0]['quality']['tasks'][0][error_field] == rec[error_field]
    checkpoint = json.loads(Path(q['checkpoint']).read_text(encoding='utf-8'))
    assert checkpoint['tasks'][0][error_field] == rec[error_field]
    with _single(outdir, 'szczegoly-*.csv').open(encoding='utf-8-sig', newline='') as f:
        assert len(list(csv.DictReader(f, delimiter=';'))) == 1


def test_rozne_nazwy_o_tym_samym_slug_nie_traca_checkpointu(monkeypatch, tmp_path):
    _FakeClient.instances = []
    monkeypatch.setattr(runner, 'LLMClient', _FakeClient)
    monkeypatch.setenv('LOCALBENCH_V3', '0')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    names = ['A/B', 'A:B']  # unikalne nazwy, ale _slug identyczny
    result = runner.run_all([ModelConfig(name=n) for n in names],
                            Settings(max_tokens_quality=64, shuffle=False),
                            ['quality'], str(tmp_path), task_keys=['basic-dodawanie'], quiet=True)
    assert all(not m['errors'] for m in result['models'])
    checkpoint_paths = [Path(m['quality']['checkpoint']) for m in result['models']]
    assert len(set(checkpoint_paths)) == len(names)
    for name, path in zip(names, checkpoint_paths):
        data = json.loads(path.read_text(encoding='utf-8'))
        assert data['model'] == name
        assert data['tasks'][0]['score'] == 1.0


def test_nazwy_checkpointow_w_ramach_przebiegu_sa_rozroznione_bez_kradziezy_sufiksu():
    names = ['A/B', 'A:B', 'A_B--2', 'a_b', '/', ':', 'model--6', 'model']
    slugs = runner._checkpoint_slugs(names)
    assert len({slug.casefold() for slug in slugs}) == len(names)
    assert slugs == runner._checkpoint_slugs(names)
    # Pierwszy oraz niekolidujące wartości bazowe bez zmiany nazwy.
    for i in (0, 2, 4, 6):
        assert slugs[i] == runner._slug(names[i])
    # Kolidujący drugi nie może zająć nazwy trzeciego modelu.
    assert slugs[1] != 'A_B--2'
    assert slugs[5] != 'model--6'
    distinct = ['foo', 'bar-2', 'polski żółw']
    assert runner._checkpoint_slugs(distinct) == [runner._slug(n) for n in distinct]


def test_blad_b_pozostaje_bledem_i_nie_zeruje_drugiego_zadania(monkeypatch, tmp_path):
    from localbench.client import LLMError
    class Client(_FakeClient):
        instances = []
        def chat(self, model, messages, **kwargs):
            if len(messages) > 1 and '17 + 26' in messages[-1]['content']:
                self.calls.append('B-error')
                raise LLMError('fikcyjny brak odpowiedzi')
            return super().chat(model, messages, **kwargs)
    monkeypatch.setattr(runner, 'LLMClient', Client)
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = runner.run_all([ModelConfig(name='A')],
                            Settings(max_tokens_quality=64, shuffle=False, concurrency=1),
                            ['quality'], str(tmp_path),
                            task_keys=['basic-dodawanie', 'basic-mnozenie'], quiet=True)
    model = result['models'][0]
    assert not model['errors']
    q = model['quality']
    rows = {r['key']: r for r in q['tasks']}
    assert rows['basic-dodawanie']['error'] is True
    assert rows['basic-mnozenie']['score'] == 1 and not rows['basic-mnozenie'].get('error')
    assert q['model_errors'] == 1 and q['answered_tasks'] == 1
    assert q['pct'] == 100 and q['coverage_pct'] == 50
    assert Client.instances[0].calls == ['warmup', 'B-error', 'B', 'A', 'self']
    checkpoint = json.loads(Path(q['checkpoint']).read_text(encoding='utf-8'))
    assert checkpoint['model_errors'] == 1
    assert {r['key'] for r in checkpoint['tasks']} == set(rows)
    persisted = json.loads(_single(tmp_path, 'bench-*.json').read_text(encoding='utf-8'))
    assert persisted['models'][0]['quality']['tasks'] == q['tasks']


def test_run_all_dlugiej_nazwy_zapisuje_checkpoint_i_zachowuje_nazwe(monkeypatch, tmp_path):
    name = 'long-model-' + 'x' * 280
    monkeypatch.setattr(runner, 'LLMClient', _FakeClient)
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = runner.run_all([ModelConfig(name=name)],
                            Settings(max_tokens_quality=64, shuffle=False, concurrency=1),
                            ['quality'], str(tmp_path), task_keys=['basic-dodawanie'], quiet=True)
    model = result['models'][0]
    assert model['name'] == name and not model['errors']
    quality = model['quality']
    assert quality['checkpoint_diagnostyka']['ostatni_zapis_ok'] is True
    checkpoint = Path(quality['checkpoint'])
    assert checkpoint.is_file()
    assert len(checkpoint.name.encode('utf8')) <= 200
    data = json.loads(checkpoint.read_text(encoding='utf8'))
    assert data['model'] == name and data['tasks'][0]['score'] == 1
    assert data['run_spec_id'] == quality['run_spec_id']


def test_zamiana_skrajnych_samoocen_nie_zmienia_rankingu_i_delta(monkeypatch, tmp_path):
    """Dwie atrapy, te same B; nie dowodzi niezależności prawdziwego serwera."""
    from localbench import report
    from localbench.v3 import reporter

    class ExtremeGradeClient(_FakeClient):
        instances = []
        grades = {}

        def chat(self, model, messages, **kwargs):
            if messages[0]['content'].startswith('LOCALBENCH_V3_SELF_GRADE'):
                self.calls.append('self')
                grade = self.grades[model]
                return SimpleNamespace(text=json.dumps({'ocena_1':grade, 'ocena_2':grade, 'ocena_3':grade}),
                                       out_tokens=1, prompt_tokens=1, usage={}, decode_tps=1.,
                                       prefill_tps=1., ttft_s=.1, wall_s=.2,
                                       finish_reason='stop', reasoning='')
            return super().chat(model, messages, **kwargs)

    monkeypatch.setattr(runner, 'LLMClient', ExtremeGradeClient)
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    monkeypatch.setattr(reporter, 'BOOTSTRAP_REPS', 50)
    monkeypatch.setattr(reporter, 'MIN_BOOTSTRAP_TAIL', 1)

    def run(directory, grades):
        ExtremeGradeClient.instances = []
        ExtremeGradeClient.grades = grades
        result = runner.run_all(
            [ModelConfig(name='A'), ModelConfig(name='B')],
            Settings(max_tokens_quality=64, shuffle=False, concurrency=1),
            ['quality'], str(directory), task_keys=['basic-dodawanie', 'basic-mnozenie'], quiet=True)
        assert all(not m['errors'] for m in result['models'])
        persisted = json.loads(_single(directory, 'bench-*.json').read_text(encoding='utf-8'))
        assert persisted == result
        return result

    first = run(tmp_path/'first', {'A':0, 'B':100})
    second = run(tmp_path/'second', {'A':100, 'B':0})
    for result, grades in [(first, {'A':0, 'B':100}), (second, {'A':100, 'B':0})]:
        for m in result['models']:
            q=m['quality']
            assert q['self_grade_pct']==grades[m['name']]
            assert all(t['self_grade_pct']==grades[m['name']] for t in q['tasks'])
            assert q['self_grade_weight_in_ranking']==0
        summary=report.console_summary(result)
        assert [line.split()[:2] for line in summary.splitlines()[2:4]] == [['1', 'A'], ['2', 'B']]
        assert report.winner(result['models'], 'quality')['name']=='A'
    for a,b in zip(first['models'],second['models']):
        qa,qb=a['quality'],b['quality']
        assert a['name']==b['name']
        assert (qa['score'],qa['max'],qa['pct'])==(qb['score'],qb['max'],qb['pct'])
        assert [(r['key'],r['score']) for r in qa['tasks']]==[(r['key'],r['score']) for r in qb['tasks']]
    c1=reporter.comparison_report(first, pair=('A','B'))
    c2=reporter.comparison_report(second, pair=('A','B'))
    assert c1['dostepne'] and c2['dostepne']
    assert c1['ogolem']==c2['ogolem'] and c1['grupy']==c2['grupy']
    assert c1['ogolem']['delta'] != 0
