"""test_0018_quality_dispatch — wyodrębnione z tests/test_audit_big_o_notation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._structure_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/structure_review.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


def test_quality_dispatch():
    t=get_task('ds-zlozonosc-operacji');old=t.evaluator
    try:
        t.evaluator=m.complexity
        assert _evaluate(t,'a: O(1), b: O(log(n)), c: O(n)')[0]==1
        assert _evaluate(t,'a: O(1), b: O(1/log n), c: O(n)')[0]==0
        assert _evaluate(t,t.solution)[0]==1
        assert _evaluate(t,t.prompt)[0]<.5
    finally: t.evaluator=old

