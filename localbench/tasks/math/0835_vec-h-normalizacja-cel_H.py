# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-h-normalizacja-cel
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""vec-h-normalizacja-cel — Wektory: po co normalizować (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-h-normalizacja-cel", domain="wektory", level=4, tags=["edge", "statyczna"],
             title="Wektory: po co normalizować (hard)",
             prompt=(
                 "Po co normalizuje się wektor? Co się zachowuje, a co ginie, i kiedy to błąd?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["kierunek", "zwrot", "orientacj"],
                 ["długość", "dlugosc", "jednostkow", "długość jeden"],
                 ["traci", "ginie", "zatraca", "znika", "informacj o"],
                 ["zero", "zerow", "dzielenie przez", "nie można normalizować"],
             ]),
             solution=(
                 "Normalizacja zachowuje KIERUNEK i ZWROT, a sprowadza DŁUGOŚĆ do jedynki (wektor "
                 "jednostkowy). Traci się informację o DŁUGOŚCI — jeśli długość niosła znaczenie "
                 "(np. prędkość, siła, nakład), odwracalnie jej nie odzyskasz bez zapisania "
                 "skali. Błąd przy wektorze ZEROWYM: nie da się go znormalizować, bo dzielenie "
                 "przez zero."
             ),
             expect="""Zachowuje kierunek, gubi długość; wektor zerowy nie da się znormalizować.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: traci, ginie, zatraca, znika, informacj o.""")
]


def fill() -> None:
    register(_T)
