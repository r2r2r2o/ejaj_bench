"""test_2128_runes_only_nie_przechodzi — wyodrębnione z tests/test_shard10_f0513_rune_not_grapheme.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-string-vs-rozmiar")


RUNES_ONLY = ("string.Length liczy jednostki UTF-16 (code units), a znak spoza BMP zajmuje "
              "parę surrogatów. Poprawnie: wyliczyć runy (Rune) — każdy Rune to jeden znak.")


def test_runes_only_nie_przechodzi():
    assert _evaluate(TASK, RUNES_ONLY)[0] < 2 / 3

