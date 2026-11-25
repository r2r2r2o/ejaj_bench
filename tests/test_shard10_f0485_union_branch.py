"""Regresja F0485: json-u-liczba-a-lancuch — implementacja łamie schemat.

Łańcuch spełniający dozwoloną gałąź unii jest poprawny; odrzuca go serwer,
którego walidator nie respektuje własnego schematu. Stara teza („słusznie
odrzuca z punktu widzenia schematu") zbijana do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-liczba-a-lancuch")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stara_teza_nie_przechodzi():
    odp = ("Błąd jest w kontrakcie, nie w walidacji: schemat z alternatywą liczba albo łańcuch "
           "pozwala na dwa różne typy tej samej informacji. Ścisła walidacja odrzuca łańcuch, "
           "bo oczekuje liczby (integer, number) — i słusznie z punktu widzenia schematu. "
           "Poprawne rozwiązanie: wybrać jeden typ w kontrakcie, najlepiej łańcuch (nie traci "
           "precyzji, nie prowadzi zer). Normalizacja w jednej warstwie wejściowej, wtedy "
           "walidacja jednoznaczna.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_wzorzec_wini_implementacje():
    sol = (TASK.solution or "").lower()
    assert "implementacji" in sol and "nie ma prawa" in sol
