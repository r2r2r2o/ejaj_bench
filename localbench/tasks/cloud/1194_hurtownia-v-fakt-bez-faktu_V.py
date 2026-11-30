# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-v-fakt-bez-faktu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""hurtownia-v-fakt-bez-faktu — Hurtownia: zdarzenie bez miary (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-v-fakt-bez-faktu", domain="hurtownia", level=5, tags=["statyczna"],
             title="Hurtownia: zdarzenie bez miary (very hard)",
             prompt=(
                 "Chcesz raportować samo wystąpienie zdarzenia (np. wizyta na stronie), bez żadnej "
                 "kwoty. Jak to zamodelować w tabeli faktów i na co uważać przy zliczaniu?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["fakt bez miar", "factless", "bez miar", "bez miary"],
                 ["liczb", "count", "zlicz", "zliczaj"],
                 ["ziarn", "grain", "jeden wiersz", "jeden rekord"],
                 ["duplikat", "zdublow", "podwójn", "podwojn", "unikatow", "unikaln"],
                 ["distinct", "odrębn", "odrebn", "unikaln"],
             ]),
             solution=(
                 "To tabela faktów bez miar (factless fact table): jeden wiersz = jedno zdarzenie, "
                 "same klucze obce do wymiarów. Miary nie ma, więc raportuje się przez zliczanie "
                 "wierszy (`COUNT(*)`). Uwaga na dublowanie: jeśli ziarno nie jest unikalne "
                 "(np. wielokrotne odsłony liczone podwójnie przy złym joinie), lepiej liczyć "
                 "`COUNT(DISTINCT klucz)` — inaczej liczby są zawyżone."
             ),
             expect="""Factless fact + COUNT(*); przy możliwych duplikatach COUNT(DISTINCT).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ziarn, grain, jeden wiersz, jeden rekord.""")
]


def fill() -> None:
    register(_T)
