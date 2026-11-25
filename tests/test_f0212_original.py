"""Oryginalne przykłady F0212; zapisy bez fakultatywnych ozdobników."""
import json
from pathlib import Path
import re
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

CASES=json.loads((Path(__file__).parent/'f0212_original.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['key'])
def test_sufficient_original_has_full_score(case):
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]==1
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_boundaries_are_not_substitute_for_full_line_matching():
    assert re.search(r'\b\d+\b','123 abc')
    assert not re.search(r'^\d+$','123 abc',re.M)
    t=get_task('regex-h-kotwica-wielolinijkowa')
    assert 'zamiast kotwic granice' not in t.solution
    assert 'albo użyj \\b' not in t.expect

def test_multiline_actually_matches_each_numeric_line():
    assert re.findall(r'^\d+$','123\n456',re.M)==['123','456']
    assert re.findall(r'^\d+$','123\n456')==[]

def test_backtracking_reversed_advice_does_not_pass():
    task=get_task('rx-h-katastrofalny-backtracking')
    bad='Zagnieżdżone kwantyfikatory powodują wykładniczy backtracking. Nie usuwaj zagnieżdżenia; RE2 nie pomaga.'
    assert _evaluate(task,bad)[0]<2/3
