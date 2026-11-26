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
    Task(key="basic-prawd-kostka", domain="prawdopodobienstwo", difficulty=1, lang="pl", title="Prawdopodobieństwo: kostka (banalne)",
         prompt="Prawdopodobieństwo wyrzucenia szóstki na kostce? Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`.",
         max_tokens=150, evaluator=lambda t, _=(""): _fraction_and_percent(t), expect="P = 1/6 ≈ 16,7%.")
]


def fill() -> None:
    register(_T)
