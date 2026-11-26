"""mac-u-wartosci-wlasne-potegi — Macierze: wartości własne macierzy podniesionej do potęgi (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-u-wartosci-wlasne-potegi", domain="macierze",
             difficulty=5,
             title="Macierze: wartości własne macierzy podniesionej do potęgi (U)",
             prompt=(
                 "Macierz A ma wartości własne 2 i 3. Student twierdzi, że wartości własne A⁵ "
                 "wynoszą 2⁵ i 3⁵, a jego kolega, że „trzeba policzyć A⁵ i dopiero wtedy”. "
                 "Rozstrzygnij i wyjaśnij, co dzieje się z wektorami własnymi."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["32", "243", "2^n", "λ^n", "lambda^n"],
                 ["ten sam", "te same", "nie zmieniaj", "nie zmieniają", "bez zmian", "pozostaj"],
                 ["nie trzeba liczyć", "nie trzeba liczyc", "bez liczenia", "p·d⁵", "p d5"],
                 ["a·v", "av", "λ", "lambda"],
                 ["diagonalizacj", "diagonaliz", "podob", "bazie własnej", "bazie wlasnej"],
             ]),
             solution=(
                 "Rację ma pierwszy: wartości własne A⁵ to 2⁵ = 32 i 3⁵ = 243. Wynika to wprost "
                 "z definicji: jeśli A·v = λ·v, to A²·v = A·(λ·v) = λ·(A·v) = λ²·v, i przez "
                 "indukcję A^n·v = λ^n·v. Wniosek: WEKTORY WŁASNE pozostają TE SAME, a wartości "
                 "własne podnoszą się do potęgi. Nie trzeba więc liczyć A⁵ — wystarczy "
                 "podnieść dwie liczby, oczywiście pod warunkiem, że macierz jest "
                 "DIAGONALIZOWALNA (ma pełny zestaw liniowo niezależnych wektorów własnych). "
                 "Wtedy A = P·D·P⁻¹, gdzie D jest diagonalna, i A⁵ = P·D⁵·P⁻¹ — potęgowanie "
                 "macierzy sprowadza się do potęgowania przekątnej, co jest tą samą sztuczką co "
                 "szybkie potęgowanie macierzy Fibonacciego. Uwaga na pułapkę: przy "
                 "wartościach wielokrotnych i macierzy NIE diagonalizowalnej (np. [[λ, 1], "
                 "[0, λ]]) wartości własne nadal podnoszą się do potęgi, ale wektory własne "
                 "przestają wystarczać do opisania macierzy — pojawia się postać Jordana i "
                 "dodatkowe składniki. Zasada: potęgi macierzy licz przez widmo, gdy macierz "
                 "jest diagonalizowalna; w przeciwnym razie trzeba rozkładu Jordana."
             ),
             expect="Wartości własne 32 i 243, wektory własne bez zmian (A^n·v = λ^n·v); działa "
                    "przy diagonalizowalnej macierzy.")
]


def fill() -> None:
    register(_T)
