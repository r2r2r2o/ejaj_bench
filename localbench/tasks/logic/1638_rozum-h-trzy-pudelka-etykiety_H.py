"""rozum-h-trzy-pudelka-etykiety — Rozumowanie: trzy pudełka, wszystkie etykiety fałszywe (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-h-trzy-pudelka-etykiety", domain="rozumowanie",
             difficulty=3, tags=["edge"],
             title="Rozumowanie: trzy pudełka, wszystkie etykiety fałszywe (H)",
             prompt=(
                 "Na stole stoją trzy pudełka z etykietami „jabłka”, „gruszki” i „jabłka i "
                 "gruszki”. W jednym pudełku są same jabłka, w jednym same gruszki, a w jednym "
                 "mieszanka obu owoców. KAŻDA etykieta jest błędna. Wolno ci wyciągnąć JEDEN "
                 "owoc z JEDNEGO pudełka, nie zaglądając do środka. Jak rozpoznać zawartość "
                 "wszystkich trzech pudełek?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["mieszank"],
                 ["jednorodn", "same jabłka", "same jablka", "same gruszki"],
                 ["wyklucz", "odwrotnoś", "odwrotnos", "przeciwnie"],
                 ["nie wolno", "nie należy", "nie nalezy", "gorszy wybór", "gorszy wybor",
                  "nie rozstrzyga"],
                 ["zostaje", "zostają", "zostaja", "trzecie pudełk", "trzecie pudelk"],
             ]),
             solution=(
                 "Klucz to pudełko z etykietą „JABŁKA I GRUSZKI”: skoro KAŻDA etykieta jest "
                 "BŁĘDNA, w tym pudełku na pewno nie ma mieszanki — są tam wyłącznie jednego "
                 "gatunku owoce. Wyciągasz z niego JEDEN OWOC i to rozstrzyga wszystko: jeśli "
                 "wyszedł owoc jabłkowy, pudełko zawiera SAME JABŁKA. Wtedy etykieta „gruszki” "
                 "nie może zawierać gruszek (jest fałszywa) ani jabłek (te już są), więc musi "
                 "mieć MIESZANKĘ, a trzecie pudełko — same gruszki. Rozumowanie działa "
                 "symetrycznie dla gruszki. Dlaczego nie wolno losować z innego pudełka? Bo "
                 "pudełko „jabłka” przy fałszywej etykiecie może zawierać albo same gruszki, "
                 "albo mieszankę — jeden owoc nie rozstrzyga, który to przypadek; dopiero "
                 "pudełko mieszanki jest z góry JEDNORODNE, więc próbka jest rozstrzygająca. "
                 "To zasada ogólna: szukaj zbioru, którego etykieta wyklucza najwięcej "
                 "możliwości — informacja jest w WYKLUCZENIU, nie w samym owocu."
             ),
             expect="Losować z pudełka „jabłka i gruszki”: jest jednorodne, więc jeden owoc "
                    "rozstrzyga wszystkie trzy.")
]


def fill() -> None:
    register(_T)
