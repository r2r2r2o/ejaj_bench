"""test_0757_grupy_ocena_nie_sa_lapane_przez_prompt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_grupy_ocena_nie_sa_lapane_przez_prompt():
    """Nadpisane grupy oceny muszą wymagać treści, której nie ma w pytaniu.

    `_internal/grupy_ocena.py` powstał, bo 89 zadań dawało punkt za przepisanie treści:
    wymagane fragmenty (kody HTTP, litery 1-C/2-A/3-B, słowa „podmiot/orzeczenie")
    były dosłownie w prompcie. Ten test pilnuje OBU stron każdego wpisu.
    """
    from localbench.quality import _evaluate
    from localbench.tasks._internal.grupy_ocena import GRUPY_OCENA

    mapa = {t.key: t for t in TASKS}
    assert len(GRUPY_OCENA) >= 80, len(GRUPY_OCENA)
    zle = []
    for key, grupy in GRUPY_OCENA.items():
        t = mapa[key]
        assert isinstance(grupy, list) and grupy, key
        assert t.solution is not None, key
        wzorzec, opis_wzorca = _evaluate(t, t.solution)
        prompt, opis_promptu = _evaluate(t, t.prompt)
        if wzorzec < 1.0 or prompt >= 0.5:
            scores = f"{key}: wzorzec={wzorzec:.2f}, prompt={prompt:.2f}"
            if wzorzec < 1.0:
                scores += f"\n  diagnostyka wzorca: {opis_wzorca}"
            if prompt >= 0.5:
                scores += f"\n  diagnostyka promptu: {opis_promptu}"
            zle.append(scores)
    assert not zle, "nieoczekiwane oceny grup:\n" + "\n".join(zle[:10])

