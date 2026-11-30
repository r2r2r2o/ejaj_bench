# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-h-rownoleglosc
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
"""vec-h-rownoleglosc — Wektory: warunek równoległości (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key="vec-h-rownoleglosc", domain="wektory", level=4, tags=["edge", "statyczna"],
             title="Wektory: warunek równoległości (hard)",
             prompt=(
                 "Dane są wektory u = (2, −3, 1) i v = (−4, 6, k).\n"
                 "a) Dla jakiego k są równoległe (współliniowe)?\n"
                 "b) Jak to sprawdzić iloczynem wektorowym?\n"
                 "c) Czy przy tym k są zgodnie, czy przeciwnie skierowane?"
             ),
             max_tokens=1000,
             evaluator=vector_review(must_have([
                 ["-2", "−2", "k = -2", "k=-2"],
                 ["iloczyn wektorow", "cross", "zero", "zerow"],
                 ["przeciwn", "−", "-", "odwrotn"],
                 ["dwa razy", "dwukrotn", "drugi jest", "2 razy"],
             ]), 'orientation'),
             solution=(
                 'a) v musi być wielokrotnością u: v = t·u. Z pierwszej współrzędnej '
                 '−4 = 2t → t = −2. Sprawdzamy drugą: 6 = −2·(−3) = 6 ✓. Trzecia: '
                 'k = −2·1 = −2. Zatem k = −2.\n'
                 'b) Równoległość ⇔ iloczyn wektorowy u × v = (0,0,0). Tu u × v da wektor '
                 'zerowy dla k = −2 (i tylko wtedy).\n'
                 'c) t = −2 < 0, więc wektory są PRZECIWNIE skierowane (zwroty przeciwne), '
                 'a v jest dwa razy dłuższy od u.'
             ),
             expect="""k = −2; u × v = 0; t < 0 → przeciwnie skierowane.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: iloczyn wektorow, cross, zero, zerow, dwa razy, dwukrotn, drugi jest, 2 razy.""")
]


def fill() -> None:
    register(_T)
