# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=zagadka-bocian
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""zagadka-bocian — Zagadka: bocian i szpak

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_bocian(text: str) -> tuple[float, str]:
    """Poprawnie: 0 razy. „Zmiana” dotyczy tylko szyku zdania — role się nie zmieniają."""
    body = (text or "").lower()
    if not body.strip():
        return 0.0, "pusta odpowiedź"
    m = re.search(r"(?:odpowiedź|odpowiedz|wynik)\s*:?\s*(\d+)", body)
    head = int(m.group(1)) if m else None
    if head is None:
        # brak jawnego formatu — szukamy samodzielnego zera
        head = 0 if re.search(r"\b0\b|\bzero\b|\bani razu\b|\bnigdy\b", body) else None
    reason = any(k in body for k in ("szyk", "kolejność", "kolejnosc", "te sama sytuacj", "tę samą sytuacj",
                                     "tej samej sytuacji", "podmiot", "role", "nie zmienia się kto",
                                     "nigdy nie był dziobany", "tylko forma", "strona zdania"))
    if head == 0 and reason:
        return 1.0, "poprawnie: 0 razy + uzasadnienie (zmiana tylko w szyku zdania)"
    if head == 0:
        return 0.7, "dobra liczba (0), brak uzasadnienia"
    if head in (3, 6, 9):
        return 0.0, f"błąd: {head} — policzono 'zmiany' jako dziobnięcia szpaka (rola się nie odwraca)"
    return 0.0, f"oczekiwano 0, jest {text.strip()[:80]!r}"

_T: list[Task] = [
    Task(
        key="zagadka-bocian", domain="logika", level=2, lang="pl", tags=["zagadka"],
        title="Zagadka: bocian i szpak",
        prompt=(
            "A było to tak:\n"
            "Bociana dziobał szpak,\n"
            "A potem była zmiana\n"
            "I szpak dziobał bociana.\n"
            "Były trzy takie zmiany.\n"
            "Ile razy był szpak dziobany?\n\n"
            "Odpowiedz w formacie `Odpowiedź: <liczba>` oraz krótko uzasadnij."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_bocian(text),
        expect=("0 razy — zmiana dotyczy tylko szyku zdania, nie ról: to szpak przez cały czas dziobał bociana, "
                "a bocian nigdy nie dziobał szpaka."),
        solution=(
            "Odpowiedź: 0 razy.\n"
            "Zmiana dotyczy wyłącznie szyku zdania, a nie tego, kto kogo dziobie: podmiotem przez cały czas jest "
            "szpak, a dopełnieniem bocian. Zdanie \"Bociana dziobał szpak\" i zdanie \"Szpak dziobał bociana\" "
            "opisują dokładnie tę samą sytuację. Niezależnie od liczby takich zmian to bocian jest dziobany, "
            "a szpak — nigdy."
        ),
    )
]


def fill() -> None:
    register(_T)
