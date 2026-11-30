"""B145: niepewność nie jest zgadywaniem, CLI nie zwraca wrażliwych wejść."""
import json,os,subprocess,sys
from pathlib import Path
import pytest
from localbench.v3.self_grade_summary_audit import audit_self_grade_summary


def test_nieporownywalne_gdy_rekord_nieobiektowy():
 d={'models':[{'quality':{'tasks':[None,{'self_grade_pct':50}],
    'self_grade_numeric_count':100,'self_grade_pct':100}}]}
 r=audit_self_grade_summary(d)
 assert r['status']=='niepelne_dane' and r['niepelne_dane']
 assert r['sygnaly']['rozne_liczniki']==r['sygnaly']['rozne_srednie']==0
 assert r['sygnaly']['wartosci_numeryczne']==1


def test_null_srednia_przy_liczbach_jest_jawna_sprzecznosc():
 d={'models':[{'quality':{'tasks':[{'self_grade_pct':0}],
    'self_grade_numeric_count':1,'self_grade_pct':None,'self_grade_weighted_pct':0}}]}
 r=audit_self_grade_summary(d)
 assert r['status']=='ostrzezenia' and not r['niepelne_dane']
 assert r['sygnaly']['rozne_srednie']==1


def test_blokowanie_wielkich_zagregowanych_intow_bez_ujawnienia():
 d={'models':[{'quality':{'tasks':[], 'self_grade_numeric_count':10**5000,
                           'self_grade_pct':10**5000}}]}
 r=audit_self_grade_summary(d)
 assert r['status']=='ostrzezenia' and r['niepelne_dane']
 assert r['sygnaly']['bledna_srednia']==1 and r['sygnaly']['rozne_liczniki']==1

@pytest.mark.parametrize('bad',[
 '{"models":[],"models":[]}', '{"models":[{"x":NaN}]}', '{"models":[{"x":1e400}]}',
 '{"secret-a":"bad-json"', '[1,2,3] trailing',
])
def test_cli_bledny_json_jednoznaczny_i_bez_danych(tmp_path,bad):
 file=tmp_path/'secret-path';file.write_text(bad,encoding='utf-8')
 script=Path(__file__).resolve().parents[1]/'tools/audyt_samooceny.py'
 r=subprocess.run([sys.executable,str(script),str(file)],text=True,capture_output=True)
 assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'
 assert 'secret-' not in r.stdout+r.stderr


def test_cli_brak_pliku_i_argumentu_bez_sciezki(tmp_path):
 script=Path(__file__).resolve().parents[1]/'tools/audyt_samooceny.py'
 for args in ([str(tmp_path/'secret-path')],[]):
  r=subprocess.run([sys.executable,str(script),*args],text=True,capture_output=True)
  assert r.returncode==2 and json.loads(r.stdout)['status']=='nieznany'
  assert 'secret-' not in r.stdout+r.stderr
