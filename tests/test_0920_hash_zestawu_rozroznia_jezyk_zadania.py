"""test_0920_hash_zestawu_rozroznia_jezyk_zadania — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_hash_zestawu_rozroznia_jezyk_zadania():
    """Wada #74: zmiana `task.lang` nie zmieniała CONTENT ani RUBRIC.

    `build_user_prompt` dokleja dyrektywę językową do WYsyłanego promptu, więc
    zmienia się to, co widzi model — a dwa przebiegi z różnym językiem
    wyglądały jak ten sam zestaw. `system` świadomie NIE wchodzi do hashu:
    wszystkie zadania mają tę samą wartość domyślną, więc dodanie go zmieniało
    CONTENT we wszystkich zadaniach, nie odróżniając ani jednego.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.quality import _evaluate
    from localbench.tasks import get_task
    from localbench.tasks_version import sygnatura_zadania

    t = get_task("py-listy-skladane")
    ocen = lambda tekst, _r="": _evaluate(t, tekst, cs_compile=False)
    bazowy = sygnatura_zadania(t, ocen)

    zapas = t.lang
    try:
        t.lang = "en"
        inny = sygnatura_zadania(t, ocen)
        assert inny["content"] != bazowy["content"], "zmiana lang musi zmieniać CONTENT"
    finally:
        t.lang = zapas
    assert sygnatura_zadania(t, ocen)["content"] == bazowy["content"]

