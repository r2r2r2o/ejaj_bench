"""Pełne answers nie nadpisuje raportów dla niehaszowalnych kluczy."""
import json
import subprocess
import sys
import pytest
from localbench import cli
from proc_zegar import zegar


@pytest.mark.parametrize('bad', [[1], {'private': 'value'}])
@pytest.mark.parametrize('later', [False, True])
def test_bledny_klucz_wskazuje_plik_pole_i_nie_zapisuje(bad, later, tmp_path, capsys):
    normal = {'name': 'normal', 'quality': {'tasks': [{'key':'unknown', 'score':1, 'level':1}]}}
    invalid = {'name': 'other', 'quality': {'tasks': [{'key': bad, 'score':1, 'level':1}]}}
    models = [normal, invalid] if later else [invalid]
    source = tmp_path/'in.json'; source.write_text(json.dumps({'models':models}), encoding='utf8')
    orig = source.read_bytes()
    out, csv = tmp_path/'out.md', tmp_path/'out.csv'
    out.write_text('MD_SENTINEL'); csv.write_text('CSV_SENTINEL')
    rc = cli.main(['answers', str(source), '--out', str(out), '--csv', str(csv)])
    msg = capsys.readouterr().out
    assert rc == 2 and str(source) in msg and 'key' in msg
    assert 'private' not in msg and 'value' not in msg
    assert out.read_text() == 'MD_SENTINEL' and csv.read_text() == 'CSV_SENTINEL'
    assert source.read_bytes() == orig


@pytest.mark.parametrize('key', [None, False, 0, '', [], {}, 'unknown', 2])
def test_klucze_falsy_lub_hashowalne_bez_nowej_odmowy(key, tmp_path):
    source, md, csv = tmp_path/'in.json', tmp_path/'out.md', tmp_path/'out.csv'
    source.write_text(json.dumps({'models':[{'name':'a', 'quality': {'tasks':[
        {'key':key, 'score':1, 'level':1, 'domain':'fake', 'answer':'a'}]}}]}), encoding='utf8')
    assert cli.main(['answers', str(source), '--out', str(md), '--csv', str(csv)]) == 0
    assert md.exists() and csv.exists()


def test_rzeczywisty_proces_wskazuje_plik_i_pole(tmp_path):
    source = tmp_path/'input.json'; source.write_text('{"models":[{"name":"m","quality":{"tasks":[{"key":["sensitive"]}]}}]}')
    md, csv = tmp_path/'out.md', tmp_path/'out.csv'
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source), '--out', str(md), '--csv', str(csv)],
                       capture_output=True, text=True, timeout=zegar(40))
    assert p.returncode == 2 and str(source) in p.stdout and 'key' in p.stdout
    assert 'sensitive' not in p.stdout and 'Traceback' not in p.stderr
    assert not md.exists() and not csv.exists()
