# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-procent-skladany-lata
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=a7085c7bceeada15
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-procent-skladany-lata — Matematyka: procent składany

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import keep_attributes, single_answer

_T: list[Task] = [
    Task(key="mat-procent-skladany-lata", domain="matematyka", level=2, lang="pl", title="Matematyka: procent składany",
         prompt=("Lokata 10 000 zł na 5% rocznie, kapitalizacja roczna, na 3 lata. Ile będzie po 3 latach? "
                 "Podaj z dokładnością do 1 zł. Format: `Kwota: <liczba> zł`."),
         max_tokens=250,
         # WZORZEC MIECIL DWIE ROZNE POSTACIE TEJ SAMEJ LICZBY („11 576" w etykiecie
         # i „11576,25" w nawiasie). Audyt podmienial wynik na 999 i ocena dalej
         # byla 1.00, bo etykieta zostawala poprawna — audyt nie mogl odroznic
         # „wynik podmieniony" od „wynik nadal poprawny". Jedna liczba w wzorcu
         # usuwa niejednoznacznosc; zapis z separatorem tysiecy nadal jest akceptowany
         # przez `_w_tolerancji` („11 576" i „11576").
         # Karta 148 core-v1: jeden wynik przy `Kwota:`; atrybuty dotychczasowego has_num zostają.
         evaluator=keep_attributes(single_answer(number_is(11576, tol=0.251), strict_label=True),
                                   has_num(11576, 0.251, ["zł", "zl", "kwota"])),
         expect="Kwota: 11576 zł (10 000 zł rośnie o 5% trzy razy z rzędu).")
]


def fill() -> None:
    register(_T)
