# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-h-skala-richtera
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""wiedza-h-skala-richtera — Wiedza: skala Richtera a energia (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wiedza-h-skala-richtera', domain='wiedza', level=4, tags=["edge"],
             title='Wiedza: skala Richtera a energia (H)',
             prompt='Trzęsienie o magnitudzie 7 ma ile razy więcej energii niż o magnitudzie 5? Podaj liczbę i wyjaśnij, skąd się bierze.',
             max_tokens=900,
             evaluator=must_have([
                 ['tysiąc', 'tysiące', 'tysiecy', 'tysięcy'],
                 ['32', '31,6', '31.6', 'trzydzieści'],
                 ['logarytmiczn', 'logarytm', 'podstawa'],
                 ['amplitud', '10 razy', 'dziesięć razy', 'dziesiec razy'],
             ]),
             solution='Skala Richtera jest LOGARYTMICZNA: różnica jednej jednostki magnitudy to 10 RAZY większa AMPLITUDA drgań, ale 31,6 razy (10^1,5) więcej ENERGII. O dwa stopnie (7 vs 5) amplituda rośnie 100 razy, a energia — 31,6² ≈ 1000 razy, czyli około TYSIĄC razy (dokładnie 10³ = 1000). To dlatego magnituda 7 jest katastrofą, a 5 — odczuwalnym wstrząsem: intuicja liniowa myli się tu o rzędy wielkości. Uwaga na terminologię: „magnituda” to nie to samo co „intensywność” (skala Mercallego, odczucia i zniszczenia w danym miejscu zależą też od głębokości i gruntu).',
             expect="""Około 1000 razy (10³): skala jest logarytmiczna — 1 stopień to 10× amplituda, ale 31,6× energia; 2 stopnie to 100× amplituda i ~1000× energia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: tysiąc, tysiące, tysiecy, tysięcy.""")
]


def fill() -> None:
    register(_T)
