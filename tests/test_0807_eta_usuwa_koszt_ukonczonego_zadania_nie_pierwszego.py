"""test_0807_eta_usuwa_koszt_ukonczonego_zadania_nie_pierwszego — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_eta_usuwa_koszt_ukonczonego_zadania_nie_pierwszego():
    """ETA musi zdejmować koszt UKOŃCZONEGO zadania, a nie pierwszego z planu.

    Regresja: `EtaModel.update()` robiło `remaining.pop(0)`, zakładając, że
    zadania kończą się w kolejności planu. Przy `--jobs 2` kończą się w innej
    kolejności, więc z listy „zostało” znikał koszt PRZYPADKOWEGO zadania.

    Test używa zadania o koszcie INNYM niż pierwsze z planu — przy pierwszych
    czterech zadaniach (0,57 / 0,5 / 0,57 / 0,57) zdjęcie złej pozycji dawało
    przypadkiem poprawną sumę i test przechodził także bez poprawki.
    """
    from localbench.plan import EtaModel, costs
    from localbench.tasks import get_tasks

    zadania = get_tasks()[:12]
    koszty = costs(zadania)
    # wybieramy pozycję, której koszt RÓŻNI SIĘ od pierwszego — inaczej test
    # nie odróżni „usuwania po wartości” od „usuwania pierwszego”
    pozycja = next(i for i, c in enumerate(koszty) if abs(c - koszty[0]) > 0.1)

    model = EtaModel.build(zadania)
    model.update(cost=koszty[pozycja], wall_s=10.0)

    oczekiwana = sum(koszty) - koszty[pozycja]
    assert abs(sum(model.remaining) - oczekiwana) < 1e-9, (
        f"zostało {sum(model.remaining):.2f}, powinno {oczekiwana:.2f} — zdjęto zły koszt"
    )

