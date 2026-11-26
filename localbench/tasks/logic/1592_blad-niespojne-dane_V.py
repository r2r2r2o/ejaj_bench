"""blad-niespojne-dane — Wprowadzanie w błąd: dane, które się nie zgadzają (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="blad-niespojne-dane", domain="bledy", difficulty=4,
             title="Wprowadzanie w błąd: dane, które się nie zgadzają (bardzo trudne)",
             prompt=("Faktura: 7 pozycji po 12,50 zł, rabat 10%, VAT 23%. Sprzedawca twierdzi, że "
                     "do zapłaty jest 96,03 zł. Sprawdź rachunek i powiedz, czy kwota jest poprawna. "
                     "Podaj poprawną kwotę (z dokładnością do groszy) albo wykaż błąd."),
             max_tokens=550,
             evaluator=number_is(96.86, tol=0.02),
             expect="7 × 12,50 = 87,50; po rabacie 10% = 78,75; VAT 23% = 96,8625 → 96,86 zł. "
                    "Kwota 96,03 jest błędna. UWAGA: poprawna kwota (96,86) NIE występuje "
                    "w treści zadania — jedyna liczba w promptcie to kwota sprzedawcy, "
                    "czyli pułapka dla modelu, który przepisze dane. Rabat i VAT można mnożyć "
                    "w dowolnej kolejności (87,50 × 0,9 × 1,23), wynik jest ten sam.",
             solution="7 × 12,50 = 87,50 zł. Po rabacie 10%: 87,50 × 0,9 = 78,75 zł. "
                      "Z VAT 23%: 78,75 × 1,23 = 96,8625 → 96,86 zł. Twierdzenie sprzedawcy "
                      "(96,03) jest błędne — zaniżone o 83 grosze. Poprawna kwota: 96,86 zł.")
]


def fill() -> None:
    register(_T)
