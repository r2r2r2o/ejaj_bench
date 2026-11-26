"""prawd-h-warunkowanie-i-prawdopodobienstwo-odwrotne — Prawdopodobieństwo: test trafny w 99%, a wynik mylący (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prawd-h-warunkowanie-i-prawdopodobienstwo-odwrotne", domain="prawdopodobienstwo",
             difficulty=3, tags=["edge"],
             title="Prawdopodobieństwo: test trafny w 99%, a wynik mylący (H)",
             prompt=(
                 "Chorobę ma 1 osoba na 1000. Test wykrywa ją w 99% przypadków, ale daje też 5% "
                 "fałszywych alarmów u zdrowych. Badanie wyszło pozytywnie. Jakie jest "
                 "prawdopodobieństwo, że osoba naprawdę jest chora? Podaj liczbę i uzasadnienie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["0,019", "1,9%", "0,02", "≈2", "około 2", "okolo 2", "1,94"],
                 ["fałszyw", "falszyw", "zdrow", "50", "49,9", "49,95"],
                 ["bazow", "częstość", "czestosc", "rozpowszechnien", "populacj", "na 1000",
                  "1000"],
                 ["mianownik", "wszystkich pozytywn", "wszystkich pozytywn", "razem pozytywn"],
                 ["bayes", "twierdzen", "odwrotn", "warunkow"],
             ]),
             solution=(
                 "Na 1000 osób: 1 chora, test ją wykryje z prawdopodobieństwem 0,99 → około 0,99 "
                 "trafienia. Zdrowych jest 999, z nich 5% dostaje FAŁSZYWY alarm → około 49,95 "
                 "pozytywów. Wszystkich pozytywnych jest więc około 50,94, a chorych wśród nich "
                 "0,99. Prawdopodobieństwo = 0,99 / 50,94 ≈ 0,019, czyli około 1,9% (≈2%). "
                 "Decyduje BAZOWA CZĘSTOŚĆ choroby: przy rzadkiej chorobie zdrowych jest tak "
                 "wielu, że ich fałszywe alarmy ZATAPIAJĄ nieliczne prawdziwe trafienia — "
                 "MIANOWNIK to wszyscy pozytywni, nie tylko chorzy. To odwrócone warunkowanie "
                 "(TWIERDZENIE BAYESA): zamiana „test dodatni u chorego” na „chory przy teście "
                 "dodatnim” nie jest symetryczna. Wniosek praktyczny: po jednym teście dodatnim "
                 "potrzebny test potwierdzający — a nie diagnoza."
             ),
             expect="≈1,9% (0,99 / 50,94); decyduje niska częstość bazowa, fałszywe alarmy "
                    "przewyższają trafienia; twierdzenie Bayesa.")
]


def fill() -> None:
    register(_T)
