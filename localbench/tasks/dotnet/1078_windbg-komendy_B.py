# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-komendy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""windbg-komendy — WinDbg: podstawowe komendy (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

STATIC = ["statyczna"]

def _windbg_commands(text: str, reference: str = '') -> tuple[float, str]:
    """Heurystycznie wiąże każdy opis z poprzedzającą go nazwą komendy."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    pattern = re.compile(r'!analyze\s*-v\b|(?<![\w!])(?:k|lm)(?!\w)')
    matches = list(pattern.finditer(body))
    descriptions = {}
    for i, m in enumerate(matches):
        cmd = '!analyze -v' if m.group().startswith('!') else m.group()
        segment = body[m.end():matches[i+1].start() if i+1 < len(matches) else len(body)]
        descriptions.setdefault(cmd, []).append(segment)
    def one(cmd, terms):
        parts = descriptions.get(cmd, [])
        return len(parts) == 1 and any(term in parts[0] for term in terms)
    analyze = one('!analyze -v', ('analiz', 'raport', 'bugcheck', 'exception', 'wyjatek'))
    stack = one('k', ('stos', 'stack', 'ramki wywolan', 'ramk wywolan', 'ramki', 'stack trace'))
    modules = one('lm', ('modul', 'dll', 'exe', 'modules'))
    return (1.0 if analyze and stack and modules else 0.0), f'analiza={analyze} | stos={stack} | moduly={modules}'

_T: list[Task] = [
    Task(key="windbg-komendy", domain="windbg", level=1, tags=STATIC,
             title="WinDbg: podstawowe komendy (banalne)",
             prompt=("Do czego służą komendy `!analyze -v`, `k` i `lm` w WinDbg? Odpowiedz krótko "
                     "przy każdej."),
             max_tokens=300,
             evaluator=_windbg_commands,
             expect="`!analyze -v` — automatyczna analiza zrzutu (przyczyna crasha). `k` — stos "
                    "wywołań (call stack). `lm` — lista załadowanych modułów z adresami.")
]


def fill() -> None:
    register(_T)
