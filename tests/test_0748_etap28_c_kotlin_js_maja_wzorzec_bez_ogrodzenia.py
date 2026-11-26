"""test_0748_etap28_c_kotlin_js_maja_wzorzec_bez_ogrodzenia — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap28_c_kotlin_js_maja_wzorzec_bez_ogrodzenia():
    """Wzorce C/C++, Kotlin i JS bez ogrodzenia ``` muszą być rozpoznane jako kod.

    `extract_code` przy braku ogrodzenia sprawdzał tylko Pythona — goły kod C,
    Kotlin czy JS był odrzucany („brak bloku kodu”), a wzorzec oceniany na 0.
    """
    from localbench.native_ext import toolchain_status
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate
    kt_ok = toolchain_status()["kotlin"]["ok"]
    zle = []
    for t in get_tasks():
        if t.kind not in ("c", "cpp", "kotlin", "java", "js"):
            continue
        if t.kind == "kotlin" and not kt_ok:
            continue  # brak toolchainu: weryfikuje siostrzany test z kotlinc
        if not t.solution:
            continue
        sc, det = _evaluate(t, t.solution)
        if sc < 1.0:
            zle.append((t.key, t.kind, round(sc, 2), det[:60]))
    assert not zle, zle[:12]

