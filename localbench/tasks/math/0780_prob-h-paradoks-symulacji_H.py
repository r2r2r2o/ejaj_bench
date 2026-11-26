"""prob-h-paradoks-symulacji — Probabilistyka: symulacja daje inny wynik niż wzór (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-h-paradoks-symulacji", domain="probabilistyka", difficulty=3,
             tags=["edge"],
             title="Probabilistyka: symulacja daje inny wynik niż wzór (H)",
             prompt=(
                 "Symulacja 10 000 rzutów dwiema kostkami daje częstość sumy 7 równą 0,132, "
                 "choć teoria mówi 1/6 ≈ 0,167. Ktoś twierdzi, że „wzór jest zły”. Wyjaśnij, "
                 "co naprawdę się dzieje i jak to sprawdzić."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["losow", "fluktuacj", "odchylen", "wariancj", "błąd losow", "blad losow"],
                 ["przedział", "przedzial", "ufnośc", "ufnosci", "błąd standardow", "blad standardow"],
                 ["więcej", "wiecej", "powtórz", "powtorz", "zwiększ", "zwieksz", "liczb"],
                 ["1/6", "0,167", "teori", "oczekiwan"],
             ]),
             solution=(
                 "Wzór nie jest zły — różnica to naturalna FLUKTUACJA LOSOWA. Przy 10 000 rzutów "
                 "odchylenie standardowe częstości wynosi około `sqrt(p(1-p)/n) = sqrt(0,139/10000) "
                 "≈ 0,0037`, więc PRZEDZIAŁ UFNOŚCI 95% wokół 0,167 to mniej więcej 0,160–0,174. "
                 "Wynik 0,132 leży poza nim, ale przy tak małej liczbie prób trafiają się i takie "
                 "odchylenia (a błąd STANDARDOWY liczy się z `n`, nie z „procentów”). Rozstrzygnięcie: "
                 "POWTÓRZYĆ symulację z WIĘCEJ niż 10 000 prób (100 000), sprawdzić, czy wynik zbliża "
                 "się do 1/6, i podać przedział ufności zamiast jednej liczby. Teoria daje wartość "
                 "OCZEKIWANĄ, symulacja — jedną realizację."
             ),
             expect="Fluktuacja losowa i błąd standardowy ~0,0037; sprawdzić przedział ufności "
                    "i powtórzyć z większą liczbą prób; wzór podaje wartość oczekiwaną.")
]


def fill() -> None:
    register(_T)
