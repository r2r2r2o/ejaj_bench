"""prob-h-moneta-pamieta-historie — Probabilistyka: pięć orłów — czy teraz reszka? (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-h-moneta-pamieta-historie", domain="probabilistyka", difficulty=3,
             tags=["edge"],
             title="Probabilistyka: pięć orłów — czy teraz reszka? (H)",
             prompt=(
                 "Rzetelna moneta wypadła pięć razy jako orzeł. Kolega mówi: „teraz reszka jest "
                 "bardziej prawdopodobna”. Wyjaśnij, co jest nie tak w tym rozumowaniu i jaki "
                 "błąd statystyczny się za nim kryje."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["niezależn", "niezalezn", "niezależnoś", "niezaleznos"],
                 ["1/2", "0,5", "połow", "polow", "50%", "tyle samo"],
                 ["gracz", "gambler", "monte carlo", "błąd gracza", "blad gracza"],
                 ["historia", "przeszłoś", "przeszlosc", "poprzedz", "nie wpływa", "nie wplywa", "nie pamięta"],
                 ["prawa wielkich", "prawo wielkich", "wyrówna", "wyrowna", "zbieg", "proporcj"],
             ]),
             solution=(
                 "Rzuty są NIEZALEŻNE: moneta nie ma pamięci, więc prawdopodobieństwo reszki w "
                 "szóstym rzucie to nadal 1/2 (50%) — dokładnie TYLE SAMO, co w pierwszym. "
                 "Rozumowanie „teraz należy się reszka” to BŁĄD GRACZA (gambler's fallacy / "
                 "fałszywa wiara w prawo serii, mylona z Monte Carlo). HISTORIA pięciu orłów nie "
                 "WPŁYWA na następny rzut, bo moneta nie ma stanu. Prawo wielkich liczb mówi o "
                 "proporcji w długiej serii (nadwyżka się rozmywa, bo przybywa rzutów), a NIE o "
                 "tym, że kolejne rzuty muszą WYRÓWNAĆ wynik — proporcja zbiega, liczby nie. "
                 "Uczciwe zastrzeżenie: jeśli wyników jest tak dużo, że aż podejrzane, sensowne "
                 "pytanie brzmi „czy moneta jest rzetelna”, nie „co wypadnie”."
             ),
             expect="Rzuty niezależne, nadal 1/2; błąd gracza; prawo wielkich liczb dotyczy "
                    "proporcji, nie wyrównywania liczb.")
]


def fill() -> None:
    register(_T)
