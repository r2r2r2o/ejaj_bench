# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-callstack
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
"""windbg-callstack — WinDbg: czytanie stosu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

STATIC = ["statyczna"]

def _windbg_stack(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    t = fold_diacritics((text or '').lower())
    stack = bool(re.search(r'(?<![\w!])k(?:b|v)?(?!\w)', t))
    missing = bool(re.search(r'\b(?:brak|bez|niedostepn|nie\s+ma)\w*', t)) and bool(re.search(r'nazw|symbol|pdb', t)) and bool(re.search(r'adres|nazw|lini|danych typ', t))
    server = bool(re.search(r'\.symfix\b|msdl\.microsoft\.com', t))
    good = stack and missing and server
    return (1.0 if good else 0.0), f'stos={stack}, brak_symboli={missing}, serwer={server}'

_T: list[Task] = [
    Task(key="windbg-callstack", domain="windbg", level=2, tags=STATIC,
             title="WinDbg: czytanie stosu",
             prompt=("Jak odczytać stos wywołań w WinDbg i co oznacza brak symboli? Podaj komendę "
                     "do załadowania symboli z serwera Microsoftu."),
             max_tokens=500,
             evaluator=_windbg_stack,
             expect="Stos: `k` / `kb` / `kv`. Brak symboli = adresy bez nazw funkcji. "
                    "`.symfix; .reload` ustawia serwer symboli Microsoftu "
                    "(`srv*C:\\symbols*https://msdl.microsoft.com/download/symbols`).")
]


def fill() -> None:
    register(_T)
