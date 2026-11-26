"""test_0844_log_zapytan_to_nie_pomiar_czasu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_log_zapytan_to_nie_pomiar_czasu():
    """`webforms-u-wydajnosc-strony`: grupa „pomiar" brała samo słowo `log`.

    Wada zmierzona: odpowiedź mówiąca wyłącznie o monitorowaniu „query logs"
    (diagnostyka bazy) dostawała tę grupę, choć nie zawiera ANI JEDNEGO pomiaru
    czasu odpowiedzi. Zadanie pyta „jak znaleźć przyczynę" — bez pomiaru nie ma
    odpowiedzi, jest tylko lista podejrzeń.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["webforms-u-wydajnosc-strony"]

    # samo logowanie zapytań, bez pomiaru czasu — grupa pomiaru NIE może się zaliczyć
    bez_pomiaru = ("Monitoruj query logs i analizuj powolne zapytania SQL. Dodaj indeksy "
                   "na kolumnach filtrowanych, stronicuj wyniki i buforuj powtórzenia.")
    ocena, det = _evaluate(zad, bez_pomiaru)
    # sprawdzamy GRUPĘ, nie wynik całości: odpowiedź trafia inne grupy (zapytania,
    # stronicowanie, bufor), więc wynik 0,60 jest poprawny — wadą było to, że
    # grupa „pomiar" zaliczała się od samego słowa „log".
    assert "pomiar" in det, f"grupa pomiaru zaliczona bez pomiaru czasu: {det[:80]}"

    # z pomiarem czasu — grupa się zalicza
    z_pomiarem = ("Najpierw zmierz czas odpowiedzi i profiluj zapytania SQL, bo bez pomiaru "
                  "optymalizacja jest zgadywaniem. Potem dodaj indeksy, stronicuj wyniki "
                  "i buforuj powtórzenia.")
    ocena, det = _evaluate(zad, z_pomiarem)
    assert ocena >= 0.5, f"odpowiedz z pomiarem dostała {ocena:.2f} ({det})"

    assert _evaluate(zad, zad.solution or zad.expect)[0] == 1.0

