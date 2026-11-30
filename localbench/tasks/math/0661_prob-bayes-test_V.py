# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-bayes-test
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""prob-bayes-test — Prawdopodobieństwo: twierdzenie Bayesa

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _bayes(text: str) -> tuple[float, str]:
    """Posterior 0,0099/0,0594 = 16,666…%: wymaga procentu poprawnie
    zaokrąglonego do 0,1, tj. 16,7 (F0431). Dawny predykat `16\\d*`
    zaliczał 16,0%, 16% i 16,6%."""
    import re as _re

    from localbench.util import has_asserted_number, is_global_flip

    body = text or ""
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if is_global_flip(body):
        return 0.0, "odwrócona konkluzja"
    found = []
    for pat in (r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*%(?![\d%])",
                r"P\s*\(\s*chora\s*\|\s*\+\s*\)\s*=\s*(\d+(?:[.,]\d+)?)"):
        for m in _re.finditer(pat, body):
            try:
                found.append(float(m.group(1).replace(",", ".")))
            except ValueError:
                pass
    for val in found:
        if 16.65 <= val < 16.75 and has_asserted_number(body, val, 1e-9):
            return 1.0, f"trafiono {val:g}%"
    return 0.0, f"oczekiwano ≈16,7%, jest {body[:70]!r}"

_T: list[Task] = [
    Task(key="prob-bayes-test", domain="prawdopodobienstwo", level=5, lang="pl", title="Prawdopodobieństwo: twierdzenie Bayesa",
         prompt=("Choroba występuje u 1% populacji. Test ma czułość 99% i swoistość 95%. Jaka jest szansa, że "
                 "osoba z wynikiem dodatnim jest chora? Podaj wynik w procentach (zaokrąglij do 0,1). "
                 "Format: `P(chora|+) = <liczba>%`."),
         max_tokens=550,
         evaluator=lambda t, _=(""): _bayes(t),
         expect="≈16,7% — 0,0099 / (0,0099 + 0,0495). Fałszywe alarmy dominują przy niskiej chorobowości.")
]


def fill() -> None:
    register(_T)
