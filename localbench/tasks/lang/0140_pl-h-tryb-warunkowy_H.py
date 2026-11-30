# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-h-tryb-warunkowy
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
"""pl-h-tryb-warunkowy — Polski: tryb warunkowy a rodzaj (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-tryb-warunkowy", domain="polski", level=4, tags=["edge", "statyczna"],
             title="Polski: tryb warunkowy a rodzaj (hard)",
             prompt=(
                 "Dlaczego „bym zrobiła” i „bym zrobił” to nie to samo, a „zrobiłbym” da się "
                 "napisać razem? Wyjaśnij zasady zapisu cząstki „-bym”."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["rodzaj", "rodzaju", "żeńsk", "zensk", "męsk", "mesk"],
                 ["osobow", "osobowa", "końcówk", "koncowk", "1. os"],
                 ["łącznie", "lacznie", "razem", "osobno", "rozdzieln"],
                 ["po czasowniku", "na końcu", "na koncu", "przed czasownikiem"],
             ]),
             solution='Forma „bym zrobiła” vs „bym zrobił” różni się RODZAJEM (żeński vs męski) — cząstka `-bym` sama nie niesie rodzaju, robi to imiesłów. Zapis: po CZASOWNIKU cząstkę pisze się ŁĄCZNIE („zrobiłbym”), a gdy stoi PRZED czasownikiem — OSOBNO („bym zrobił”). Cząstka odmienia się przez OSOBY (bym, byś, by, byśmy, byście), czyli jest ruchomą końcówką osobową, a nie formą rodzajową.',
             expect="""Rodzaj niesie imiesłów, nie -bym; po czasowniku łącznie, przed — osobno; -bym odmienia się przez osoby.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: osobow, osobowa, końcówk, koncowk, 1. os.""")
]


def fill() -> None:
    register(_T)
