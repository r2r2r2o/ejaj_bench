"""stat-vhard-2-pulapka-kowariancji — Statystyka: korelacja bez przyczynowości w praktyce (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="stat-vhard-2-pulapka-kowariancji", domain="statystyka", difficulty=5,
             title="Statystyka: korelacja bez przyczynowości w praktyce (ekstremalne)",
             prompt=("Sprzedaż lodów i liczba utonięć są silnie skorelowane w skali roku "
                     "(r = 0,9). Ktoś wnioskuje: „lody powodują utonięcia”. Podaj zmienną "
                     "zakłócającą oraz wyjaśnij, czy z rocznego r = 0,9 wynika, ile wyniesie "
                     "korelacja policzona tylko w miesiącach letnich."),
             max_tokens=550,
             # F0445: roczne r = 0,9 NIE wyznacza letniego r (przykłady dają +1
             # albo −1 przy tym samym pooled r); lato też nie ustala temperatury.
             evaluator=must_have([
                 [["temperatur", "upal", "gorac", "gorąc", "pogod", "sezon", "lato"]],
                 [["nie wynika", "nie da się wywnioskować", "nie da sie wywnioskowac",
                   "nie można wywnioskować", "nie mozna wywnioskowac",
                   "nie wyznacza", "niejednoznaczn", "nie identyfik", "nie wiadomo",
                   "dowolna", "dowolny", "dowolnego znaku", "+1", "−1",
                   "zależy od danych", "zalezy od danych"]],
                 [["zakloc", "zakłóc", "confound", "wspoln", "wspóln", "trzecia",
                   "nie ustala", "lato to nie stała", "lato to nie stala",
                   "latem też się zmienia", "latem tez sie zmienia",
                   "zmienność w lecie", "zmiennosc w lecie"]],
             ]),
             expect="Zmienną zakłócającą jest temperatura / sezon (upał): wspólna przyczyna obu "
                    "zjawisk. Z rocznego r = 0,9 NIE wynika letnie r — przy tym samym pooled r "
                    "lato może dać +1 albo −1 w zależności od danych. Lato nie ustala temperatury "
                    "(w lipcu bywa 18 i 34 stopnie), więc upał zostaje wiarygodnym zakłóceniem, "
                    "a nie udowodnionym wnioskiem.",
             solution="Zmienna zakłócająca (confound) to temperatura: wspólna przyczyna obu "
                      "zjawisk. Ale z rocznego r = 0,9 nie wynika, ile wyniesie korelacja letnia: "
                      "dwa zbiory po cztery punkty mają ten sam pooled r = 0,9, a w lecie jeden "
                      "daje +1, drugi −1 — znak i siła zależą od danych, nie od rocznej liczby. "
                      "Dodatkowo lato nie ustala temperatury (w lipcu bywa 18 i 34 stopnie), więc "
                      "ograniczenie do lata nie usuwa zmienności wspólnej przyczyny. Upał zostaje "
                      "wiarygodnym zakłóceniem (confound), ale sam prompt go nie dowodzi.")
]


def fill() -> None:
    register(_T)
