"""test_2129_graphemes_przechodzi — wyodrębnione z tests/test_shard10_f0513_rune_not_grapheme.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-string-vs-rozmiar")


GRAPHEMES = ("string.Length liczy jednostki UTF-16 (code units), a znak spoza BMP zajmuje "
             "parę surrogatów. Poprawnie liczyć elementy graficzne przez "
             "StringInfo.LengthInTextElements — jeden grapheme to czasem kilka skalarów.")


def test_graphemes_przechodzi():
    assert _evaluate(TASK, GRAPHEMES)[0] == 1.0

