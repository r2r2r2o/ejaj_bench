"""test_0042_0246 — wyodrębnione z tests/test_audit_ds_amortized.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def test_0246():
    t=get_task('ds-zlozonosc-operacji')
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,'a: O(1), b: O(1/log n), c: O(n)')[0]==pytest.approx(2/3)
    assert _evaluate(t,'a: O(log n), b: O(1), c: O(n)')[0]==pytest.approx(1/3)
    assert _evaluate(t,t.prompt)[0]<.5
    t=get_task('ds-v-amortyzowany-koszt')
    bad='Przy podwojeniu pojemności pojedyncze przepisanie kopiuje wszystkie elementy. Amortyzowany koszt każdej operacji dopisania jest logarytmiczny.'
    assert _evaluate(t,bad)[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<.5

