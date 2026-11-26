"""ps-h-pipelina-obiekty — PowerShell: porównanie działa inaczej niż w powłoce tekstowej

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-h-pipelina-obiekty", domain="powershell", difficulty=3,
             tags=["edge", "statyczna"],
             title="PowerShell: porównanie działa inaczej niż w powłoce tekstowej",
             prompt=(
                 "Skrypt porównuje to, co zwróciło polecenie, z tym, co widać na ekranie, i "
                 "zawsze dostaje fałsz. Wyjaśnij, dlaczego wynik w potoku nie jest tym samym co "
                 "jego postać przy wypisywaniu, i jak porównywać dane poprawnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["obiekt", "struktur", "właściwośc", "wlasciwosc", "typ", "formatowan"],
                 ["tekst", "napis", "string", "sformatowan", "wyświetlan", "wyswietlan"],
                 ["właściwośc", "wlasciwosc", "pole", "property", "rozbierz", "wybierz", "select"],
                 ["liczb", "konwersj", "rzutowan", "wartośc", "wartosc"],
             ]),
             solution=(
                 "Rurą płyną OBIEKTY, nie TEKST. Wynik polecenia to obiekt ze WŁAŚCIWOŚCIAMI, a "
                 "to, co widzisz na ekranie, jest tylko SFORMATOWANYM widokiem. Porównanie "
                 "obiektu z LICZBĄ jest więc porównaniem różnych TYPÓW i daje fałsz, choć "
                 "wygląda na równość. Poprawnie: WYBRAĆ właściwość (select) albo odwołać się do "
                 "niej bezpośrednio, porównywać konkretną WARTOŚĆ, a w razie potrzeby jawnie "
                 "RZUTOWAĆ na typ LICZBOWY. Ta sama zasada wyjaśnia, dlaczego „dopasowanie "
                 "tekstu” działa na formatowaniu, a nie na danych, i dlaczego sortowanie bywa "
                 "alfabetyczne zamiast liczbowe."
             ),
             expect="Rurą płyną obiekty, ekran pokazuje sformatowany tekst; porównywać właściwość z rzutowaniem.")
]


def fill() -> None:
    register(_T)
