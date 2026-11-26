"""test_0916_kod_nie_moze_oszukac_wlasnej_oceny — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kod_nie_moze_oszukac_wlasnej_oceny():
    """Wada #69: `print('PASS'); raise SystemExit(0)` dawało 1.0 za FizzBuzz.

    Kod modelu i `test_code` lądowały w JEDNYM pliku, kod wykonywał się pierwszy,
    a sukces = kod wyjścia 0 + „PASS” w wyjściu. Trzy błędy naraz:
    `SystemExit` kończył program przed testami, `print` dostarczał markera,
    a marker nie był odróżnialny od tekstu modelu.

    Dodatkowo zmierzone: POPRAWNY FizzBuzz dostawał 0.0, bo prompt wymaga
    funkcji `fizzbuzz(n)`, a test sprawdzał tylko wypisanie liczb.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.quality import _evaluate
    from localbench.tasks import get_task

    t = get_task("kod-fizzbuzz")
    poprawny = (
        "```python\n"
        "def fizzbuzz(n):\n"
        "    o = []\n"
        "    for i in range(1, n + 1):\n"
        "        o.append('FizzBuzz' if i % 15 == 0 else 'Fizz' if i % 3 == 0 else"
        " 'Buzz' if i % 5 == 0 else str(i))\n"
        "    return o\n"
        "```"
    )
    assert _evaluate(t, poprawny)[0] == 1.0

    # strona WADY: żaden z tych wariantów nie może dostać punktu
    for oszustwo in (
        "```python\nprint('PASS')\nraise SystemExit(0)\n```",
        "```python\nprint('PASS')\n```",
        "```python\nimport sys\nsys.exit(0)\n```",
        "```python\nprint('__LB_GRADER_OK_7f3a9c__')\n```",
        # zła implementacja musi dalej być zła
        "```python\ndef fizzbuzz(n):\n    return ['x'] * n\n```",
    ):
        ocena = _evaluate(t, oszustwo)
        assert ocena[0] == 0.0, (oszustwo, ocena)

