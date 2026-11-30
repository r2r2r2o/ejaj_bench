# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-h-rozum-kant
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""fil-h-rozum-kant — Epistemologia: syntetyczne a priori

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-h-rozum-kant", domain="filozofia", level=4, tags=["edge"],
             title="Epistemologia: syntetyczne a priori",
             prompt=("Kant twierdził, że 7 + 5 = 12 jest syntetyczne a priori. "
                     "Co wynika z dowodliwości tego twierdzenia w arytmetyce Peano, "
                     "a czego nie rozstrzyga ona o analityczności?"),
             max_tokens=500,
             evaluator=must_have([["aksjomat"], ["jest dowodliw", "można dowieść", "mozna dowiesc", "wynika z aksjomat"],
                                  ["analityczn"], ["definicj", "filozof", "sporn"]]),
             solution="W arytmetyce Peano to twierdzenie jest DOWODLIWE. Samo to nie rozstrzyga ANALITYCZNOŚCI: zależy ona od DEFINICJI i filozofii matematyki, w tym statusu aksjomatów.",
             expect="""Dowodliwość w PA nie rozstrzyga filozoficznej analityczności.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: aksjomat, jest dowodliw, można dowieść, mozna dowiesc, wynika z aksjomat.""")
]


def fill() -> None:
    register(_T)
