"""Sprawdzanie nazwanych wyników i wybranych równoważnych zapisów logarytmu."""
import importlib.util
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

spec=importlib.util.spec_from_file_location('localbench.tasks._structure_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_structure_review.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

@pytest.mark.parametrize('answer',[
 'a: O(1), b: O(log n), c: O(n)',
 'a: O(1), b: O(log(n)), c: O(n)',
 'a: O(1), b: O(log_2(n)), c: O(n)',
 'a: O(1), b: O(log₂ n), c: O(n)',
 'a: O(1), b: O(ln(n)), c: O(n)',
])
def test_good(answer):
    assert m.complexity(answer)[0]==1

@pytest.mark.parametrize('answer',[
 'a: O(1), b: O(1/log n), c: O(n)',
 'a: O(log n), b: O(1), c: O(n)',
 'a: O(1), b: O(log log n), c: O(n)',
 'a: O(1), b: O(log_1 n), c: O(n)',
 'a: O(1), b: O(log(n)/n), c: O(n)',
 'a: O(1), b: O(log n), b: garbage, c: O(n)',
 'a: O(1), b: O(log n), b: O(1), c: O(n)',
])
def test_bad(answer):
    assert m.complexity(answer)[0]==0

def test_quality_dispatch():
    t=get_task('ds-zlozonosc-operacji');old=t.evaluator
    try:
        t.evaluator=m.complexity
        assert _evaluate(t,'a: O(1), b: O(log(n)), c: O(n)')[0]==1
        assert _evaluate(t,'a: O(1), b: O(1/log n), c: O(n)')[0]==0
        assert _evaluate(t,t.solution)[0]==1
        assert _evaluate(t,t.prompt)[0]<.5
    finally: t.evaluator=old
