"""ps-v-pulapka-wynik-pusty — PowerShell: warunek przechodzi, choć wynik jest pusty

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-pulapka-wynik-pusty", domain="powershell", difficulty=4,
             tags=["statyczna"],
             title="PowerShell: warunek przechodzi, choć wynik jest pusty",
             prompt=(
                 "Test oparty na wyniku polecenia zachowuje się nieprzewidywalnie: raz przechodzi, "
                 "raz nie, zależnie od tego, ile wyników wróciło. Wyjaśnij reguły rządzące takim "
                 "testem i podaj sposób weryfikacji odporny na domysły."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pust", "brak", "zero element", "false"],
                 ["fałsz", "falsz", "prawda", "konwersj", "rzutowan", "traktowan"],
                 ["osobno", "oddzieln", "jawn", "sprawdź", "sprawdz", "porównaj", "warunek"],
                 ["kolekcj", "tablic", "jeden element", "rozpakow", "elementów", "elementow"],
             ]),
             solution=(
                 "Puste wartości są w warunkach rzutowane na FAŁSZ: brak wyniku, pusta kolekcja, "
                 "pusty tekst i zero. Ale UWAGA: pusta kolekcja jest fałszem, a kolekcja z JEDNYM "
                 "elementem bywa ROZPAKOWANA do tej wartości — więc jej prawdziwość zależy od "
                 "samego elementu, a nie od tego, że coś zwrócono. Stąd sprzeczne objawy: raz "
                 "warunek „jeśli wynik” przechodzi przy braku danych w innym miejscu niż "
                 "oczekiwano. Poprawnie: sprawdzać jawnie, czy wynik jest BRAKIEM, czy jest "
                 "KOLEKCJĄ, i liczyć ELEMENTY; nie polegać na ogólnej prawdziwości. W pętlach "
                 "osobno obsłużyć pusty wynik, bo zero iteracji to nie to samo co brak danych do "
                 "przetworzenia — komunikat i kod wyjścia powinny to rozróżniać."
             ),
             expect="Puste wartości rzutują na fałsz, a jeden element bywa rozpakowany; sprawdzać brak i liczbę elementów jawnie.")
]


def fill() -> None:
    register(_T)
