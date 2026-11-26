"""test_0817_wersja_rozroznia_tryb_oceny_stosowanej — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wersja_rozroznia_tryb_oceny_stosowanej():
    """Tag `statyczna` i tryb oceny muszą wchodzić do wersji zestawu.

    To nie kosmetyka: to samo zadanie oceniane statycznie (`cs_compile=True`,
    np. gdy brak kompilatora C#) i wykonawczo daje RÓŻNE wyniki.
    Zmierzone na przebiegu `bench-20261112-123120`: poziom L6 — statyczne
    30,3%, wykonawcze 22,9%. Bez tego w `RUBRIC`/`CONTENT` zmiana trybu oceny
    przechodziła niezauważona (sprawdzone: zdjęcie tagu → 0 wykrytych zmian).
    """
    from localbench.tasks import Task
    from localbench.tasks._internal.ext import kw
    from localbench.tasks_version import sygnatura_zadania

    def zbuduj(tags, kind="text"):
        oceniacz = kw([("a", ["alpha"]), ("b", ["beta"])])
        return Task(key="synt", domain="soap", difficulty=3, level=4, lang="pl",
                    title="t", prompt="p", max_tokens=100, kind=kind,
                    solution="alpha beta", tags=tags, evaluator=oceniacz)

    def sygn(zad):
        return sygnatura_zadania(zad, lambda t, _r="": (1.0, ""))

    stat = sygn(zbuduj(["statyczna"]))
    wyk = sygn(zbuduj([]))
    inny_kind = sygn(zbuduj([], kind="code"))

    assert stat["content"] != wyk["content"], "tag `statyczna` nie wpływa na wersję"
    assert stat["rubric"] != wyk["rubric"], "tryb statyczny nie wpływa na RUBRIC"
    assert inny_kind["content"] != wyk["content"], "`kind` nie wpływa na wersję"

