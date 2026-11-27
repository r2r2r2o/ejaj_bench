"""test_0848_przepisana_dyrektywa_jezykowa_nie_daje_punktu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_przepisana_dyrektywa_jezykowa_nie_daje_punktu():
    """Dyrektywa doklejana do promptu nie może być źródłem punktów.

    Wada zmierzona po wprowadzeniu dyrektywy (B.3): model przepisuje znacznik
    „[Język: …]" na początku odpowiedzi, a zawarte w nim słowa („polsku", „kod",
    „odpowiedź") trafiały grupy kryteriów w kilku zadaniach — sama dyrektywa
    dawała 0,25 punktu. W `rx()` było gorzej: linia „[Język: odpowiedź po
    polsku.]" kompiluje się jako wyrażenie regularne (klasa znaków) i jako
    „wzorzec" dawała 0,75.

    Poprawka: znacznik jest odsiewany PRZED oceną, w jednym miejscu (`_evaluate`).
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks, language_directive

    for t in get_tasks():
        d = language_directive(t)
        if not d:
            continue
        ocena, detal = _evaluate(t, d)
        assert ocena == 0.0, f"{t.key}: sama dyrektywa daje {ocena:.2f} ({detal[:50]})"

    # a treść odpowiedzi z doklejoną dyrektywą ocenia się tak samo jak bez niej
    rej = {t.key: t for t in get_tasks()}
    for key in ("rx-slowa-palindrom", "ml-v-prog-decyzyjny", "wiedza-daty"):
        t = rej[key]
        ref = t.solution or t.expect or ""
        assert _evaluate(t, ref)[0] == 1.0, key
        assert _evaluate(t, f"{language_directive(t)}\n{ref}")[0] == 1.0, key

