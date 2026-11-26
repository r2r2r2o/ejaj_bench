"""test_2092_odwrotne_rady_nie_przechodza — wyodrębnione z tests/test_shard10_f0504_review_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-review")


REVERSED = ("1) Dodaj ToList() jeszcze wcześniej, żeby wszystko było w pamięci.\n"
            "2) Twórz AppDbContext ręcznie przez new — DI tylko spowalnia.\n"
            "3) Włącz śledzenie zmian (tracking), żeby EF pilnował encji.")


def test_odwrotne_rady_nie_przechodza():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3

