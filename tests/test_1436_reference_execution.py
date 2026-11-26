"""test_1436_reference_execution — wyodrębnione z tests/test_shard08_code_references.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['solid-ocp','clean-refactor','clean-bledy','mat-det-kod',
 'mat-mnozenie-kod','v-top-mnozenie-macierzy','xml-parse'])
def test_reference_execution(key):
 t=get_task(key);answer=t.solution if '```' in t.solution else '```python\n'+t.solution+'\n```'
 score,detail=_evaluate(t,answer)
 assert score==1,(key,detail)

