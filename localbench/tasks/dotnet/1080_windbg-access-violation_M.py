# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-access-violation
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""windbg-access-violation — WinDbg: analiza Access Violation

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

STATIC = ["statyczna"]

def _windbg_av(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    t = fold_diacritics((text or '').lower())
    analyze = bool(re.search(r'!analyze\s+-v\b', t))
    stack = bool(re.search(r'(?<![\w!])k(?:b|v)?(?!\w)', t))
    null = bool(re.search(r'\b(?:null|0x0|zer)\b', t))
    inspect = bool(re.search(r'odczyt|rejestr|argument|adres', t))
    good = analyze and stack and null and inspect
    return (1.0 if good else 0.0), f'analiza={analyze}, stos={stack}, null={null}, kontrola={inspect}'

_T: list[Task] = [
    Task(key="windbg-access-violation", domain="windbg", level=3, tags=STATIC,
             title="WinDbg: analiza Access Violation",
             prompt=("Masz zrzut z `Access violation` (0xC0000005). Jakie komendy uruchomisz "
                     "po kolei i czego szukasz? Wspomnij o `!analyze -v`, `k` i sprawdzeniu "
                     "wskaźnika null."),
             max_tokens=1000,
             evaluator=_windbg_av,
             expect="1) `!analyze -v` — typ wyjątku i podejrzany moduł. 2) `k` — stos w miejscu "
                    "błędu. 3) sprawdzenie rejestru/argumentu, który jest NULL (adres 0x0) — "
                    "najczęstsza przyczyna AV.")
]


def fill() -> None:
    register(_T)
