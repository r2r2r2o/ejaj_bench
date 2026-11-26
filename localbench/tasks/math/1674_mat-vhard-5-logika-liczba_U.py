"""mat-vhard-5-logika-liczba — Matematyka: liczba, która nie istnieje (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mat-vhard-5-logika-liczba", domain="matematyka", difficulty=5,
             title="Matematyka: liczba, która nie istnieje (ekstremalne)",
             prompt=("Czy istnieje liczba naturalna n, dla której n! kończy się dokładnie 5 zerami? "
                     "Rozstrzygnij i uzasadnij rachunkiem. W uzasadnieniu odnieś się do tego, "
                     "jak zmienia się liczba zer przy kolejnych n i dlaczego pewna wartość jest "
                     "przeskakiwana. Jeśli taka liczba istnieje — podaj ją."),
             max_tokens=1000,
             evaluator=must_have([
                 # "NIE" jako WNIOSEK, nie fragment promptu (usunięte TAK/NIE z treści)
                 [["nie istnieje", "nie ma takiej", "nie ma liczby", "odpowiedź nie",
                   "nie, ", "nie.", "nie istnieje taka"]],
                 # mechanizm: silnia i dzielniki 5 (prompt nie zawiera już "wykładnik")
                 [["⌊n/5⌋", "n/5", "przez 5", "piątek", "piatek", "czynnik", "dzielnik 5",
                   "potęg 5", "poteg 5", "liczbie zer"]],
                 # kluczowy przeskok: 25 dokłada DWA czynniki
                 [["dwa czynniki", "podwójn", "podwojn", "24", "przeskok", "pomija", " kwadrat"]],
             ]),
             expect="NIE. Liczba zer to wykładnik 5 w n!: ⌊n/5⌋ + ⌊n/25⌋ + … Dla n=20 są 4 zera, "
                    "dla n=24 też 4, a dla n=25 aż 6 — bo 25 dokłada dwa czynniki 5. Wartość 5 "
                    "nigdy nie występuje, bo przeskok jest z 4 na 6. Odpowiedź: NIE.",
             solution="NIE. Liczba zer = wykładnik 5 w rozkładzie n! (suma ⌊n/5⌋ + ⌊n/25⌋ + …). "
                      "Dla n=20 są 4 zera, dla n=24 nadal 4, a dla n=25 już 6 — bo kwadrat 25 "
                      "dokłada dwa czynniki 5 i powstaje przeskok, który pomija wartość 5. "
                      "Zatem taka liczba naturalna nie istnieje.")
]


def fill() -> None:
    register(_T)
