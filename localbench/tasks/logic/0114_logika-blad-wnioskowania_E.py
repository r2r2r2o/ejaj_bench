# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-blad-wnioskowania
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""logika-blad-wnioskowania — Wykrycie błędu logicznego

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_FALLACY = re.compile(
    r'niepoprawne\s*:\s*(?:(?:afirmacja|potwierdzenie)\s+nastepnika|odwrocenie\s+implikacji'
    r'|affirmatio\s+consequentis)(?:\s*\(([^()]+)\))?\s*\.?', re.I,
)
_REVISION = re.compile(r'\b(?:poprawka|sprostowanie|ostatecznie|a raczej|wlasciwy blad)\b', re.I)

def _eval_fallacy(text: str) -> tuple[float, str]:
    match = _FALLACY.fullmatch(fold_diacritics(presentation_text(text)))
    if match and not _REVISION.search(match[1] or ''):
        return 1.0, 'niepoprawne: afirmacja następnika'
    return 0.0, 'wymagany werdykt „Niepoprawne” i nazwa błędu'

_T: list[Task] = [
    Task(
        key="logika-blad-wnioskowania", domain="logika", level=2,
        title="Wykrycie błędu logicznego",
        prompt=(
            "Przesłanki: (1) Jeśli pada, to ulice są mokre. (2) Ulice są mokre.\n"
            "Wniosek: pada.\n"
            "Czy wnioskowanie jest poprawne? Podaj nazwę błędu (po polsku lub łacinie).\n"
            "Format: `Niepoprawne: <nazwa błędu>`."
        ),
        max_tokens=250,
        evaluator=lambda text, _r="": _eval_fallacy(text),
        expect="Niepoprawne: afirmacja następnika (odwrócenie implikacji).",
    )
]


def fill() -> None:
    register(_T)
