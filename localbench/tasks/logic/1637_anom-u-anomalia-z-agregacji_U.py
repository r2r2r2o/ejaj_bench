"""anom-u-anomalia-z-agregacji — Anomalie: anomalia, której źródłem jest sama agregacja (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-u-anomalia-z-agregacji", domain="anomalie",
             difficulty=5,
             title="Anomalie: anomalia, której źródłem jest sama agregacja (U)",
             prompt=(
                 "Detektor pracuje na średnich godzinowych z 60 jednominutowych próbek. "
                 "Zgłasza skok dokładnie co godzinę, o pełnej godzinie, na wszystkich "
                 "metrykach naraz. Surowe dane nie mają żadnych skoków. Model jest "
                 "wytrenowany na tych samych agregatach. Co jest źródłem i jak odróżnić "
                 "fałszywy alarm od prawdziwego?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["artefakt", "resampling", "pomiar", "publikacj"],
                 ["liczbę próbek", "liczbe probek", "liczby próbek", "liczby probek", "licznik"],
                 ["granic", "wyrówn", "wyrown", "stempel", "timestamp"],
                 ["surow", "odtworz", "porówn", "porown", "rekonstruk"],
             ]),
             solution=("Regularność sugeruje wspólny artefakt pomiaru lub publikacji, ale sama "
                       "nie dowodzi jego przyczyny. Jeśli okna faktycznie mają 60 próbek, nie "
                       "zakładaj ich niepełności. Sprawdź liczbę próbek, granice okien, timestampy "
                       "i resampling; np. zerowe wypełnianie pomiędzy godzinowymi publikacjami "
                       "może wytworzyć skoki mimo pełnych agregatów. Porównaj metryki i odtwórz "
                       "agregaty z danych surowych. Niepełne lub spóźnione próbki są osobną "
                       "hipotezą tylko wtedy, gdy licznik jej nie wykluczy."),
             expect="Podejrzenie artefaktu, nie pewna diagnoza; sprawdzić liczbę próbek, granice, publikację i resampling oraz porównać z surowymi danymi.")
]


def fill() -> None:
    register(_T)
