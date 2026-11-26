"""prob-u-oczekiwana-a-mediana-skosny — Probabilistyka: średnia 4, a typowy wynik 1 (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-u-oczekiwana-a-mediana-skosny", domain="probabilistyka",
             difficulty=5,
             title="Probabilistyka: średnia 4, a typowy wynik 1 (U)",
             prompt=(
                 "Rozkład wypłat w grze: z prawdopodobieństwem 0,9 wygrywasz 1 zł, z "
                 "prawdopodobieństwem 0,1 wygrywasz 31 zł. Wartość oczekiwana to 4 zł, ale "
                 "połowa graczy wychodzi z 1 zł. Student twierdzi, że „średnia kłamie” i "
                 "należy grać, bo w końcu wyjdzie na swoje. Oceń oba twierdzenia i podaj, "
                 "po ilu grach wartość oczekiwana staje się realnym wynikiem."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["mediana", "median", "typowy", "typowa", "najczęściej", "najczesciej"],
                 ["skośn", "skosn", "ogon", "ogon", "asymetr"],
                 ["średnia nie kłamie", "średnia nie klamie", "nie kłamie", "nie klamie",
                  "wartość oczekiwana jest poprawna", "wartosc oczekiwana jest poprawna",
                  "kłamie", "klamie", "poprawna", "poprawnie"],
                 ["prawo wielkich liczb", "wielkich liczb", "dużych liczb", "duzych liczb"],
                 ["wariancj", "odchylen", "rozrzut", "wahani", "zmiennoś", "zmiennos"],
             ]),
             solution=(
                 "Wartość oczekiwana jest poprawna — 0,9 · 1 + 0,1 · 31 = 0,9 + 3,1 = 4 zł — i "
                 "nie „kłamie”, tylko odpowiada na inne pytanie niż MEDIANA. Mediana wynosi 1 zł, "
                 "bo w 90% przypadków wygrywasz złotówkę: TYPOWY wynik to 1 zł. Rozkład jest "
                 "SKOŚNY, z długim OGONEM po prawej, i w takich rozkładach średnia odjeżdża od "
                 "typowego wyniku — jedno duże zdarzenie ją podnosi, choć nie dotyczy większości "
                 "graczy. Oba twierdzenia trzeba więc rozdzielić: „średnia kłamie” jest "
                 "nieprawdziwe (to dobra miara tego, co się dzieje W DŁUGIEJ SERII), a „połowa "
                 "wychodzi z 1 zł” jest prawdziwe, tylko nie sprzeczne z nią. Co do „w końcu "
                 "wyjdzie na swoje”: to PRAWO WIELKICH LICZB, ale działa ono powoli i o "
                 "WARTOŚCI ŚREDNIEJ, nie o tym, że każdy dostanie 4 zł. Tu dochodzi WARIANCJA: "
                 "odchylenie standardowe pojedynczej gry to √(0,9·9 + 0,1·729) ≈ 9, a więc ponad "
                 "dwukrotnie więcej niż średnia — wynik po n grach ma odchylenie ~9/√n. Żeby "
                 "średnia z serii była bliska 4 zł, trzeba tysięcy gier; po 100 grach typowy "
                 "rozrzut to ±0,9 zł, a szansa na wyjście poniżej kosztu wejścia jest realna. "
                 "Wniosek: decyzję o grze podejmuje się na podstawie wartości oczekiwanej, ale "
                 "OCENĘ RYZYKA — na podstawie wariancji i rozkładu; przy skośnym rozkładzie "
                 "trzeba jeszcze wiedzieć, czy stać cię na długą serię strat."
             ),
             expect="Oczekiwana 4 zł nie kłamie, mediana 1 zł przez ogon; prawo wielkich liczb "
                    "działa dla średniej po tysiącach gier, wariancja jest ogromna.")
]


def fill() -> None:
    register(_T)
