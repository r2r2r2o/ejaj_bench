# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anom-u-anomalia-z-agregacji
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""anom-u-anomalia-z-agregacji — Anomalie: anomalia, której źródłem jest sama agregacja (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-u-anomalia-z-agregacji", domain="anomalie",
             level=6,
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
