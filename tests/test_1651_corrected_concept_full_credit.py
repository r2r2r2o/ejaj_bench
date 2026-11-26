"""test_1651_corrected_concept_full_credit — wyodrębnione z tests/test_shard09_f0400_count_slots.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_corrected_concept_full_credit():
    t = get_task('terraform-h-licznik-indeks')
    ans = ('count identyfikuje indeksem; adresy 0 i 1 zostają, ale dostają nowe atrybuty sąsiada; '
           'slot 2 znika; skoro atrybut wymusza wymianę (ForceNew), planuje przebudowę; '
           'rozwiązanie for_each z mapą, identyfikacja po nazwie.')
    assert _evaluate(t, ans)[0] == 1.0

