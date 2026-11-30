# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-prawd-kostka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""basic-prawd-kostka — Prawdopodobieństwo: kostka (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _fraction_and_percent(text: str) -> tuple[float, str]:
    """Ułamek i procent niezależnie + spójność (F0434, P=1/6).

    Dawny kw-OR zaliczał '1/6, czyli 50%'. Obie reprezentacje dają 1.0,
    jedna poprawna przy braku drugiej 0.5, jawny konflikt 0.0.
    """
    import re as _re

    from localbench.util import has_asserted_fraction, has_asserted_number, is_global_flip
    from localbench.tasks._internal.ext import _has_asserted_equivalent_fraction

    body = text or ""
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if is_global_flip(body):
        return 0.0, "odwrócona konkluzja"
    frac_ok, frac_bad = False, False
    for m in _re.finditer(r"(?<![\d/+-])(\d{1,18})\s*/\s*(\d{1,18})(?![\d/])", body):
        num, den = int(m.group(1)), int(m.group(2))
        if den == 0 or not has_asserted_fraction(body, f"{num}/{den}"):
            continue
        if abs(num / den - 1 / 6) <= 1e-9:
            frac_ok = True
        else:
            frac_bad = True
    if not frac_ok:
        # dziesiętna postać ułamka (0,167) zamiast zapisu a/b — tylko
        # pozytywnie (gołe decimale w rachunkach nie są zarzutem)
        for m in _re.finditer(r"(?<![\d.,])(\d+[.,]\d+)(?![\d.,])", body):
            try:
                val = float(m.group(1).replace(",", "."))
            except ValueError:
                continue
            if abs(val - 1 / 6) <= 5e-4 and has_asserted_number(body, val, 1e-9):
                frac_ok = True
                break
    pct_ok, pct_bad = False, False
    for m in _re.finditer(r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*%(?![\d%])", body):
        try:
            val = float(m.group(1).replace(",", "."))
        except ValueError:
            continue
        if not has_asserted_number(body, val, 1e-9):
            continue
        if abs(val - 100 / 6) <= 0.1:
            pct_ok = True
        else:
            pct_bad = True
    if frac_ok and pct_ok:
        return 1.0, "ułamek i procent zgodne"
    if (frac_ok and pct_bad) or (pct_ok and frac_bad):
        return 0.0, "sprzeczne reprezentacje ułamka i procentu"
    if frac_ok or pct_ok:
        return 0.5, "tylko jedna poprawna reprezentacja"
    return 0.0, "brak poprawnego ułamka i procentu"

_T: list[Task] = [
    Task(key="basic-prawd-kostka", domain="prawdopodobienstwo", level=1, lang="pl", title="Prawdopodobieństwo: kostka (banalne)",
         prompt="Prawdopodobieństwo wyrzucenia szóstki na kostce? Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`.",
         max_tokens=150, evaluator=lambda t, _=(""): _fraction_and_percent(t), expect="P = 1/6 ≈ 16,7%.")
]


def fill() -> None:
    register(_T)
