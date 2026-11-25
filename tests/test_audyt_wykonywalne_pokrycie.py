"""Spójność crosswalku, nie deklaracja że wszystkie środowiska były uruchomione."""
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent.parent


def test_executable_replay_records_have_key_label_and_exact_payload_in_fixtures():
    result=subprocess.run([sys.executable,'docs/audyty/powiaz_wykonywalne.py'],cwd=ROOT,
                          check=True,capture_output=True,text=True,timeout=30)
    report=json.loads((ROOT/'docs/audyty/powiazanie-wykonywalnych.json').read_text())
    replay=json.loads((ROOT/'docs/audyty/replay-zalaczonych.json').read_text())
    skipped=[x for x in replay['cases'] if x['status']=='skipped-executable']
    assert len(report['rows'])==len(skipped)==63
    assert all(x['fixtures'] and x['test'] for x in report['rows'])
    for x in report['rows']:
        for fixture in x['fixtures']:
            assert (ROOT/fixture).is_file()
        filename,func=x['test'].split('::')
        assert (ROOT/filename).is_file()
        assert 'def '+func+'(' in (ROOT/filename).read_text()
    assert 'matches 63 mapped tests 63' in result.stdout


def test_crosswalk_preserves_runtime_qualifications():
    rows=json.loads((ROOT/'docs/audyty/powiazanie-wykonywalnych.json').read_text())['rows']
    assert all('bez Windows' in x['scope'] for x in rows if x['finding']=='F0144')
    assert all('PGlite' in x['scope'] for x in rows if x['finding'] in {'F0194','F0195','F0196'})
    assert 'wymaga SDK' in next(x for x in rows if x['finding']=='F0010')['scope']


def test_replay_main_report_changed_prompt_is_not_assumed_comparable():
    """Prompt historyczny F0092 wymagał myślników; aktywny dopuszcza flow."""
    import json
    from pathlib import Path
    from localbench.tasks import get_task
    replay=json.loads(Path('docs/audyty/replay-zalaczonych.json').read_text())
    entries=[r for r in replay['cases'] if r['finding']=='F0092']
    assert {r['label'] for r in entries}=={'inline-invalid-list','flow-valid-list-but-no-dashes'}
    assert 'przepływowa' in get_task('yaml-podstawy').prompt
    assert all(r.get('prompt_changed') is True and r.get('same_counted') is None for r in entries)
    assert all('Prompt/input' in r['prompt_comparison'] for r in entries)


def test_replay_unknown_historical_prompt_is_not_assumed_comparable():
    replay=json.loads((ROOT/'docs/audyty/replay-zalaczonych.json').read_text())
    rows=[r for r in replay['cases'] if r['status']=='scored' and 'prompt_changed' not in r]
    assert rows
    assert all(r['same_counted'] is None and 'nieustalona' in r['prompt_comparison'] for r in rows)
    assert any(r['finding']=='F0018' for r in rows)
