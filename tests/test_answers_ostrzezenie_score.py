"""Syntetyczna diagnostyka braków score nie zmienia oceny ani eksportu CSV."""
import math
import pytest
from localbench import answers_report

MISSING = object()


def document(score=MISSING, error=None):
    rec = {'key': 'synthetic-task', 'domain': 'fake', 'level': 1, 'answer': 'hello'}
    if score is not MISSING:
        rec['score'] = score
    if error is not None:
        rec['error'] = error
    return {'meta': {}, 'models': [{'name': 'synthetic', 'quality': {'tasks': [rec]}}]}


@pytest.mark.parametrize('value', [MISSING, None, True, False, {}, 'n/a', float('nan'),
                                   float('inf'), -0.1, 1.1, '0,5'])
def test_sygnal_podejrzanego_score_przy_braku_bledu(tmp_path, value):
    d = document(value)
    out = tmp_path/'out.md'
    answers_report.write_details(d, str(out))
    text = out.read_text(encoding='utf-8')
    assert 'podejrzany score lub jego brak' in text
    assert 'audyt_score_wynikow.py' in text
    assert '1' in text and 'nie potwierdza' in text


@pytest.mark.parametrize('value,error', [(0, None), (1, None), ('0.5', None),
                                         (None, True), (MISSING, True)])
def test_brak_nowego_sygnalu(value, error, tmp_path):
    out = tmp_path/'out.md'
    answers_report.write_details(document(value, error), str(out))
    assert 'podejrzany score lub jego brak' not in out.read_text(encoding='utf-8')


def test_suma_dotyczy_zapisanych_rekordow_nie_tylko_filtra(tmp_path):
    d = document(None)
    d['models'].append({'name': 'other', 'quality': {'tasks': [
        {'key': 'other-fake', 'domain': 'fake', 'level': 1, 'score': True, 'answer': 'hello'}]}})
    out = tmp_path/'out.md'; answers_report.write_details(d, str(out), only_wrong=True)
    text = out.read_text(encoding='utf-8')
    assert 'w 2 zapisanych rekordach' in text and 'podejrzany score lub jego brak' in text


def test_csv_i_wiersze_bez_zmiany(tmp_path, monkeypatch):
    d = document(None)
    csv1, csv2 = tmp_path/'one.csv', tmp_path/'two.csv'
    md1, md2 = tmp_path/'one.md', tmp_path/'two.md'
    rows_before = answers_report.build_rows(d)
    answers_report.write_details(d, str(md1)); answers_report.write_csv(d, str(csv1))
    with monkeypatch.context() as m:
        m.setattr(answers_report, '_liczba_podejrzanych_score', lambda _: 0, raising=False)
        answers_report.write_details(d, str(md2)); answers_report.write_csv(d, str(csv2))
    rows_after = answers_report.build_rows(d)
    assert rows_after == rows_before and rows_after[0]['score'] == 0.0
    assert csv1.read_bytes() == csv2.read_bytes()
    lines = md1.read_text(encoding='utf-8').splitlines()
    lines = [line for line in lines if 'podejrzany score lub jego brak' not in line]
    assert '\n'.join(lines) == md2.read_text(encoding='utf-8').rstrip('\n')


def test_brak_oraz_puste_lub_pominiete_quality_nie_potwierdzaja_poprawnosci():
    for d in ({'models': []}, {'models': [{'name': 'm'}]},
              {'models': [{'name': 'm', 'quality': {'tasks': []}}]}):
        assert answers_report._liczba_podejrzanych_score(d) == 0


def test_zlicza_tylko_rekordy_bez_truthy_error():
    d = document(None)
    tasks = d['models'][0]['quality']['tasks']
    tasks += [{'key': 's1', 'score': 'x', 'error': True},
              {'key': 's2', 'score': 'x', 'error': False},
              {'key': 's3', 'score': 1}, None]
    assert answers_report._liczba_podejrzanych_score(d) == 2
