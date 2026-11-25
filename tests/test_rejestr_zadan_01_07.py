"""Kontrole integralności rejestru; nie certyfikują jakości odpowiedzi."""
import csv,hashlib,json
from pathlib import Path
from collections import Counter
import pytest

@pytest.fixture
def registry(audit_artifact):
    return json.loads(audit_artifact('rejestr-zadan-01-07.json').read_bytes())

def test_assignment_cardinality_and_unique_keys(registry):
    rows=registry['tasks']; counts=Counter(r['shard'] for r in rows)
    assert counts=={'01':164,'02':194,'03':177,'04':182,'05':179,'06':155,'07':183}
    assert len(rows)==len({r['key'] for r in rows})==1234
    assert all(r['istnieje_w_aktywnym_rejestrze'] for r in rows)


def test_historical_findings_not_conflated_with_current_repairs(registry):
    rows=registry['tasks']; c=Counter(r['audit_status_historyczny'] for r in rows)
    assert c=={'finding':471,'no_specific_issue_found':763}
    assert all(r['weryfikacja_pelna']=='niepotwierdzona' for r in rows)
    t={r['key']:r for r in rows}
    assert t['kod-fizzbuzz']['audit_status_historyczny']=='no_specific_issue_found'
    assert 'F0011' in t['kod-fizzbuzz']['ustalenia_przekrojowe_f0001_f0017']
    assert 'F0288' in t['en-v-article-generic']['ustalenia_z_naglowkow']
    assert t['ds-topk-kod']['jawny_znany_ograniczony_przypadek'].startswith('F0250')
    assert t['linux-xargs']['kontrola_syntetyczna_shard07']


def test_stored_counts_are_not_a_sum_of_overlapping_categories(registry):
    s=registry['summary'];rows=registry['tasks']
    assert s['has_original_replay_record']==sum(bool(r['oryginalne_przyklady_replay']) for r in rows)
    assert s['has_scored_text_replay']==sum(any(c['status']=='scored' for c in r['oryginalne_przyklady_replay']) for r in rows)
    assert s['has_separate_executable_witness']==sum(bool(r['osobne_dowody_wykonywalne']) for r in rows)
    assert s['reference_selfcheck_1']==sum(r['test_wlasnego_wzorca']['score']==1 for r in rows)
    assert s['has_synthetic_shard07']==65


def test_csv_agrees_with_json_for_each_key_and_nested_evidence(registry, audit_artifact):
    with audit_artifact('rejestr-zadan-01-07.csv').open(encoding='utf-8',newline='') as f:
        csv_rows=list(csv.DictReader(f))
    rows=registry['tasks']
    assert len(csv_rows)==len(rows)==1234
    for c,j in zip(csv_rows,rows):
        assert c['key']==j['key'] and c['shard']==j['shard']
        for field in ('ustalenia_z_tabeli','ustalenia_z_naglowkow',
                      'ustalenia_przekrojowe_f0001_f0017','oryginalne_przyklady_replay',
                      'osobne_dowody_wykonywalne','test_wlasnego_wzorca'):
            assert json.loads(c[field])==j[field], (j['key'],field)


def test_source_hashes_match_attached_reports(registry):
    for name,expected in registry['summary']['source_sha256'].items():
        path=Path('/home/user/uploads')/name
        if not path.exists():pytest.skip('źródłowe załączniki niedostępne')
        assert hashlib.sha256(path.read_bytes()).hexdigest()==expected,name
