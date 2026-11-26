"""test_0904_polski_przecinek_dziesietny_pasuje_do_wzorca_z_kropka — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import re
from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_polski_przecinek_dziesietny_pasuje_do_wzorca_z_kropka():
    """Wada #57: „3,5” nie trafiało we wzorzec „3.5”.

    W `_norm` stał regex `re.sub(r"(?<=[\\d]),(?=[\\d])", ",", t)` — podmieniał
    przecinek NA przecinek, czyli był martwy od początku. 4 zadania rejestru mają
    liczbę dziesiętną WYŁĄCZNIE po kropce (`yaml-h-norweski` 1.1,
    `yaml-h-klucz-liczbowy` 1.0, `json-v-jcs-kanonicalny` 1.0), więc poprawna
    polska odpowiedź „1,1” dostawała zero.

    Uwaga: globalna zamiana `,`→`.` w `_norm` została WYCOFANA po pomiarze —
    psuje listy „2,3,4,3” (→ „2.3.4.3”). Dlatego wariant liczby tworzymy tylko
    przy porównaniu konkretnej liczby z kropką.
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.static_eval import _norm, trafienie

    # strona WADY: polski zapis nie pasował
    assert trafienie("3.5", _norm("VRAM 3,5 GB")) is True
    assert trafienie("273.15", _norm("temperatura 273,15 K")) is True
    assert trafienie("1.1", _norm("yaml 1,1")) is True

    # strona NAPRAWY: lista „2, 3, 4, 3” NIE może się zamienić w liczbę dziesiętną
    assert _norm("2,3,4,3") == "2,3,4,3"
    assert trafienie("2,3,4,3", _norm("wynik: 2,3,4,3.")) is True
    assert trafienie("4,3", _norm("3, 2, 4")) is False

    # referencja zadania z listą dalej dostaje pełny punkt
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate

    t = next(x for x in get_tasks() if x.key == "instr-u-wieloetapowe")
    assert _evaluate(t, t.solution)[0] >= 0.999, _evaluate(t, t.solution)[1]

