# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-stoliki
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""log-stoliki — Logika: wnioskowanie z ograniczeń

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _seating(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    order = [w for w in ("celina", "anna", "ania", "bartek") if w in low]
    idx = {w: low.find(w) for w in order}
    if not all(name in low for name in ("celina", "bartek")) or not ("anna" in low or "ania" in low):
        return 0.0, "brak którejś z osób"
    if idx.get("celina", 1 << 30) < idx.get("bartek", -1) and (
            idx.get("celina", 1 << 30) < idx.get("anna", idx.get("ania", 1 << 30))
            < idx.get("bartek", -1)):
        return 1.0, "poprawnie: Celina, Anna, Bartek"
    return 0.0, "zła kolejność (wymagane: Celina, Anna, Bartek)"

_T: list[Task] = [
    Task(key="log-stoliki", domain="logika", level=3, lang="pl",
         title="Logika: wnioskowanie z ograniczeń",
         prompt=("Trzy osoby siedzą przy stole w rzędzie: Anna, Bartek i Celina. Anna nie siedzi na końcu, "
                 "Celina siedzi na lewo od Bartka. Podaj kolejność od lewej do prawej (dwa rozwiązania?). "
                 "Format: `<imię>, <imię>, <imię>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _seating(t),
         expect="Celina, Anna, Bartek — kolejność lewej do prawej (Ania nie na końcu, Celina na lewo od Bartka).")
]


def fill() -> None:
    register(_T)
