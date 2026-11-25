"""Wykonanie wzorców kodowych w repozytoryjnym izolowanym workerze.

To samozgodność z obecnymi test_code, nie niezależna gwarancja pełnej specyfikacji.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

@pytest.mark.parametrize('key',['solid-ocp','clean-refactor','clean-bledy','mat-det-kod',
 'mat-mnozenie-kod','v-top-mnozenie-macierzy','xml-parse'])
def test_reference_execution(key):
 t=get_task(key);answer=t.solution if '```' in t.solution else '```python\n'+t.solution+'\n```'
 score,detail=_evaluate(t,answer)
 assert score==1,(key,detail)
