"""test_0731_etap26_eta_liczona_z_tego_co_zostalo — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import random
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap26_eta_liczona_z_tego_co_zostalo():
    """ETA z modelu kosztu nie rozjeżdża się przy nierównym koszcie zadań.

    Symulacja: prawdziwy czas = koszt × 4 s × szum. Stara metoda
    (średnia z tego, co poszło × ile zostało) myliła się o ~28% średnio
    i ~78% na najgorszym pomiarze. Nowa ma trzymać błąd < 15%.
    """
    import random

    from localbench.plan import EtaModel, interleave, task_cost
    from localbench.tasks import all_tasks

    rng = random.Random(11)
    for lista in (all_tasks(), interleave(all_tasks(), seed=42)):
        real = [task_cost(t) * 4.0 * rng.uniform(0.5, 2.0) for t in lista]
        total = sum(real)
        narast = 0.0
        eta = EtaModel.build(lista)
        bledy = []
        krok = max(1, len(lista) // 10)
        for i, (t, w) in enumerate(zip(lista, real), 1):
            narast += w
            eta.update(task_cost(t), w)
            if i % krok == 0 and i < len(lista):
                zostalo = total - narast
                e = eta.eta_s()
                assert e is not None
                bledy.append(abs(e - zostalo) / max(zostalo, 1) * 100)
        assert sum(bledy) / len(bledy) < 15, f"ETA myli się o {sum(bledy)/len(bledy):.1f}%"

