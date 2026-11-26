"""test_0814_wersja_zestawu_wykrywa_zmiane_synonimu_i_promptu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wersja_zestawu_wykrywa_zmiane_synonimu_i_promptu():
    """`tools/tasks_version.py` musi łapać trzy rodzaje zmian osobno.

    CONTENT ma się zmienić przy edycji PROMPTU, RUBRIC — przy edycji WZORCA
    (dodanie/usunięcie pojedynczego synonimu). To drugie jest trudne, bo
    oceniacz to funkcja, nie dane: mierzymy go empirycznie, przepuszczając
    próbki i hashując wyniki.

    Dwie wcześniejsze wersje tego NIE potrafiły i obie przeszły na zielono,
    dopóki nie sprawdzono zachowania na prawdziwym zadaniu:
      * próbki {pusta, wzorzec, odmowa, bełkot} — cały wzorzec dalej pasował,
        więc usunięcie „kontekst” z grupy nie zmieniało NIC,
      * sondowanie „pierwszym słowem grupy” — próbką było „generuj”,
        a „kontekst” nigdy nie trafiał do zestawu próbek.
    Dopiero sondowanie KAŻDEGO synonimu osobno to wykrywa.
    """
    from localbench.tasks import Task
    from localbench.tasks._internal.ext import kw
    from localbench.tasks_version import _probki_dla, sygnatura_zadania

    def zbuduj(synonimy, prompt="Pytanie o RAG."):
        oceniacz = kw([("chunking", ["chunk", "podzial"]),
                       ("generowanie", synonimy)])
        return Task(key="synt", domain="llm", difficulty=2, level=2, lang="pl",
                    title="t", prompt=prompt, max_tokens=100,
                    solution="Chunking, potem generacja.", evaluator=oceniacz)

    ocen = lambda tekst, _r="": (0.0, "")   # noqa: E731 — atrapa, nie używana
    # UWAGA: sygnatura liczy RUBRIC przez `_evaluate`, więc podmieniamy oceniacz
    # na prawdziwy obiekt zadania — tu wystarczy porównać surowe sygnatury.
    from localbench.quality import _evaluate

    def sygn(zad):
        return sygnatura_zadania(zad, lambda t, _r="": _evaluate(zad, t, cs_compile=False))

    bazowe = sygn(zbuduj(["generuj", "kontekst"]))
    bez_kontekstu = sygn(zbuduj(["generuj"]))
    z_dodatkowym = sygn(zbuduj(["generuj", "kontekst", "cokolwiek"]))
    inny_prompt = sygn(zbuduj(["generuj", "kontekst"], prompt="Inne pytanie o RAG."))

    # 1) usunięcie jednego synonimu -> zmienia się RUBRIC, nie CONTENT
    assert bez_kontekstu["rubric"] != bazowe["rubric"], "usunięcie synonimu niewykryte"
    assert bez_kontekstu["content"] == bazowe["content"], "treść nie powinna się zmienić"

    # 2) dodanie łagodnego synonimu -> RUBRIC
    assert z_dodatkowym["rubric"] != bazowe["rubric"], "dodanie synonimu niewykryte"

    # 3) zmiana promptu -> CONTENT, nie RUBRIC
    assert inny_prompt["content"] != bazowe["content"], "zmiana promptu niewykryta"
    assert inny_prompt["rubric"] == bazowe["rubric"], "rubryka nie powinna się zmienić"

    # 4) próbki muszą zawierać KAŻDY synonim, nie tylko pierwszy z grupy
    probki = set(_probki_dla(zbuduj(["generuj", "kontekst"]))[k]
                 for k in _probki_dla(zbuduj(["generuj", "kontekst"])) if k.startswith("s"))
    assert "generuj" in probki and "kontekst" in probki, probki

