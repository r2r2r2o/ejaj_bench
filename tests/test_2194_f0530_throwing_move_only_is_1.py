"""test_2194_f0530_throwing_move_only_is_1 — wyodrębnione z tests/test_shard10_f0530_throwing_move.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-gwarancja-wyjatkowa-kontenera")


NEG = (
    "Silna gwarancja (strong): rollback do poprzedniego stanu, nowy bufor "
    "tymczasowy i swap dopiero potem; sprzątanie destruktorami, bez wycieku. "
    "move_if_noexcept przy braku kopiowania wybiera przenoszenie nawet gdy move "
    "rzuca (noexcept fałsz) — wtedy częściowo zmodyfikowane źródło psuje "
    "rollback, więc trzeba słabszej obietnicy."
)


def test_f0530_throwing_move_only_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

