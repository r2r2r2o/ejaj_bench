# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-v-bez-zwracania-i-wzor
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prawd-v-bez-zwracania-i-wzor — Prawdopodobieństwo: dwa asy z talii bez zwracania (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from fractions import Fraction
from localbench.tasks._internal.probability_result import probability_with_reason

_T: list[Task] = [
    Task(key="prawd-v-bez-zwracania-i-wzor", domain="prawdopodobienstwo",
             level=5,
             title="Prawdopodobieństwo: dwa asy z talii bez zwracania (V)",
             prompt=(
                 "Z talii 52 kart losujesz dwie karty bez zwracania. Student liczy "
                 "prawdopodobieństwo dwóch asów jako (4/52) · (4/52) = 1/169. Wyjaśnij, "
                 "dlaczego to nie jest poprawne, i podaj właściwy wynik."
             ),
             max_tokens=900,
             evaluator=probability_with_reason(1, 221, [
                 ["3/51", "trzy asy", "trzech asów", "trzy to asy", "6/1326", "c(4,2)"],
                 ["nie wraca", "ubyw", "ubył", "pomniejszon", "karty mniej", "51 kart", "6/1326", "c(52,2)"],
             ], tolerance=Fraction(1, 20000)),
             solution=(
                 "Błąd to policzenie drugiego losowania z PEŁNEJ talii: po wyciągnięciu asa "
                 "nie stosujemy 4/52, lecz 3/51, bo w talii UBYŁA jedna karta, w tym jeden "
                 "as. Poprawnie: (4/52) · (3/51) = 12/2652 = 1/221 ≈ 0,45%. Wynik jest więc "
                 "MNIEJSZY niż 1/169 ≈ 0,59%, bo losowanie BEZ ZWRACANIA zmniejsza szansę na "
                 "drugiego asa — pierwszy as „zużył” jedną z czterech kart. Równoważnie: "
                 "sprzyjających par jest C(4,2) = 6, a wszystkich C(52,2) = 1326, więc 6/1326 = "
                 "1/221. Wzór z mnożeniem pełnych ułamków byłby poprawny tylko przy losowaniu "
                 "ZE ZWRACANIEM (albo dla dwóch niezależnych talii). Wniosek ogólny: przy "
                 "losowaniu bez zwracania każde KOLEJNE losowanie liczy się z mianownikiem "
                 "pomniejszonym o liczbę już wyciągniętych kart i z licznikiem pomniejszonym o "
                 "zużyte karty danego rodzaju — to najczęstsze źródło błędów w zadaniach z "
                 "talią, urną i losowaniem bez odkładania."
             ),
             expect="(4/52)·(3/51) = 1/221; drugie losowanie z mniejszej talii, bo karta nie wraca.")
]


def fill() -> None:
    register(_T)
