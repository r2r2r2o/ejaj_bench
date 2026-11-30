# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-hard-1-bayes-medyczny
# verifier_kind=consistency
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
"""stat-hard-1-bayes-medyczny — Statystyka: twierdzenie Bayesa na wynikach testu (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="stat-hard-1-bayes-medyczny", domain="statystyka", level=5,
             title="Statystyka: twierdzenie Bayesa na wynikach testu (bardzo trudne)",
             prompt=("Choroba występuje u 1 na 1000 osób. Test wykrywa ją u 99% chorych, ale daje "
                     "fałszywy alarm u 5% zdrowych. Pacjent ma wynik dodatni. Jakie jest "
                     "prawdopodobieństwo, że NAPRAWDĘ jest chory? Podaj wynik w procentach "
                     "(z dokładnością do 0,1 p.p.)."),
             max_tokens=500,
             # Tolerancja musi odpowiadać wymaganej precyzji (0,1 p.p.): przy 0,15
             # „2” (błąd 0,06) zbierało pełny punkt, choć poprawna odpowiedź to 1,9%.
             evaluator=number_is(1.94, tol=0.05),
             expect="≈1,9%. Na 1000 osób: 1 chora, wykryta z p=0,99 → 0,99 wyniku dodatniego. "
                    "Zdrowych 999, z czego 5% → 49,95 fałszywych alarmów. Razem dodatnich 50,94, "
                    "z czego prawdziwych 0,99 → 0,99/50,94 ≈ 1,94%. Intuicja „99%” jest "
                    "całkowicie błędna, bo przy niskiej bazie dominują fałszywe alarmy.",
             solution="P(chora|+) = 0,001·0,99 / (0,001·0,99 + 0,999·0,05) "
                      "= 0,00099 / (0,00099 + 0,04995) = 0,00099/0,05094 ≈ 1,94%. "
                      "Mimo 99% czułości testu, przy bazie 0,1% większość dodatnich wyników "
                      "to fałszywe alarmy.")
]


def fill() -> None:
    register(_T)
