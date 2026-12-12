# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-decyzje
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""logika-decyzje — Decyzja według reguł biznesowych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import labelled_values
from localbench.tasks import Task, register


_ESCALATE = re.compile(
    r'eskaluj(?:\s*(?:[,–—-]\s*)?(?:bo|gdyz|poniewaz|ze wzgledu na)\s+[^.!?]+'
    r'|\s*\([^()]+\))?'
)


def _decision(text: str, _ref: str = '') -> tuple[float, str]:
    fields = labelled_values(text, ('decyzja', 'ostatecznie'))
    declared = fields.get('decyzja', [])
    decisions = declared + fields.get('ostatecznie', [])
    ok = bool(declared) and all(_ESCALATE.fullmatch(value) for value in decisions)
    return float(ok), 'decyzja: eskaluj (reguła 2)' if ok else 'brak jednoznacznej decyzji: eskaluj'

_T: list[Task] = [
    Task(
        key="logika-decyzje", domain="logika", level=3,
        title="Decyzja według reguł biznesowych",
        prompt=(
            "Reguły (mają pierwszeństwo od góry):\n"
            "1. Jeśli klient jest zablokowany → odrzuć.\n"
            "2. Jeśli kwota > 10 000 → eskaluj.\n"
            "3. Jeśli klient ma historię spłat → zatwierdź.\n"
            "4. W przeciwnym razie → eskaluj.\n"
            "Klient: zablokowany=NIE, kwota=25000, historia spłat=TAK.\n"
            "Jaka jest decyzja? Format: `Decyzja: <zatwierdź/odrzuć/eskaluj>`."
        ),
        max_tokens=300,
         evaluator=_decision,
        expect="Decyzja: eskaluj, ponieważ kwota 25000 przekracza 10000 (reguła 2 ma pierwszeństwo przed regułą 3).",
    )
]


def fill() -> None:
    register(_T)
