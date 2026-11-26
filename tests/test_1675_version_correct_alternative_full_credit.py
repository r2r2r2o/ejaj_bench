"""test_1675_version_correct_alternative_full_credit — wyodrębnione z tests/test_shard09_f0407_filtered_include.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-v-include-i-filtrowanie-nawigacji'


INTRODUCED_IN_FIVE = (
    "Filtrowane Include (Where w Include) wprowadziło dopiero EF Core 5 — w wersji 3 filtr się nie kompilował. "
    "W nowszych filtr działa na poziomie całej kolekcji i wynik zależy od trackera. Właściwe rozwiązanie to projekcja "
    "do DTO (Select), a gdy niemożliwa — filtrowane Include z AsNoTracking i SplitQuery."
)


def test_version_correct_alternative_full_credit():
    assert _evaluate(get_task(KEY), INTRODUCED_IN_FIVE)[0] == 1.0

