"""windbg-v-petla-gora — WinDbg: procesor zajęty w jednym wątku bez końca

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-v-petla-gora", domain="windbg", difficulty=4,
             tags=["statyczna"],
             title="WinDbg: procesor zajęty w jednym wątku bez końca",
             prompt=(
                 "Jeden wątek zjada procesor, inne czekają, a aplikacja nie kończy pracy. Opisz, "
                 "jak podejść do takiego zrzutu i co pozwala wskazać winowajcę."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["który", "ktory", "ten", "wskaz", "znajdz", "najwięcej", "najwiecej", "zajęty", "zajety"],
                 ["stos", "ramk", "wywołan", "wywolan", "callstack"],
                 ["pęt", "pet", "powtarz", "cykl", "oczekiwan", "spin", "blokad"],
                 ["dwa", "dwóch", "dwoch", "porownan", "porownan", "wzor", "powtarzaln"],
             ]),
             solution=(
                 "Najpierw USTALIĆ, KTÓRY wątek faktycznie zajmuje procesor (zestawienie czasu "
                 "procesora per wątek, nie tylko bieżący wątek). Potem obejrzeć jego STOS/RAMKI "
                 "WYWOŁAŃ: jeśli powtarza się ten sam ZESPÓŁ ramek, to PĘTLA, która nie ma warunku "
                 "wyjścia albo czeka w miejscu (SPIN/obrót na BLOKADZIE). Jeśli zrzutów jest "
                 "więcej, PORÓWNANIE DWÓCH z odstępem pokazuje ten sam WZÓR — dowód powtarzalnej "
                 "pracy w miejscu. Wniosek: „zajęty procesor” to nie jeden fakt, tylko pytanie "
                 "„gdzie dokładnie i czy w kółko”; odpowiedź daje powtarzalny stos, a nie "
                 "pojedyncza migawka."
             ),
             expect="Ustalić wątek zużywający procesor, obejrzeć powtarzający się stos, porównać dwa zrzuty — pętla lub spin na blokadzie.")
]


def fill() -> None:
    register(_T)
