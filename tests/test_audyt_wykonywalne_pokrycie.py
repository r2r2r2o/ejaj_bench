"""Spójność crosswalku, nie deklaracja że wszystkie środowiska były uruchomione."""
import json
from replay_fixtures import ROOT, REPLAY_ROWS, exact_payload, identity


def test_executable_replay_records_have_key_label_and_exact_payload_in_fixtures():
    assert len(REPLAY_ROWS) == 63
    assert all(x['fixtures'] and x['test'] for x in REPLAY_ROWS)
    for x in REPLAY_ROWS:
        for fixture in x['fixtures']:
            assert (ROOT/fixture).is_file()
        assert exact_payload(x)
        filename,func=x['test'].split('::')
        assert (ROOT/filename).is_file()
        assert 'def '+func+'(' in (ROOT/filename).read_text(encoding='utf-8')


def test_frozen_crosswalk_agrees_with_original_audit(audit_artifact):
    crosswalk = json.loads(audit_artifact('powiazanie-wykonywalnych.json').read_bytes())['rows']
    assert crosswalk == REPLAY_ROWS
    replay = json.loads(audit_artifact('replay-zalaczonych.json').read_bytes())['cases']
    skipped = [row for row in replay if row['status'] == 'skipped-executable']
    assert len(skipped) == 63
    assert {identity(row) for row in skipped} == {identity(row) for row in REPLAY_ROWS}


def test_crosswalk_preserves_runtime_qualifications():
    rows=REPLAY_ROWS
    assert all('bez Windows' in x['scope'] for x in rows if x['finding']=='F0144')
    assert all('PGlite' in x['scope'] for x in rows if x['finding'] in {'F0194','F0195','F0196'})
    assert 'wymaga SDK' in next(x for x in rows if x['finding']=='F0010')['scope']


def test_replay_main_report_changed_prompt_is_not_assumed_comparable(audit_artifact):
    """Prompt historyczny F0092 wymagał myślników; aktywny dopuszcza flow."""
    from localbench.tasks import get_task
    replay=json.loads(audit_artifact('replay-zalaczonych.json').read_bytes())
    entries=[r for r in replay['cases'] if r['finding']=='F0092']
    assert {r['label'] for r in entries}=={'inline-invalid-list','flow-valid-list-but-no-dashes'}
    assert 'przepływowa' in get_task('yaml-podstawy').prompt
    assert all(r.get('prompt_changed') is True and r.get('same_counted') is None for r in entries)
    assert all('Prompt/input' in r['prompt_comparison'] for r in entries)


def test_replay_unknown_historical_prompt_is_not_assumed_comparable(audit_artifact):
    replay=json.loads(audit_artifact('replay-zalaczonych.json').read_bytes())
    rows=[r for r in replay['cases'] if r['status']=='scored' and 'prompt_changed' not in r]
    assert rows
    assert all(r['same_counted'] is None and 'nieustalona' in r['prompt_comparison'] for r in rows)
    assert any(r['finding']=='F0018' for r in rows)
