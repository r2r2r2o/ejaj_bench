"""F0245: complete labeled result, not just a valid leading prefix."""
import importlib.util
from pathlib import Path
from localbench.tasks import get_task

spec=importlib.util.spec_from_file_location('localbench.tasks._numeric_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_shard06_numeric.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def test_bst_complete_region_and_explanations():
    ev=m.sequence('bst')
    good=['Pre-order: 50, 30, 20, 40, 70, 60, 80',
          'Pre-order: [50, 30, 20, 40, 70, 60, 80]',
          'Pre-order: 50, 30, 20, 40, 70, 60, 80 (korzeń, lewe, prawe).',
          'Pre-order: 50, 30, 20, 40, 70, 60, 80\nDrzewo ma 7 węzłów.']
    bad=['Pre-order: 50, 30, 20, 40, 70, 60, 80, 99',
         'Pre-order: 50, 30, 20, 40, 70, 60, 80xyz',
         'Pre-order: 50, 30, 20, 40, 70, 60, 80; 99',
         'Pre-order: [50, 30, 20, 40, 70, 60, 80',
         'Pre-order: 50, 30, 20, 40, 70, 60, 80\nPre-order: 99']
    for a in good: assert ev(a)[0] == 1, (a,ev(a))
    for a in bad: assert ev(a)[0] == 0, (a,ev(a))
    t=get_task('ds-bst-przejscie')
    assert ev(t.solution)[0] == 1 and ev(t.prompt)[0] == 0

def test_heap_full_list_and_explanation():
    ev=m.sequence('heap');t=get_task('ds-kopiec-min')
    assert ev(t.solution)[0] == 1
    assert ev('Kopiec: [1, 3, 8, 5, 99]')[0] == 0
    assert ev('Kopiec: [1, 3, 8, 5]\nLiczba węzłów: 4')[0] == 1
    assert ev(t.prompt)[0] == 0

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
