import json
from fractions import Fraction
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

CASES=json.loads((Path(__file__).parent/'f0001_f0012_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_cases_against_active_prompt(case):
    task=get_task(case['key']);score,_=_evaluate(task,case['answer'])
    # F0001: zadanie zostało wcześniej zmienione z odpływu 8h na 9h.
    accepted=case['finding'] in ('F0002','F0003','F0009','F0012')
    assert (score>=2/3)==accepted
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<2/3

def test_f0001_original_and_current_rates_are_distinct():
    assert 1/(Fraction(1,6)+Fraction(1,12)-Fraction(1,8))==8
    assert 1/(Fraction(1,6)+Fraction(1,12)-Fraction(1,9))==Fraction(36,5)
    t=get_task('rozum-zbiornik')
    assert 'w 9 godzin' in t.prompt
    assert _evaluate(t,'7,2 godziny')[0]==1
    assert _evaluate(t,'8 godzin')[0]==0

def test_f0002_ring_queue_arithmetic():
    assert (1-4)%5==2

def test_f0012_weighted_average():
    assert Fraction(10*4000+30*8000,40)==7000

@pytest.mark.parametrize('answer',[
 'Australia: Canberra, Kanada: Ottawa, Brazylia: Brasília, Indie: New Delhi',
 'Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi lub Mumbai',
 'Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: Canberra',
 'Australia: Canberra\nAustralia: Canberra\nKanada: Ottawa\nBrazylia: Brasília',
])
def test_f0004_strict_format_and_pairs(answer):
    assert _evaluate(get_task('wiedza-stolice'),answer)[0]==0

@pytest.mark.parametrize('answer',['2004 / 1989 / 1969','2004\n1989\n1970','2004 r.\n1989\n1969','2004\n1989\n1969\nkomentarz'])
def test_f0005_order_and_requested_lines(answer):
    assert _evaluate(get_task('wiedza-daty'),answer)[0]==0
