# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-h-wielokat-wewnetrzny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""logo-h-wielokat-wewnetrzny — Logo: kąt wewnętrzny a obrót żółwia

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _octagon(text: str) -> tuple[float, str]:
    """logo-h-wielokat-wewnetrzny (F0454): kod + KOMENTARZ z poprawnym skrętem.

    135° to kąt wewnętrzny, 45° to skręt żółwia (rt albo lt). Literał 45 z kodu
    nie liczy się jako komentarz; komentarz głoszący skręt 135° tnie wynik ×0,5.
    """
    import re as _re

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    score = 0.0
    if "to osmiokat" in low:
        score += 0.2
    if "repeat 8" in low or "8 [" in low:
        score += 0.2
    if _re.search(r"\b(rt|right|lt|left)\s+45\b", low):
        score += 0.2
    if "fd :bok" in low or "forward :bok" in low:
        score += 0.2
    _kom = " ".join(_ln.split(";", 1)[1] for _ln in low.splitlines() if ";" in _ln)
    _zly = bool(_re.search(
        r"(skrę\w*|skre\w*|obró\w*|obro\w*|turn)(\s+\w+){0,2}\s*"
        r"(o\s+|to\s+|wynosi\s+|jest\s+|=)?\s*135\b", _kom))
    if _zly:
        return round(score * 0.5, 2), "komentarz głosi skręt 135° (KARA×0,5)"
    _kom_ok = ("45" in _kom and (
        any(_c in _kom for _c in ("skrę", "skre", "obró", "obro", "turn", "żółw", "zolw"))
        or _re.search(r"\brt\b|\blt\b", _kom)))
    if _kom_ok:
        score += 0.2
    return round(score, 2), f"kod={score - (0.2 if _kom_ok else 0):.1f} | komentarz={'ok' if _kom_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="logo-h-wielokat-wewnetrzny", domain="logo", level=4, tags=["edge", "statyczna"],
             title="Logo: kąt wewnętrzny a obrót żółwia",
             prompt=(
                 "Napisz procedurę `osmiokat :bok`, która rysuje ośmiokąt foremny o boku `:bok`. "
                 "W komentarzu podaj, ile wynosi kąt skrętu żółwia."
             ),
             max_tokens=450,
             evaluator=lambda t, _=(""): _octagon(t),
             solution=(
                 "to osmiokat :bok\n"
                 "  repeat 8 [fd :bok rt 45]\n"
                 "end\n\n"
                 "; Kąt wewnętrzny ośmiokąta foremnego to 135 stopni, więc żółw skręca o 45 (180 - 135)."
             ),
             expect="to osmiokat :bok\n  repeat 8 [fd :bok rt 45]\nend\n; kąt skrętu żółwia to 45 (pełen obrót 360/8).")
]


def fill() -> None:
    register(_T)
