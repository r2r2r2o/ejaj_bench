"""wniosk-h-swiadomy-blad — Wnioskowanie: błąd świadka a prawda (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='wniosk-h-swiadomy-blad', domain='wnioskowanie', difficulty=3, tags=["edge"],
             title='Wnioskowanie: błąd świadka a prawda (H)',
             prompt='Świadek zeznaje z 90% pewnością, ale wiadomo, że w 5% przypadków myli się w kierunku, który zawsze sprzyja oskarżonemu. Czy zeznanie jest mocnym dowodem?',
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ['nie da się', 'nie da sie', 'nie można ustalić', 'nie mozna ustalic', 'za mało danych', 'za malo danych'],
                 ['jednostronn', 'stronnicz'],
                 ['warunkow', 'stosunek wiarygodności', 'stosunek wiarygodnosci', 'likelihood', 'hipotez'],
                 ['kalibrac', 'skalibrowan', 'częstoś', 'czestos', 'prior'],
             ]), [r"jednostronny blad oznacza,? ze zeznanie[^.]{0,45}bezwartosciowe"]),
             solution='Nie da się rozstrzygnąć z samych danych. Jednostronny kierunek błędu nie oznacza braku informacji. Potrzebne są warunkowe prawdopodobieństwa zeznania przy winie i niewinności, by obliczyć stosunek wiarygodności; do oceny prawdopodobieństwa winy potrzebna jest też częstość wyjściowa. Deklarowane 90% pewności nie musi być skalibrowaną trafnością. Przykład: wśród 500 niewinnych wszyscy otrzymują korzystne zeznanie, a wśród 500 winnych otrzymuje je 50; wszystkie 50 błędów sprzyja oskarżonemu i stanowi 5% ogółu. Stosunek wiarygodności na korzyść niewinności wynosi tu 1 / 0,1 = 10, choć istnieje jednostronny błąd.',
             expect='Nie da się ustalić siły dowodu: potrzebne są prawdopodobieństwa warunkowe i interpretacja pewności; jednostronny błąd sam nie oznacza braku informacji.')
]


def fill() -> None:
    register(_T)
