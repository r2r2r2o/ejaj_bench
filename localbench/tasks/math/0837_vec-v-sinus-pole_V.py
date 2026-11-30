# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-v-sinus-pole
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
"""vec-v-sinus-pole — Wektory: pole z sinusa (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-v-sinus-pole", domain="wektory", level=5, tags=["statyczna"],
             title="Wektory: pole z sinusa (very hard)",
             prompt=(
                 "Dlaczego pole równoległoboku to |a×b|, a nie a·b? Wyjaśnij oba wzory geometrycznie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sinus", "sin", "sinusem"],
                 ["cosinus", "cos", "równoległ", "rownolegl", "rzut"],
                 ["wysokość", "wysokosc", "podstawa", "base", "height"],
                 ["prostopadł", "prostopadl", "składowa prostopadła", "skladowa prostopadla"],
                 ["znika", "zero", "dla równoległych", "dla rownoleglych", "nie ma pola"],
             ]),
             solution=(
                 "Iloczyn wektorowy ma wartość |a||b|·SINUS(kąta), czyli PODSTAWA razy WYSOKOŚĆ "
                 "— dokładnie pole równoległoboku. Iloczyn skalarny daje |a||b|·COSINUS, a to "
                 "miara RZUTU (składowej równoległej), nie pola. Geometrycznie: pole zależy od "
                 "SKŁADOWEJ PROSTOPADŁEJ. Dla wektorów RÓWNOLEGŁYCH sinus jest zerem, więc "
                 "iloczyn wektorowy też jest zerem — i pole faktycznie ZNIKA."
             ),
             expect="""|a×b| = |a||b|sin = podstawa × wysokość; a·b daje rzut, nie pole.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: prostopadł, prostopadl, składowa prostopadła, skladowa prostopadla, znika, zero, dla równoległych, dla rownoleglych, nie ma pola.""")
]


def fill() -> None:
    register(_T)
