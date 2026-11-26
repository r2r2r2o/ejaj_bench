"""test_2093_dobra_odpowiedz_wlasnymi_slowami_przechodzi — wyodrębnione z tests/test_shard10_f0504_review_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-review")


def test_dobra_odpowiedz_wlasnymi_slowami_przechodzi():
    odp = ("1) ToList pobiera całą tabelę do pamięci — przenieś filtr Where przed ToList, żeby filtrowała baza.\n"
           "2) Kontekst jest tworzony ręcznie zamiast przez kontener — wstrzyknij DbContext przez DI (scoped).\n"
           "3) Zbędne śledzenie encji — dodaj AsNoTracking do zapytania tylko do odczytu.")
    assert _evaluate(TASK, odp)[0] == 1.0

