"""Odmowa jednego nieobsługiwanego typu, bez udawania walidacji formatu."""
import json
import subprocess
import sys
import pytest
from localbench import cli
from proc_zegar import zegar


@pytest.mark.parametrize('bad', [True, 3, 1.5, ['secret'], {'token': 'private'}])
@pytest.mark.parametrize('later', [False, True])
def test_truthy_napis_niebedacy_tekstem_odrzucony_przed_wyjscia(bad, later, tmp_path, capsys):
    good = {'name': 'a', 'quality': {'tasks':[{'key':'good', 'answer':'text', 'score':1}]}}
    broken = {'name': 'b', 'quality': {'tasks':[{'key':'bad', 'answer':bad, 'score':1}]}}
    source = tmp_path/'source.json'; source.write_text(json.dumps({'models':[good,broken] if later else [broken]}))
    before = source.read_bytes()
    md, csv = tmp_path/'out.md', tmp_path/'out.csv'
    md.write_text('MD_SENTINEL'); csv.write_text('CSV_SENTINEL')
    rc = cli.main(['answers', str(source), '--out', str(md), '--csv', str(csv)])
    text = capsys.readouterr().out
    assert rc == 2 and str(source) in text and '.answer' in text
    assert 'secret' not in text and 'private' not in text
    assert source.read_bytes() == before and md.read_text() == 'MD_SENTINEL' and csv.read_text() == 'CSV_SENTINEL'


@pytest.mark.parametrize('answer', [None, False, 0, '', [], {}, 'tekst'])
def test_dotychczasowe_falsy_i_tekst_bez_nowej_odmowy(answer, tmp_path):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'a','quality':{'tasks':[
        {'key':'fake','answer':answer,'score':1, 'level':1, 'domain':'fake'}]}}]}))
    assert cli.main(['answers', str(source), '--out', str(md), '--csv', str(csv)]) == 0
    assert md.exists() and csv.exists()


def test_brak_klucza_pomija_nieobslugiwany_answer_jak_dawniej(tmp_path):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'a','quality':{'tasks':[{'answer':[1]}]}}]}))
    assert cli.main(['answers', str(source), '--out', str(md), '--csv', str(csv)]) == 0


def test_error_only_nie_generuje_pelnego_raportu_i_nie_waliduje_odpowiedzi(tmp_path, capsys):
    source = tmp_path/'in.json'; source.write_text(json.dumps({'models':[{'name':'a','quality':{'tasks':[
        {'key':'fake','answer':[1], 'error':True}]}}]}))
    assert cli.main(['answers', str(source), '--errors-only']) == 0
    assert 'fake' in capsys.readouterr().out


def test_real_cli_odmowa_bez_tracebacku(tmp_path):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text('{"models":[{"name":"m","quality":{"tasks":[{"key":"k","answer":["private"]}]}}]}')
    p = subprocess.run([sys.executable,'-m','localbench','answers',str(source),'--out',str(md),'--csv',str(csv)],capture_output=True,text=True,timeout=zegar(40))
    assert p.returncode == 2 and str(source) in p.stdout and '.answer' in p.stdout
    assert 'private' not in p.stdout and 'Traceback' not in p.stderr
    assert not md.exists() and not csv.exists()


def test_filtr_only_wrong_nie_ukrywa_nieobslugiwanej_odpowiedzi(tmp_path, capsys):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'a','quality':{'tasks':[
        {'key':'fake','answer':[1], 'score':1}]}}]}))
    assert cli.main(['answers', str(source), '--only-wrong', '--out', str(md), '--csv', str(csv)]) == 2
    assert '.answer' in capsys.readouterr().out and not md.exists() and not csv.exists()
