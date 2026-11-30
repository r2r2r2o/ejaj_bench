# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-rownanie
# verifier_kind=consistency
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
"""mat-rownanie — Równanie kwadratowe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _quadratic(text: str) -> tuple[float, str]:
    """Rownanie x^2-5x+6=0: wymagamy OBU pierwiastkow (2 i 3) w odpowiedzi."""
    import re as _re

    body = (text or "").lower()
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    # NUMERY PUNKTÓW LISTY TO NIE PIERWIASTKI. Zmierzone: odpowiedź „1. \n2. \n3. "
    # (same puste punkty) dostawała 1,00, bo „2" i „3" pasowały do `\b2\b`/`\b3\b`.
    # To samo dotyczy numeracji wierszy i „krok 2", „krok 3".
    # Zostawiamy tylko linie, które nie są gołym numerem punktu.
    # WYMAGAMY interpunkcji po numerze („1." / „2)" / „3:"). Sama cyfra NIE jest
    # numerem punktu — inaczej odpowiedź „22" albo rok „3" znikałyby jako lista.
    _linie = [ln for ln in body.splitlines()
              if not _re.fullmatch(r"\s*[-*•]?\s*\d+[.):\]]\s*", ln)]
    body = "\n".join(_linie)
    # Warunek: BRAK TREŚCI, nie „krótko". „2" to poprawna odpowiedź (jeden
    # pierwiastek, 0,30), a po odsianiu numerów punktów zostało z niej „2" —
    # długość 1 znaku NIE jest tu dowodem pustki.
    if not body.strip():
        return 0.0, "pusta odpowiedź (same numery punktów)"
    has2 = bool(_re.search(r"x1\s*=\s*2|\b2\b", body))
    has3 = bool(_re.search(r"x2\s*=\s*3|x\s*=\s*3|\b3\b", body))
    # „krok 2"/„krok 3" jako numeracja kroków też nie są pierwiastkami
    if _re.search(r"krok\s*2", body) or _re.search(r"krok\s*3", body):
        return 0.0, f"to numeracja kroków, nie pierwiastki: {body[:60]!r}"
    if has2 and has3:
        return 1.0, "oba pierwiastki 2 i 3"
    if has2 or has3:
        return 0.3, f"tylko jeden pierwiastek: 2={has2}, 3={has3}"
    return 0.0, f"brak pierwiastków 2 i 3: {body[:60]!r}"

_T: list[Task] = [
    Task(
        key="mat-rownanie", domain="matematyka", level=2,
        title="Równanie kwadratowe",
        prompt=(
            "Rozwiąż równanie x^2 - 5x + 6 = 0. Podaj oba pierwiastki.\n"
            "Format: `x1=<liczba>, x2=<liczba>` (rosnąco)."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _quadratic(text),
        expect="x1=2, x2=3",
    )
]


def fill() -> None:
    register(_T)
