"""B118: redukcja ryzyka, nie test wykonania w Excelu/LibreOffice."""
import csv
import pytest
from localbench.answers_report import _bezpieczna_komorka, write_csv

@pytest.mark.parametrize('s',[
    '＝1+1','＋SUM(A1)','－2+3','＠SUM(A1)',
    '  =1+1','  +1+1','  -2+3','  @SUM(A1)',
    '  ＝1+1','  \t=1+1','+１２','\t-2','\r+3','  \t-2',
])
def test_dodatkowy_podejrzany_prefiks_jest_oznaczony(s):
    assert _bezpieczna_komorka(s) == "'"+s

@pytest.mark.parametrize('s',['-2','+3.5','  -2','  +3.5','normalny tekst','-2 pkt','hello\nworld'])
def test_zachowane_poprzednie_zasady(s):
    expected="'"+s if s=='-2 pkt' else s.replace('\n',' ⏎ ')
    assert _bezpieczna_komorka(s)==expected


def test_csv_round_trip_w_jednej_komorce(tmp_path):
    answer='  ＝1+1";=2+2'
    data={'models':[{'name':'m','quality':{'tasks':[{'key':'fake-key','answer':answer,'score':1.0}]}}]}
    path=tmp_path/'x.csv';write_csv(data,str(path))
    with path.open(encoding='utf-8-sig',newline='') as fh:
        rows=list(csv.DictReader(fh,delimiter=';'))
    assert len(rows)==1 and rows[0]['answer']=="'"+answer
