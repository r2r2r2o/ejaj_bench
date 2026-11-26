"""test_0805_wzorce_re_nie_zwracaja_none_przy_wielu_watkach — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzorce_re_nie_zwracaja_none_przy_wielu_watkach():
    """`_lazy_re()` musi publikować KOMPLET wzorców, nie po jednym.

    Regresja: funkcja sprawdzała tylko `_RE_BOXED`, ale zwracała też
    `_RE_FINAL`. Przy `--jobs > 1` wątek mógł wejść w moment, gdy pierwsze
    pole było już ustawione, a drugie jeszcze nie — i dostać `None` zamiast
    skompilowanego wyrażenia. Wymuszony wyścig dawał 1000 trafień `None`
    na 7 wątków. Objawiałoby się jako pojedyncze `AttributeError` w losowych
    zadaniach matematycznych.
    """
    import localbench.tasks._internal.ext as E

    E._WZORCE = None
    bariera = threading.Barrier(8)
    bledy: list[str] = []

    def pracuj():
        bariera.wait()
        for _ in range(100):
            b, f, fn, ne = E._lazy_re_all()
            if None in (b, f, fn, ne):
                bledy.append("None w krotce wzorców")

    watki = [threading.Thread(target=pracuj) for _ in range(8)]
    for t in watki:
        t.start()
    for t in watki:
        t.join()

    assert not bledy, f"{len(bledy)}× zwrócono None zamiast wzorca"
    # sanity: wzorce nadal działają
    assert E._final_answer_segment("Odpowiedź: 42") == "42"
    assert E._final_answer_segment(r"\boxed{80}") == "80"

