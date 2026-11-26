"""test_1236_0168_reset_modes_swapped_effects — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0168_reset_modes_swapped_effects():
    t = get_task('git-v-trzy-drzewa')
    wrong = ('Katalog roboczy to pliki na dysku, indeks to staging, HEAD wskazuje bieżący commit. '
             'reset --soft nadpisuje indeks oraz katalog roboczy. reset --mixed (domyślny) '
             'zmienia tylko HEAD. reset --hard pozostawia indeks i pliki bez zmian.')
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, wrong)[0] < 1

