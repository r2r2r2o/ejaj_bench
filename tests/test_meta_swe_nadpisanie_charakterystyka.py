"""Fikcyjna kontrola metadanych przy nadpisaniu budżetu mini-SWE."""
from types import SimpleNamespace

from localbench import runner
from localbench.config import ModelConfig, Settings


def test_meta_swe_budget_nie_odzwierciedla_jawnego_swe_steps(monkeypatch, tmp_path):
    class Client:
        def __init__(self, *args, **kwargs): pass
        def health(self): return 'ok'
        def server_info(self): return {}
        def lmstudio_v0(self): return False
        def chat(self, *args, **kwargs): return SimpleNamespace(text='gotowe')
    monkeypatch.setattr(runner, 'LLMClient', Client)
    calls = []
    def fake_swe(client, model, settings, repos, max_steps, verbose):
        calls.append((settings.swe_budget_steps, max_steps))
        return {'solved': 0, 'total': 1, 'pct': 0, 'tests_passed': 0,
                'tests_total': 0, 'tests_pct': 0, 'repos': [{'repo': 'x', 'passed': False,
                'grade': {'tests_passed': 0, 'tests_total': 1, 'output': ''}, 'steps_used': 0,
                'steps_budget': max_steps}]}
    monkeypatch.setattr(runner, 'run_swe', fake_swe)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = runner.run_all([ModelConfig(name='A')], Settings(swe_budget_steps=12), ['swe'],
                            str(tmp_path), swe_steps=3, quiet=True)
    assert calls == [(12, 3)]
    assert result['meta']['settings']['swe_budget_steps'] == 12
    assert result['meta']['requested_run_options'] == {'scope': 'original_run_only', 'swe_steps': 3}
    assert result['models'][0]['swe']['repos'][0]['steps_budget'] == 3
    import json
    persisted = json.loads(next(tmp_path.glob('bench-*.json')).read_text(encoding='utf-8'))
    assert persisted['meta']['requested_run_options'] == result['meta']['requested_run_options']
    report = next(tmp_path.glob('raport-*.md')).read_text(encoding='utf-8')
    assert 'Żądany `swe_steps` pierwotnego przebiegu: 3' in report


def test_niejawny_swe_steps_w_metadanych_jest_null(monkeypatch, tmp_path):
    monkeypatch.setattr(runner, '_task_set_version', lambda: {})
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = runner.run_all([], Settings(), [], str(tmp_path), quiet=True)
    assert result['meta']['requested_run_options']['swe_steps'] is None


def test_zly_typ_nie_jest_cicho_zapisywany_jako_null(monkeypatch, tmp_path):
    monkeypatch.setattr(runner, '_task_set_version', lambda: {})
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = runner.run_all([], Settings(), [], str(tmp_path), swe_steps=True, quiet=True)
    assert 'requested_run_options' not in result['meta']


def test_raport_jednoznacznie_opisuje_zadany_override_swe(tmp_path):
    from localbench.report import write_markdown
    data = {'meta': {'app': 'localbench', 'settings': {'swe_budget_steps': 12},
                     'requested_run_options': {'scope': 'original_run_only', 'swe_steps': 3}}, 'models': []}
    path = tmp_path / 'r.md'; write_markdown(data, str(path))
    section = path.read_text(encoding='utf-8').split('## 6.')[1].split('## 7.')[0]
    assert 'swe_steps' in section and '3' in section and 'żądany' in section.lower()
    assert 'nie potwierdza wykonania' in section.lower()
