"""B196: licznik `ok` w pierwszej linii nie jest booleanem."""
import json
import pytest
from tools import v3_audyt


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3','1')


@pytest.mark.parametrize('failure,expected_count,exit_code',[(False,5,0),(True,4,1)])
def test_stdout_i_plik_nie_myla_liczby_z_bool(failure,expected_count,exit_code,monkeypatch,tmp_path,capsys):
    original=v3_audyt._raport
    if failure:
        def fake_report(name,*args,**kwargs):
            result=original(name,*args,**kwargs)
            if name=='rejestr_i_LEVEL_WEIGHT':
                result.update(ok=False,bledy=['sztuczna awaria'],bledy_liczba=1)
            return result
        monkeypatch.setattr(v3_audyt,'_raport',fake_report)
    path=tmp_path/'audyt.json'
    code=v3_audyt.main(output=path,block=13)
    stdout=capsys.readouterr().out.splitlines()
    first=json.loads(stdout[0]);disk=json.loads(path.read_text(encoding='utf8'))
    assert code==exit_code
    assert type(first['ok']) is int and first['ok']==expected_count
    assert first['checks']==5
    assert first['wszystkie_ok'] is (not failure)
    assert disk['ok'] is (not failure)
    assert disk['podsumowanie']['ok']==expected_count
    assert len(stdout)>1  # cały stdout nie jest pojedynczym dokumentem JSON


def test_readme_rozroznia_status_i_licznik():
    from pathlib import Path
    readme=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8')
    assert 'wszystkie_ok' in readme
    assert 'liczbą udanych kontroli' in readme
    assert 'pierwsza linia' in readme
