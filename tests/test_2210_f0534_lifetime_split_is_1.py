"""test_2210_f0534_lifetime_split_is_1 — wyodrębnione z tests/test_shard10_f0534_return_exception.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-h-referencja-do-obiektu-tymczasowego")


NEG = (
    "W C++17 bezpośrednie wiązanie lokalnej stałej referencji wydłuża (wydłuż, "
    "lifetime, czas życia) obiekt tymczasowy (temporary) — ale return to wyjątek: "
    "koniec pełnego wyrażenia (średnik) niszczy wynik, wraca wisząca (dangling, "
    "nie istnieje). Zwracaj przez wartość: std::string nazwa."
)


def test_f0534_lifetime_split_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

