"""prawd-h-co-najmniej-jedno — Prawdopodobieństwo: „co najmniej jedna szóstka” w trzech rzutach (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prawd-h-co-najmniej-jedno", domain="prawdopodobienstwo",
             difficulty=3, tags=["edge"],
             title="Prawdopodobieństwo: „co najmniej jedna szóstka” w trzech rzutach (H)",
             prompt=(
                 "Rzucamy kostką trzy razy. Student liczy prawdopodobieństwo, że wypadnie co "
                 "najmniej jedna szóstka, jako 1/6 + 1/6 + 1/6 = 1/2. Wyjaśnij błąd i podaj "
                 "poprawną wartość."
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["91/216", "91/216", "0,421", "0.421", "42,1", "42.1"],
                 ["dodaj", "dodać", "dodac", "sumowan", "suma"],
                 ["żadn", "zadn", "ani jednej", "ani jednej"],
                 ["niezależn", "niezalezn", "iloczyn", "mnoż", "mnoz"],
                 ["zdarzenia rozłączn", "rozlaczn", "rozłączn", "wykluczaj", "nakład", "naklad"],
             ]),
             solution=(
                 "Błąd to DODAWANIE prawdopodobieństw zdarzeń, które nie są ROZŁĄCZNE: „szóstka "
                 "w pierwszym rzucie” i „szóstka w drugim” mogą wystąpić naraz, więc ich "
                 "prawdopodobieństwa się NAKŁADAJĄ i prosta SUMA liczy wspólne przypadki "
                 "wielokrotnie. Poprawna droga to zdarzenie przeciwne: policzyć, że w żadnym z "
                 "trzech rzutów nie ma szóstki — prawdopodobieństwo wynosi (5/6)³ = 125/216, bo "
                 "rzuty są NIEZALEŻNE i prawdopodobieństwa się MNOŻĄ. Wynik: 1 − 125/216 = "
                 "91/216 ≈ 0,421, czyli 42,1%, a nie 50%. Wzór ogólny: P(co najmniej jedno) = "
                 "1 − P(ani jednego) — jest to jedyna wygodna droga przy „co najmniej”, bo "
                 "warianty (dokładnie jedna, dwie, trzy) trzeba by zliczać osobno. Droga "
                 "wprost: dokładnie jedna to 3 · (1/6)(5/6)² = 75/216, dokładnie dwie to "
                 "3 · (1/6)²(5/6) = 15/216, trzy to 1/216; razem 75 + 15 + 1 = 91/216. Zasada: "
                 "przy „co najmniej jedno” zawsze licz dopełnienie, a sumować wolno tylko "
                 "zdarzenia rozłączne."
             ),
             expect="1 − (5/6)³ = 91/216 ≈ 0,421; dodawanie 1/6 trzykrotnie liczy część "
                    "wspólną podwójnie.")
]


def fill() -> None:
    register(_T)
