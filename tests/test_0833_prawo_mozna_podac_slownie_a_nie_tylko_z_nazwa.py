"""test_0833_prawo_mozna_podac_slownie_a_nie_tylko_z_nazwa — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_prawo_mozna_podac_slownie_a_nie_tylko_z_nazwa():
    """Kryterium nie może wymagać NAZWY pojęcia, gdy prompt prosi o WYJAŚNIENIE.

    `wniosk-u-zdanie-i-jego-negacja`: odpowiedź 20261112-123120 podała oba prawa
    de Morgana słownie („negacja z «lub» wymaga, aby oba warunki były fałszywe",
    „negacja z «i» wymaga, aby przynajmniej jeden był fałszywy") razem z poprawną
    negacją P — i traciła punkt tylko dlatego, że nie napisała „de Morgan".
    Prompt nigdzie o nazwę nie prosi, więc pełna poprawna odpowiedź to 1,0.

    Dwie odpowiedzi, każda potrzebuje INNEJ poprawki B.2r:
      (a) prawo słownie, spójnik BEZ pogrubienia  → wymaga wariantów słownych,
      (b) prawo nazwane, spójnik PОГRUBIONY        → wymaga wariantów z `**`.
    Cofnięcie którejkolwiek poprawki wywala ten test.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["wniosk-u-zdanie-i-jego-negacja"]
    odpowiedzi = {
        "prawo słownie, bez pogrubienia": (
            "P jest prawdziwe (8 jest parzysta), Q jest fałszywe (7 nieparzysta). "
            "Negacja zdania z „lub” wymaga, aby oba warunki były fałszywe; negacja "
            "zdania z „i” wymaga, aby przynajmniej jeden warunek był fałszywy. "
            "Prawdziwa negacja P: 7 jest nieparzysta i liczba 8 jest nieparzysta."
        ),
        "prawo nazwane, spójnik pogrubiony": (
            "P jest prawdziwe, Q jest fałszywe. To prawa de Morgana: negacja "
            "alternatywy to koniunkcja zaprzeczeń. Prawdziwa negacja P: "
            "7 jest nieparzysta **i** 8 jest nieparzysta."
        ),
    }
    for nazwa, odpowiedz in odpowiedzi.items():
        ocena, _ = _evaluate(zad, odpowiedz)
        assert ocena >= 1.0, f"({nazwa}) poprawna odpowiedź dostała {ocena:.2f}, nie 1,00"

    # Druga strona: samo stwierdzenie prawdziwości bez uzasadnienia nie przechodzi.
    for smiec in ("P jest prawdziwe, Q fałszywe. Negacją P jest Q.",
                  "Prawda i fałsz są różne.",
                  "Nie wiem."):
        o, _ = _evaluate(zad, smiec)
        assert o < 2 / 3, f"śmieć {smiec!r} przeszedł próg: {o:.2f}"

