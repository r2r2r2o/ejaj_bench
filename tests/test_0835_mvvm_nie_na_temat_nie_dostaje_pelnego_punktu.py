"""test_0835_mvvm_nie_na_temat_nie_dostaje_pelnego_punktu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_mvvm_nie_na_temat_nie_dostaje_pelnego_punktu():
    """`mvvm-h-wlasciwosc-wyliczana`: pełny punkt za odpowiedź o czymś innym.

    Odpowiedź 20261112-123120 mówi, że „suma dwóch pól jest stała" i że
    „brakuje przykładu liczbowego" — rozwiązuje x + y = const, a nie problem
    wartości wyliczanej w MVVM. Dostawała 4/4, bo grupy łapały słowa ogólne:
    „zależn" („zmienna niezależna"), „zmian" („zmienia się"), „zmiennych",
    „reaguj" („reaguje na zmianę"). „zmian" było w DWÓCH grupach naraz.

    Tekst jest skróconą wersją TAMTEJ odpowiedzi — celowo zawiera dokładnie
    te słowa, które dawniej wystarczały, i ani jednego słowa mechanizmu MVVM.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["mvvm-h-wlasciwosc-wyliczana"]

    nie_na_temat = (
        "Mówimy o sytuacji, gdzie suma dwóch pól (lub zmiennych) jest stała, "
        "niezależnie od tego, jak jedno z nich się zmienia. Jeśli jedno pole "
        "zwiększa się, drugie musi się zmniejszyć, aby ich suma pozostała niezmieniona. "
        "Wartość zależna to jedna z tych zmiennych, która reaguje na zmianę drugiej. "
        "Czego brakuje w tym opisie, to konkretny przykład liczbowy."
    )
    ocena, _ = _evaluate(zad, nie_na_temat)
    assert ocena < 2 / 3, f"odpowiedź nie na temat dostała {ocena:.2f}"

    # Poprawna odpowiedź o mechanizmie MVVM musi dostać komplet.
    poprawna = (
        "Suma powinna być wartością WYLICZANĄ (getter), nie polem zapisywanym. "
        "Brakuje POWIADOMIENIA o zmianie: przy każdym setterze pól składowych "
        "trzeba podnieść PropertyChanged dla właściwości zależnej "
        "(RaisePropertyChanged), inaczej binding nie odświeży widoku."
    )
    ocena2, _ = _evaluate(zad, poprawna)
    assert ocena2 == 1.0, f"poprawna odpowiedź MVVM dostała {ocena2:.2f}"
    assert _evaluate(zad, zad.solution)[0] == 1.0, "solution nie daje kompletu"

