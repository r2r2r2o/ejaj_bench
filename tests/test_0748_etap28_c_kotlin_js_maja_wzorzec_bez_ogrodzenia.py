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
    from localbench.native import toolchain_status as status_native
    from localbench.native_ext import toolchain_status as status_ext
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate
    import shutil

    # Każdy badany `kind` potrzebuje innego narzędzia. Brak narzędzia to
    # pominięcie infrastrukturalne (README: „Narzędzia systemowe”), nie ocena
    # wzorca — dotąd strażnik był tylko dla Kotlina, więc na hoście bez JDK
    # test wybuchał `INFRASTRUKTURA: brak javac/java w PATH` zamiast sprawdzić
    # rozpoznawanie gołych wzorców.
    nat, ext = status_native(), status_ext()
    dostepne = {"c": nat["c"]["ok"], "cpp": nat["cpp"]["ok"], "java": nat["java"]["ok"],
                "kotlin": ext["kotlin"]["ok"], "js": bool(shutil.which("node"))}
    zle = []
    for t in get_tasks():
        if t.kind not in ("c", "cpp", "kotlin", "java", "js"):
            continue
        if not dostepne[t.kind]:
            continue  # brak narzędzia: weryfikuje maszyna z pełnym toolchainem
        if not t.solution:
            continue
        sc, det = _evaluate(t, t.solution)
        if sc < 1.0:
            zle.append((t.key, t.kind, round(sc, 2), det[:60]))
    assert not zle, zle[:12]

