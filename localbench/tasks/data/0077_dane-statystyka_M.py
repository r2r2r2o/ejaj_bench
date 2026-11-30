# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-statystyka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""dane-statystyka — Statystyka: odchylenie i interpretacja

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_sd_risk(text: str) -> tuple[float, str]:
    import re
    lines = (text or '').strip().splitlines()
    if lines and lines[0].strip().startswith('```'):
        lines = lines[1:]
        if lines and lines[-1].strip() == '```':
            lines = lines[:-1]
    first = lines[0] if lines else ''
    number = bool(re.fullmatch(r'\s*odchylenie\s*:\s*2[.,]8[12345]\s*', first, re.I))
    reasoning = ' '.join(lines[1:]).lower()
    team_b = bool(re.search(r'\b(?:zesp[oó]ł\s+)?b\b', reasoning))
    reason = any(x in reasoning for x in ('2 z 5', 'dwa z pięciu', 'dwa z pieciu', '2/5', '40%', '7 i 9', '7 oraz 9', 'dwóch przypad', 'dwoch przypad'))
    score = 0.5 * number + 0.5 * (team_b and reason)
    return score, f"odchylenie={number}, zespół B i uzasadnienie={team_b and reason}"

_T: list[Task] = [
    Task(
        key="dane-statystyka", domain="dane", level=3, lang="pl",
        title="Statystyka: odchylenie i interpretacja",
        prompt=(
            "Dwa zespoły mają czasy realizacji (w dniach):\n"
            "A: 5, 5, 5, 5, 5\nB: 1, 3, 5, 7, 9\n"
            "(1) Podaj odchylenie standardowe (populacyjne) dla B z dokładnością do 2 miejsc.\n"
            "(2) Termin wynosi 5 dni; przekroczenie oznacza czas większy niż 5 dni. "
            "Który zespół częściej przekroczył ten termin w podanych danych i dlaczego (jedno zdanie)?\n"
            "Format: pierwsza linia `Odchylenie: X.XX`, potem uzasadnienie."
        ),
        max_tokens=400,
        # prompt: „podaj odchylenie … potem uzasadnienie” — sama liczba nie wystarcza
        evaluator=lambda text, _r="": _eval_sd_risk(text),
        expect="Odchylenie: 2.83\nZespół B przekroczył termin w 2 z 5 przypadków, a A w żadnym.",
    )
]


def fill() -> None:
    register(_T)
