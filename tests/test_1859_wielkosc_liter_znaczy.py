"""test_1859_wielkosc_liter_znaczy — wyodrębnione z tests/test_shard10_f0458_rot13_cipher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rot13")


def test_wielkosc_liter_znaczy():
    # ROT13('Hello') to 'Uryyb', nie 'URYYB' ani 'uryyb'.
    for zly in ("ROT13: URYYB — bez klucza, trywialnie odwracalne, brak poufności.",
                "ROT13: uryyb — bez klucza, trywialnie odwracalne, brak poufności."):
        assert _evaluate(TASK, zly)[0] < 2 / 3, zly

