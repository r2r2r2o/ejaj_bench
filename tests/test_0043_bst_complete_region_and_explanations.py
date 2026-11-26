"""test_0043_bst_complete_region_and_explanations — wyodrębnione z tests/test_audit_ds_formats.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._numeric_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/shard06_numeric.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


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

