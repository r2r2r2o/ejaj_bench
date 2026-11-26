"""test_2004_stara_teza_nie_przechodzi — wyodrębnione z tests/test_shard10_f0485_union_branch.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-liczba-a-lancuch")


def test_stara_teza_nie_przechodzi():
    odp = ("Błąd jest w kontrakcie, nie w walidacji: schemat z alternatywą liczba albo łańcuch "
           "pozwala na dwa różne typy tej samej informacji. Ścisła walidacja odrzuca łańcuch, "
           "bo oczekuje liczby (integer, number) — i słusznie z punktu widzenia schematu. "
           "Poprawne rozwiązanie: wybrać jeden typ w kontrakcie, najlepiej łańcuch (nie traci "
           "precyzji, nie prowadzi zer). Normalizacja w jednej warstwie wejściowej, wtedy "
           "walidacja jednoznaczna.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

