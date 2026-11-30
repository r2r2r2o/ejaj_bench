"""B143: liczba numerycznych samoocen ≠ liczba odpowiedzianych tasków."""
import json
import pytest
from localbench.scoring import summarize,self_grade_by_level,self_grade_value
from localbench.result_store import zapisz_checkpoint


def row(level=1,**fields):return {'key':'fake','domain':'matematyka','level':level,'score':.5,**fields}

@pytest.mark.parametrize('value,expected',[
 (None,0),(True,0),(False,0),(float('nan'),0),(float('inf'),0),(-1,0),(101,0),([],0),('x',0),
 (0,1),(100,1),('42.5',1),(.5,1)])
def test_numeryczny_licznik_zgodny_z_filtrem_sredniej(value,expected):
 r=row(self_grade_pct=value);q=summarize([r]);levels=q['self_grade_by_level']
 assert q['self_grade_numeric_count']==expected and levels['1']['numeric_count']==expected
 assert levels['1']['count']==1 and q['by_level']['1']['self_grade_count']==1
 assert expected==int(self_grade_value(r) is not None)


def test_jedna_ze_stu_i_historia_zachowana():
 rows=[row() for _ in range(100)];rows[0]['self_grade_pct']=100
 q=summarize(rows)
 assert q['self_grade_numeric_count']==q['self_grade_by_level']['1']['numeric_count']==1
 assert q['self_grade_by_level']['1']['count']==q['by_level']['1']['self_grade_count']==100
 assert q['self_grade_pct']==q['self_grade_weighted_pct']==100
 assert q['score']==50 and q['pct']==50 and q['max']==100


def test_error_task_excluded_but_self_grade_error_is_not_success_signal():
 rows=[row(self_grade_pct=0),row(self_grade_pct='30'),row(level=2,self_grade_pct=60,self_grade_error='fake error'),
       row(level=2,self_grade_pct=70,error=True),row(level=2,self_grade_pct=None)]
 q=summarize(rows)
 assert q['self_grade_numeric_count']==3
 assert q['self_grade_by_level']['1']['numeric_count']==2
 assert q['self_grade_by_level']['2']['numeric_count']==1
 assert q['self_grade_by_level']['2']['count']==2
 assert q['self_grade_pct']==30


def test_brak_samooceny_i_brak_zadan():
 assert summarize([])['self_grade_numeric_count']==0
 q=summarize([row(),row(level=2)])
 assert q['self_grade_pct'] is None and q['self_grade_numeric_count']==0
 assert all(v['numeric_count']==0 for v in q['self_grade_by_level'].values())


def test_count_does_not_treat_bool_numeric():
 q=self_grade_by_level([row(self_grade_pct=True),row(self_grade_pct=42)])
 assert q['1']['count']==2 and q['1']['numeric_count']==1


def test_checkpoint_rowniez_podaje_liczbe_wartosci_numerycznych(tmp_path):
 rows=[row(self_grade_pct=100),row(),row(self_grade_pct=True),row(self_grade_pct=50,error=True)]
 path=tmp_path/'checkpoint.json'
 assert zapisz_checkpoint(str(path),rows,4,'fake',0,0,'') is True
 checkpoint=json.loads(path.read_text())
 assert checkpoint['self_grade']['numeric_count']==1
 assert checkpoint['self_grade']['numeric_count']==summarize(rows)['self_grade_numeric_count']
 assert checkpoint['self_grade']['mean_pct']==100
 assert checkpoint['self_grade']['weight_in_ranking']==0.0
 assert checkpoint['tasks']==rows
