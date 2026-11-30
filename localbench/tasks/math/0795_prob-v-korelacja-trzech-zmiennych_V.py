# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-v-korelacja-trzech-zmiennych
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
"""prob-v-korelacja-trzech-zmiennych — Probabilistyka: trzy zmienne i wariancja sumy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-v-korelacja-trzech-zmiennych", domain="probabilistyka",
             level=5,
             title="Probabilistyka: trzy zmienne i wariancja sumy (V)",
             prompt=(
                 "Trzy zmienne mają wariancje 1, 4 i 9. Student liczy wariancję ich sumy jako "
                 "14. Kolega pyta, czy to na pewno. Podaj wzór ogólny, policz skrajne wartości "
                 "i wyjaśnij, kiedy wynik 14 jest poprawny."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["2·(cov", "2·cov", "2 cov", "podwojon", "podwojen", "trzy pary", "trzech par"],
                 ["czternaście", "czternascie", "suma wariancji"],
                 ["36", "trzydzieści sześć", "trzydziesci szesc", "od −8", "od -8", "między 14"],
                 ["-14", "minus czternaście", "minus czternascie", "ujemn"],
                 ["niezależn", "niezalezn", "korelacja zero", "kowariancje zero", "zerowe kowariancj"],
             ]),
             solution=(
                 "Wzór ogólny: Var(X+Y+Z) = Var X + Var Y + Var Z + 2·(Cov(X,Y) + Cov(X,Z) + "
                 "Cov(Y,Z)) — UWAGA na współczynnik 2, bo w sumie trzech zmiennych są trzy "
                 "pary, a każda liczy się podwójnie. Suma wariancji to 1 + 4 + 9 = 14 i to jest "
                 "wynik POPRAWNY tylko wtedy, gdy wszystkie kowariancje są ZEROWE (zmienne "
                 "NIEZALEŻNE albo przynajmniej nieskorelowane). Skrajności: kowariancja pary "
                 "sięga ±√(Var_i · Var_j), czyli dla par (1,4), (1,9) i (4,9) odpowiednio ±2, "
                 "±3 i ±6 — suma |kowariancji| to 11, więc składnik 2·(...) leży w przedziale "
                 "od −22 do +22. Stąd wariancja sumy mieści się między 14 − 22 = −8 a 14 + 22 "
                 "= 36; wynik UJEMNY jest niemożliwy, co samo pokazuje, że skrajne korelacje "
                 "nie mogą wystąpić jednocześnie dla wszystkich par (macierz kowariancji musi "
                 "być dodatnio półokreślona). Realne granice wyznacza się z tej macierzy — "
                 "dlatego zadanie uczy ostrożności: prosta suma wariancji zakłada "
                 "nieskorelowanie, którego nikt nie sprawdził. Praktyka: przy portfelu trzech "
                 "aktywów znak korelacji decyduje o ryzyku; przy korelacjach dodatnich "
                 "ryzyko jest WIĘKSZE niż suma wariancji, przy ujemnych — mniejsze."
             ),
             expect="14 tylko przy zerowych kowariancjach; ogólnie + 2·ΣCov, a granice z macierzy "
                    "kowariancji (dodatnio półokreślonej).")
]


def fill() -> None:
    register(_T)
