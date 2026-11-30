# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-zmienna
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""logo-zmienna — Logo: zmienne (make)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import math
from localbench.logo import path_closed, run_logo
import re

def _extract_logo(text: str) -> str:
    """Wyciąga kod Logo z odpowiedzi: blok ```logo / ```text / ``` — albo cały tekst."""
    import re

    body = text or ""
    blocks = re.findall(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    if blocks:
        return blocks[0]
    return body

def _turns(result: dict) -> list[float]:
    segs = result.get("segments") or []
    out: list[float] = []
    for a, b in zip(segs, segs[1:]):
        v1 = (a[1][0] - a[0][0], a[1][1] - a[0][1])
        v2 = (b[1][0] - b[0][0], b[1][1] - b[0][1])
        n1, n2 = math.hypot(*v1), math.hypot(*v2)
        if n1 < 1e-9 or n2 < 1e-9:
            continue
        cosang = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)))
        out.append(math.degrees(math.acos(cosang)))
    return out

def _var_square(text: str) -> tuple[float, str]:
    import re as _re

    src = _extract_logo(text)
    if not src.strip():
        return 0.0, "brak kodu Logo"
    if "make" not in src.lower():
        return 0.0, "brak użycia `make` (zmiennej)"
    # F0450: sama obecność `make` nie wystarcza — kod ma UŻYWAĆ :n, figura ma
    # mieć kąty proste i ciągłość (ciągły romb 60 spełniał stare kontrole).
    if ":n" not in src.lower():
        return 0.0, "kod nie używa zmiennej :n przy rysowaniu"
    result = run_logo(src)
    if not result["ok"]:
        return 0.0, f"błąd wykonania: {result['error']}"
    segs = result["segments"]
    if len(segs) != 4:
        return 0.0, f"narysowano {len(segs)} odcinków, oczekiwano 4"
    if not path_closed(result):
        return 0.0, "figura nie jest domknięta"
    if not all(abs(v - 60) < 1e-6 for v in result["lengths"]):
        return 0.0, f"złe długości: {[round(v, 2) for v in result['lengths']]} (oczekiwano 60)"
    for i in range(4):
        _a_end = segs[i][1]
        _b_start = segs[(i + 1) % 4][0]
        if math.hypot(_b_start[0] - _a_end[0], _b_start[1] - _a_end[1]) > 1e-6:
            return 0.0, f"przerwa w ścieżce między odcinkiem {i + 1} a {(i + 1) % 4 + 1}"
    bad_turns = [round(t, 2) for t in _turns(result) if abs(t - 90) > 1e-3]
    if bad_turns:
        return 0.0, f"to nie kwadrat — kąty między bokami: {bad_turns[:4]} (oczekiwano 90°)"
    # F0450: bok ma zależeć od zmiennej — po podmianie make "n 60 -> 40 figura
    # ma być kwadratem 40 (gdy wzorzec make daje się podstawić).
    if _re.search(r'make\s+"n\s+60\b', src, _re.I):
        _probe = _re.sub(r'(make\s+"n\s+)60\b', r"\g<1>40", src, count=1, flags=_re.I)
        _r2 = run_logo(_probe)
        _s2 = _r2.get("segments") or []
        _l2 = _r2.get("lengths") or []
        if not (_r2["ok"] and len(_s2) == 4 and path_closed(_r2)
                and all(abs(v - 40) < 1e-6 for v in _l2)):
            return 0.0, "bok nie zależy od zmiennej :n (po make \"n 40 brak kwadratu 40)"
    return 1.0, "poprawnie: kwadrat o boku 60 z użyciem zmiennej"

_T: list[Task] = [
    Task(key="logo-zmienna", domain="logo", level=2, lang="pl",
         title="Logo: zmienne (make)",
         prompt=("Napisz program Logo, który ustawia zmienną `n` na 60 (`make \"n 60`) i rysuje kwadrat "
                 "o boku `:n`. Zwróć kod w ```logo."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _var_square(t),
         solution="""make "n 60
repeat 4 [ fd :n rt 90 ]""", expect="""make "n 60
repeat 4 [ fd :n rt 90 ]""")
]


def fill() -> None:
    register(_T)
