# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci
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
"""prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci — Prawdopodobieństwo: kowariancja 0 i mimo to zależność (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _cov_zero(text: str) -> tuple[float, str]:
    """prawd-v-kowariancja-zero (F0436): kontrprzykład niezależny od skali nośnika.

    Symetryczna trójka {-a, 0, a} z Y = X² daje cov = 0 przy pełnej zależności
    dla KAŻDEGO a ≠ 0 (E[X] = E[X³] = 0 z symetrii) — kanoniczne {-1,0,1} było
    tylko przykładem. Grupa nośnika to regex z backreferencją, nie literał.
    """
    import re as _re

    low = (text or "").lower().replace("−", "-")
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    score = 0.0
    if any(_c in low for _c in ("kowariancja", "kowariancji", "cov")):
        score += 0.2
    if any(_c in low for _c in ("brak związku liniow", "brak zwiazku liniow",
                                "tylko brak", "pociąga za sobą", "pociaga za soba",
                                "ale nie odwrotnie", "nie wynika", "nie implikuje",
                                "jedynie brak")) or (_re.search(r"p\s*\(y[^)]*\|[^)]*\)\s*=", low)
                                    and _re.search(r"p\s*\(y[^)|]*\)\s*=", low)):
        score += 0.2
    if "liniow" in low:
        score += 0.2
    # symetryczna trójka -a, 0, a (dowolna skala, separatory , ; i, nawiasy)
    if (_re.search(r"-(\d+(?:[.,]\d+)?)\s*[,;]\s*0\s*[,;]\s*\1\b", low)
            or _re.search(r"-(\d+(?:[.,]\d+)?)\s+i\s+0\s+i\s+\1\b", low)):
        score += 0.2
    if any(_c in low for _c in ("kwadrat", "nieliniow", "x²", "x^2", "y = x",
                                "y=x", "znając", "znajac", "zdeterminowan",
                                "warunkow", "p(y", "p (y")):
        score += 0.2
    return round(score, 2), f"cov-zero: {score:.1f}"

_T: list[Task] = [
    Task(key="prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci", domain="prawdopodobienstwo",
             level=5,
             title="Prawdopodobieństwo: kowariancja 0 i mimo to zależność (V)",
             prompt=(
                 "Zmienna X ma rozkład symetryczny wokół zera, a Y = X². Student policzył "
                 "kowariancję i dostał 0, więc twierdzi, że X i Y są niezależne. Podaj "
                 "kontrprzykład liczbowy i wyjaśnij różnicę."
             ),
             max_tokens=900,
             evaluator=lambda t, _=(""): _cov_zero(t),
             solution=(
                 "Kowariancja zero mówi tylko, że między X i Y nie ma ZALEŻNOŚCI LINIOWEJ — nie "
                 "że nie ma żadnej. Kontrprzykład: X przyjmuje wartości −1, 0, 1 z "
                 "prawdopodobieństwem 1/3, a Y = X², czyli 1, 0, 1. Wtedy E[X] = 0, "
                 "E[Y] = 2/3, E[X·Y] = E[X³] = 0, więc KOWARIANCJA = E[XY] − E[X]E[Y] = 0. "
                 "A jednak zmienne są ze sobą ściśle związane: znając X, znasz Y dokładnie. "
                 "Niezależność byłaby prawdziwa tylko wtedy, gdyby P(Y = 1 | X = 1) = P(Y = 1), "
                 "a tu pierwsze wynosi 1, drugie 2/3. Różnica jest fundamentalna: NIEZALEŻNOŚĆ "
                 "oznacza, że rozkład jednej zmiennej nie zmienia się pod wpływem drugiej, "
                 "a zerowa kowariancja oznacza jedynie brak LINIOWEGO związku — zależność "
                 "NIELINIOWA (jak KWADRAT) jest z nią w pełni zgodna. Dlatego w praktyce zawsze "
                 "trzeba patrzeć na wykres rozrzutu, a nie tylko na macierz korelacji: pary "
                 "zmiennych z korelacją 0 mogą być całkowicie zdeterminowane. Wniosek do "
                 "zapamiętania: niezależność pociąga za sobą zerową kowariancję, ale NIE "
                 "odwrotnie."
             ),
             expect="Kowariancja 0 = brak związku liniowego. X ∈ {−1,0,1}, Y = X²: cov = 0, "
                    "a zależność pełna.")
]


def fill() -> None:
    register(_T)
