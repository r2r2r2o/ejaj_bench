"""test_0829_brak_tokenow_ktore_tylko_nazywaja_element_z_pytania — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_brak_tokenow_ktore_tylko_nazywaja_element_z_pytania():
    """W rejestrze nie ma grup zbudowanych z samej etykiety/przełącznika.

    Bramka pilnuje wyniku, nie metody: dla każdej grupy sprawdzamy, że nie
    składa się WYŁĄCZNIE z krótkich tokenów, które stoją dosłownie w pytaniu
    (typ: `-a`, `(b)`, `no`). Takie grupy dają punkt za przepisanie treści.
    """
    import re

    from localbench.static_eval import _norm
    from localbench.tasks import get_tasks

    ETYKIETA = re.compile(r"(-{1,2}[a-z0-9]{1,6}|\(?[a-d]\)?)")

    # UWAGA: samo „krótkie i jest w pytaniu” NIE wystarcza — `pod`, `etag`,
    # `null` to LEGALNE odpowiedzi, bo zadanie każe je podać („Podaj ich nazwy”).
    # Wadą jest wyłącznie ETYKIETA, której nie da się podać jako odpowiedzi:
    # przełącznik (`-a`, `-rf`) albo litera wyboru (`(b)`, `b)`).
    zle = []
    for zad in get_tasks():
        ev = getattr(zad, "evaluator", None)
        if not ev or not hasattr(ev, "requires"):
            continue
        for i, alts in enumerate(ev.requires):
            normy = [_norm(a) for a in alts]
            etykiety = [a for a in normy if ETYKIETA.fullmatch(a)]
            if etykiety and len(etykiety) == len(normy):
                zle.append((zad.key, i, alts))
    assert not zle, f"grupy zbudowane z samych etykiet: {zle[:5]}"

