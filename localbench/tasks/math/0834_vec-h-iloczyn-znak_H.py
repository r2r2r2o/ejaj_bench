# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-h-iloczyn-znak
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
"""vec-h-iloczyn-znak — Wektory: znak iloczynu skalarnego (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-h-iloczyn-znak", domain="wektory", level=4, tags=["edge", "statyczna"],
             title="Wektory: znak iloczynu skalarnego (hard)",
             prompt=(
                 "Co oznacza dodatni, a co ujemny iloczyn skalarny? Podaj interpretację geometryczną "
                 "i związek z kątem."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["cos", "cosinus"],
                 ["ostr", "ostry", "mniej niż 90", "mniej niz 90", "< 90"],
                 ["rozwart", "rozwarty", "więcej niż 90", "wiecej niz 90", "> 90"],
                 ["rzut", "projekcj", "składow", "skladow"],
             ]),
             solution=(
                 "Iloczyn skalarny to |a||b|·COS(kąta), więc jego znak zależy od cosinusa. DODATNI "
                 "oznacza kąt OSTRY (mniej niż 90°), ZERO — kąt prosty, UJEMNY — kąt ROZWARTY "
                 "(więcej niż 90°). Geometrycznie iloczyn mierzy, jak duży jest RZUT jednego "
                 "wektora na kierunek drugiego: przy kącie rozwartym rzut wypada przeciwnie."
             ),
             expect="""Dodatni = kąt ostry, zero = prosty, ujemny = rozwarty; miara rzutu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: cos, cosinus.""")
]


def fill() -> None:
    register(_T)
