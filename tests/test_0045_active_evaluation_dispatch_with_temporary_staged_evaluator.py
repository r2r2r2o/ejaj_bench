"""test_0045_active_evaluation_dispatch_with_temporary_staged_evaluator — wyodrębnione z tests/test_audit_ds_formats.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._numeric_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/shard06_numeric.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


def test_active_evaluation_dispatch_with_temporary_staged_evaluator():
    from localbench.quality import _evaluate
    for key,case,bad in [
        ('ds-bst-przejscie','bst','Pre-order: 50, 30, 20, 40, 70, 60, 80xyz'),
        ('ds-kopiec-min','heap','Kopiec: [1, 3, 8, 5, 99]')]:
        task=get_task(key); old=task.evaluator
        try:
            task.evaluator=m.sequence(case)
            assert _evaluate(task,task.solution)[0] == 1
            assert _evaluate(task,bad)[0] < 2/3
            assert _evaluate(task,task.prompt)[0] < .5
        finally:
            task.evaluator=old

