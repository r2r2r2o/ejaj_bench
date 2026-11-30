# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-regex-cyfry
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""basic-regex-cyfry — Regex: tylko cyfry (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _digits(text: str) -> tuple[float, str]:
    import re as _re
    from localbench.util import extract_code

    pattern = (extract_code(text or "", ("regex", "re")) or "").strip().splitlines()
    pat = (pattern[0] if pattern else (text or "")).strip().strip("`'\"")
    if not pat:
        return 0.0, "brak wzorca"
    # Sama odpowiedź „123” (albo dowolny ciąg cyfr) kompiluje się jako regex i formalnie
    # „pasuje do cyfr” — ale to nie jest WZORZEC, tylko liczba. Wzorzec musi cokolwiek
    # znaczyć: klasę znaków, kwantyfikator, kotwicę albo grupę.
    if not _re.search(r"[\\^$.*+?(){}\[\]|]", pat):
        return 0.0, f"to nie wzorzec, tylko literalny tekst: {pat[:30]!r}"
    try:
        rx = _re.compile(pat)
    except _re.error as exc:
        return 0.0, f"nie kompiluje: {exc}"
    except RecursionError:
        # Regex z setkami niezamkniętych grup wywala parser CPythona. To WINA
        # ODPOWIEDZI, nie środowiska — wcześniej `RecursionError` leciał wyżej,
        # `_evaluate` opakowywał go w `INFRASTRUKTURA`, a zadanie trafiało do
        # „pominiętych” i WYPADAŁO z mianownika. Model sypiący 900 nawiasami
        # zamiast 0 dostawał zadanie nieocenione.
        return 0.0, "wzorzec zbyt głęboko zagnieżdżony (parser padł)"
    ok = bool(rx.search("12345")) and not rx.search("abc") and not rx.search("12a")
    return (1.0 if ok else 0.0), ("ok" if ok else "wzorzec nie spełnia kryteriów (cyfry tak, litery nie)")

_T: list[Task] = [
    Task(key="basic-regex-cyfry", domain="regex", level=1, lang="pl", title="Regex: tylko cyfry (banalne)",
         prompt="Napisz regex dopasowujący wyłącznie ciąg cyfr (co najmniej jedna). Zwróć wzorzec w ```regex.",
         max_tokens=150, evaluator=lambda t, _=(""): _digits(t), expect=r"^\d+$")
]


def fill() -> None:
    register(_T)
