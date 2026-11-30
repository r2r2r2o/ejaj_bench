# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-v-opor-zastepczy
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
"""fiz-v-opor-zastepczy — Fizyka: dwa oporniki i dwa razy większy opór (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-v-opor-zastepczy", domain="fizyka",
             level=5,
             title="Fizyka: dwa oporniki i dwa razy większy opór (V)",
             prompt=(
                 "Masz dwa oporniki po 10 omów. Student twierdzi, że niezależnie od sposobu "
                 "połączenia opór zastępczy będzie taki sam, bo „opory się sumują”. Policz oba "
                 "przypadki i wyjaśnij, dlaczego w jednym z nich wynik jest mniejszy niż każdy z "
                 "oporników osobno."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["20", "dwadzieścia", "dwadziescia"],
                 ["5", "pięć", "piec"],
                 ["odwrotnoś", "odwrotnos", "1/r", "przewodnoś", "przewodnos"],
                 ["więcej dróg", "wiecej drog", "dodatkow", "równoległ", "rownolegl", "rozgałęzi"],
                 ["mniejsz", "mniejszy", "niż każdy", "niz kazdy", "niż pojedynczy", "niz pojedynczy"],
             ]),
             solution=(
                 "Szeregowo opór zastępczy wynosi 10 + 10 = 20 omów — tu student ma rację. "
                 "RÓWNOLEGLE wynosi (10 · 10) / (10 + 10) = 5 omów, czyli MNIEJ niż każdy z "
                 "oporników osobno, i to jest sedno. Powód: przy połączeniu RÓWNOLEGŁYM prąd ma "
                 "WIĘCEJ DRÓG, więc przy tym samym napięciu płynie go więcej — a większy prąd "
                 "przy tym samym napięciu to mniejszy opór. Formalnie sumuje się nie opór, a "
                 "PRZEWODNOŚĆ, czyli ODWROTNOŚĆ oporu: 1/R = 1/10 + 1/10 = 2/10, stąd R = 5. "
                 "Reguła: przy każdym dodatkowym RÓWNOLEGŁYM odbiorniku opór zastępczy maleje "
                 "(i jest mniejszy od najmniejszego składowego), a przy SZEREGOWYM rośnie. To "
                 "wyjaśnia, dlaczego w instalacji domowej odbiorniki łączymy równolegle: każdy "
                 "dostaje pełne napięcie, a dołożenie żarówki nie przygasza pozostałych w takim "
                 "stopniu jak szeregowo. Uwaga na odwrotność: większy opór to mniejszy prąd, "
                 "więc „opór mniejszy niż każdy z osobna” nie jest błędem — to skutek "
                 "rozgałęzienia."
             ),
             expect="""Szeregowo 20 Ω, równolegle 5 Ω; sumuje się przewodność (1/R), bo prąd ma więcej dróg.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: mniejsz, mniejszy, niż każdy, niz kazdy, niż pojedynczy, niz pojedynczy.""")
]


def fill() -> None:
    register(_T)
