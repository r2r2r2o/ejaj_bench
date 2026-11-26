"""test_0987_f0032_deepcopy_preserves_alias_and_new_rows_do_not — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy
from localbench.tasks import get_task

def test_f0032_deepcopy_preserves_alias_and_new_rows_do_not():
    x=copy.deepcopy([[0]*3]*3);x[0][0]=1
    assert x[0] is x[1] and x==[[1,0,0]]*3
    y=[[0]*3 for _ in range(3)];y[0][0]=1
    assert y[0] is not y[1] and y[1][0]==0
    assert 'Deepcopy całej' in get_task('debug-v-referencja-wspoldzielona').solution

