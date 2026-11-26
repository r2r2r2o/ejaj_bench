"""test_1099_0096_0097_yaml_safe_loader_and_indentation — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0096_0097_yaml_safe_loader_and_indentation():
    task = get_task('yaml-u-bezpieczne-wczytywanie')
    assert 'UnsafeLoader' in task.solution and 'TypeError' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    tab = get_task('yaml-v-tabulator')
    assert 'tylko tabulatory' in tab.solution and 'globalnego zastępowania' in tab.solution
    assert _evaluate(tab, tab.solution)[0] == 1
    import yaml
    original = 'root:\n\titems: [a,b,c]\nmessage: "left\tright"\n'
    fixed = original.replace('\titems', '  items')
    assert yaml.safe_load(fixed)['message'] == 'left\tright'
    assert yaml.safe_load(original.replace('\t', '  '))['message'] != 'left\tright'

