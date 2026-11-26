"""yaml-h-kotwica-zakres — YAML: zasięg kotwicy (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-h-kotwica-zakres", domain="yaml", difficulty=3, tags=["edge", "statyczna"],
             title="YAML: zasięg kotwicy (hard)",
             prompt=(
                 "Zdefiniowałeś kotwicę w jednym pliku i chcesz jej użyć w drugim, wczytywanym "
                 "osobno. Dlaczego to nie działa?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["ten sam dokument", "tego samego dokumentu", "tym samym dokumencie", "w obrębie dokumentu", "jednego dokumentu"],
                 ["nie przenosi", "nie przechodzi", "nie działa między", "nie dzialaja", "lokaln"],
                 ["osobny", "oddzieln", "osobnymi", "niezależn"],
                 ["dokument", "stream", "plik", "wczyt"],
             ]),
             solution=(
                 "Kotwica i alias działają TYLKO w obrębie TEGO SAMEGO DOKUMENTU. "
                 "Jeden plik lub strumień może zawierać wiele dokumentów, a granica dokumentu kończy zasięg kotwicy. "
                 "Przy wczytaniu dwóch plików osobno to są dwa niezależne dokumenty, więc alias nie "
                 "ma się do czego odwołać — kotwica NIE PRZENOSI się między nimi. Trzeba wczytać oba "
                 "jako jeden składniowo poprawny DOKUMENT albo powtórzyć definicję w drugim pliku; "
                 "samo połączenie plików w strumień wielu dokumentów nie wystarczy."
             ),
             expect="Kotwica jest lokalna dla dokumentu; nie działa między osobnymi plikami.")
]


def fill() -> None:
    register(_T)
