"""test_0044_heap_full_list_and_explanation — wyodrębnione z tests/test_audit_ds_formats.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._numeric_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/shard06_numeric.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


def test_heap_full_list_and_explanation():
    ev=m.sequence('heap');t=get_task('ds-kopiec-min')
    assert ev(t.solution)[0] == 1
    assert ev('Kopiec: [1, 3, 8, 5, 99]')[0] == 0
    assert ev('Kopiec: [1, 3, 8, 5]\nLiczba węzłów: 4')[0] == 1
    assert ev(t.prompt)[0] == 0

