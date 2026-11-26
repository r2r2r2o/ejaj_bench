"""mac-u-idempotentna-i-rzut — Macierze: A² = A, a macierz nie jest zerowa ani jednostkowa (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-u-idempotentna-i-rzut", domain="macierze",
             difficulty=5,
             title="Macierze: A² = A, a macierz nie jest zerowa ani jednostkowa (U)",
             prompt=(
                 "Macierz A spełnia A² = A i nie jest ani zerowa, ani jednostkowa. Student "
                 "twierdzi, że to niemożliwe, bo „równanie x² = x ma tylko rozwiązania 0 i 1”. "
                 "Podaj konkretny przykład takiej macierzy, sprawdź warunek i wyjaśnij, czym "
                 "taka macierz jest geometrycznie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["1 0 0 0", "[[1, 0], [0, 0]]", "rzut", "rzutowan", "rzutowanie"],
                 ["idempotentn", "idempotent"],
                 ["rzut", "rzutowan", "rzutowanie", "projekcj", "projekcja"],
                 ["wartości własn", "wartosci wlasn", "widm", "eigen"],
                 ["0 i 1", "0 lub 1", "zero i jedynk", "0 oraz 1"],
             ]),
             solution=(
                 "Przykład: A = [[1, 0], [0, 0]] — macierz, która zostawia pierwszą współrzędną "
                 "i zeruje drugą. Sprawdzenie: A² = [[1·1 + 0·0, 1·0 + 0·0], [0·1 + 0·0, "
                 "0·0 + 0·0]] = [[1, 0], [0, 0]] = A, więc warunek zachodzi, a A nie jest ani "
                 "zerowa, ani jednostkowa. Rozumowanie studenta przenosi własność LICZB na "
                 "macierze: równanie x² = x ma w ciele skalarów tylko rozwiązania 0 i 1, ale w "
                 "pierścieniu macierzy istnieją DZIELNIKI ZERA (niezerowe macierze, których "
                 "iloczyn daje zero), więc wielomian może mieć więcej pierwiastków. Takie "
                 "macierze nazywa się IDEMPOTENTNYMI i geometrycznie są RZUTAMI: A² = A znaczy, "
                 "że rzutowanie dwa razy to to samo co raz — punkt już rzucony zostaje na "
                 "miejscu. Wartości własne takiej macierzy mogą być tylko 0 i 1 (bo λ² = λ), "
                 "ale to nie znaczy, że macierz jest diagonalna: powyższy przykład ma wartości "
                 "własne 1 i 0 i JEST diagonalny, natomiast [[1, 1], [0, 0]] też spełnia A² = A "
                 "i nie jest diagonalny — dowód idzie przez to, że A(1 − A) = 0, więc kolumny "
                 "I − A leżą w jądrze A. Wniosek: własność liczbowa nie przenosi się na "
                 "macierze bez sprawdzenia, czy w strukturze nie ma dzielników zera."
             ),
             expect="Np. [[1,0],[0,0]]: idempotentna, rzut na oś; wartości własne 0 i 1, ale "
                    "dzielniki zera pozwalają na nietrywialne rozwiązania.")
]


def fill() -> None:
    register(_T)
