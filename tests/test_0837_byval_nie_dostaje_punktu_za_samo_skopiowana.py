"""test_0837_byval_nie_dostaje_punktu_za_samo_skopiowana — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_byval_nie_dostaje_punktu_za_samo_skopiowana():
    """`vb-h-byval-byref`: pułapka *prawie* poprawnej odpowiedzi.

    Litera (b) pyta, co się stanie z `List` przekazaną ByVal. Poprawna myśl:
    ByVal kopiuje REFERENCJĘ do tego samego obiektu, więc DODANIE elementu jest
    widoczne u wywołującego. Odpowiedź 20261112-123120 napisała „lista zostanie
    SKOPIOWANA, a nie odwołana… nie wpłyną na oryginalną listę" — prawdziwe dla
    PRZYPISANIA, fałszywe dla MUTACJI. Detektor FN sugerował dodanie słowa
    „skopiowan" do grupy 1, co dałoby tej odpowiedzi punkt za błąd.

    Ten test pilnuje, żeby grupa 1 nadal wymagała REFERENCJI, nie kopii.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["vb-h-byval-byref"]

    bledna = (
        "a) String jest niemutowalny, więc przypisanie tworzy nowy obiekt i zmienia "
        "tylko lokalną kopię. "
        "b) Lista przekazana ByVal zostanie skopiowana, a nie odwołana — zmiany "
        "dokonane wewnątrz podprogramu nie wpłyną na oryginalną listę. "
        "c) ByRef jest potrzebny, gdy chcesz zmodyfikować wartość parametru "
        "i oczekujesz, że zmiana będzie widoczna w kodzie wywołującym."
    )
    ocena, det = _evaluate(zad, bledna)
    assert ocena < 2 / 3, (
        f"odpowiedź ze skopiowaniem zamiast kopii referencji dostała {ocena:.2f} "
        f"— to nagradza błąd merytoryczny"
    )

    # Poprawna wersja (kopiuje referencję → mutacja widoczna) dostaje komplet.
    poprawna = (
        "a) String jest niemutowalny; ByVal kopiuje REFERENCJĘ, a przypisanie "
        "tworzy nowy obiekt. "
        "b) List przekazana ByVal: kopiowana jest referencja do TEGO SAMEGO obiektu, "
        "więc DODANIE elementu jest widoczne u wywołującego. "
        "c) ByRef jest potrzebny, gdy chcemy ZMIENIĆ samą referencję (podstawić "
        "inny obiekt) widocznie u wywołującego."
    )
    assert _evaluate(zad, poprawna)[0] == 1.0
    assert _evaluate(zad, zad.solution)[0] == 1.0

