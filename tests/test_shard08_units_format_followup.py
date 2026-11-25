"""Równoważne zapisy liczb i pomyłki na początku pola."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

@pytest.mark.parametrize('a,b,c',[
 ('1000','3600','1000'),('1 000','3 600','1 000'),
 ('1000,0','3600,00','+1000.0'),('1\u00a0000','3\u00a0600','1\u00a0000')])
def test_equivalent_values(a,b,c):
 t=get_task('basic-jednostki');assert _evaluate(t,f'1) {a} m, 2) {b} s, 3) {c} B')[0]==1

@pytest.mark.parametrize('a',['1000.5','1000,1','10000','-1000','2000 (nie 1000)'])
def test_wrong_first_value(a):
 t=get_task('basic-jednostki');assert _evaluate(t,f'1) {a} m, 2) 3600 s, 3) 1000 B')[0]<1
