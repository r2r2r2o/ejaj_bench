"""test_1726_old_no_warning_claim_loses_scope_group — wyodrębnione z tests/test_shard09_f0422_sizeof_warning.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-h-sizeof-tablicy-w-funkcji'


OLD = ('Tablica jako argument rozpada się na wskaźnik. sizeof daje rozmiar wskaźnika, 8 bajtów. '
       'W main rozmiar tablicy 40. Kompilator nie ostrzega przy -Wall, bo kod formalnie poprawny. '
       'Poprawka: makro ROZMIAR_TAB albo const size_t z sizeof(tab) / sizeof(tab[0]).')


def test_old_no_warning_claim_loses_scope_group():
    # Skala karty zmieniła się w partii 1045–1119; ta odpowiedź nadal nie jest pełna.
    assert _evaluate(get_task(KEY), OLD)[0] < 1

