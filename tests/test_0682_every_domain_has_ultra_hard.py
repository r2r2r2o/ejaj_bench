"""test_0682_every_domain_has_ultra_hard — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_every_domain_has_ultra_hard():
    """Każda z 76 dziedzin musi mieć co najmniej DWA zadania H, V i U.

    Etap 28 domknął minima w 25 dziedzinach z listy CELE, etap 29 uzupełnił U
    w dziewięciu pominiętych (kod, programowanie, fizyka, prawdopodobieństwo,
    python, entityframework, wnioskowanie, anomalie, probabilistyka), a potem
    H i V w pięciu i czterech kolejnych. Etap 30 (cztery partie, 56 zadań) domknął
    wymóg MOCNIEJSZY: minimum dwa zadania na każdym z poziomów H, V, U w każdej
    dziedzinie. Wcześniej test pilnował tylko U i przepuścił 5 dziedzin bez H.
    """
    from collections import Counter

    from localbench.tasks import DOMAINS, get_tasks

    braki = {"H": [], "V": [], "U": []}
    cienkie = {"H": [], "V": [], "U": []}
    for d in DOMAINS:
        poziomy = Counter(t.level for t in get_tasks(domains=[d]))
        for poziom, litera in ((4, "H"), (5, "V"), (6, "U")):
            ile = poziomy.get(poziom, 0)
            if ile == 0:
                braki[litera].append(d)
            elif ile == 1:
                cienkie[litera].append(d)
    assert not any(braki.values()), f"dziedziny bez H/V/U: {braki}"
    # Etap 30: minimum DWA zadania na poziom — jedno to pojedyncza próbka, nie pokrycie
    assert not any(cienkie.values()), f"dziedziny z tylko jednym zadaniem na poziomie: {cienkie}"

