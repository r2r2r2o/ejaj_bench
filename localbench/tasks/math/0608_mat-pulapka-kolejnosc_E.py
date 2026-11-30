# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pulapka-kolejnosc
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""mat-pulapka-kolejnosc — Edge case: kolejność działań

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _ambiguous(text: str) -> tuple[float, str]:
    from localbench.static_eval import trafienie

    body = text or ""
    norm = lambda s: (s or "").lower()
    # „99”, „1996” itp. zawierały 9/1 i dawały punkty za nic — teraz cyfra MUSI stać
    # jako osobna liczba. Preferujemy format z zadania („Wynik: 9”), ale akceptujemy
    # też samodzielne „9” w zdaniu, bo uczeń może napisać „9, bo liczy się od lewej”.
    has9 = bool(re.search(r"wynik\D{0,6}(?<![\d.,])9(?![\d]|[.,]\d)", body.lower())) or trafienie("9", body, norm)
    has1 = bool(re.search(r"wynik\D{0,6}(?<![\d.,])1(?![\d]|[.,]\d)", body.lower())) or trafienie("1", body, norm)
    explains = any(k in body.lower() for k in ("od lewej", "kolejnoś", "kolejnos", "jedna całość", "jedna calosc", "niejednoznacz", "ambigu"))
    if has9 and explains:
        return 1.0, "9 + uzasadnienie (kolejność od lewej / niejednoznaczność zapisu)"
    if has9:
        return 0.7, "dobry wynik (9), brak uzasadnienia"
    if has1:
        # „1” to wynik PUŁAPKI (6÷(2·3)), nie odpowiedź: treść zadania prosi o dokładny
        # wynik, a standardowa kolejność działań daje 9. Wcześniej sama jedynka dostawała
        # 0,30, czyli bełkot „1" zbierał punkt w przebiegu negatywnym E2E.
        return 0.0, "wynik pułapki (1) — poprawna kolejność działań daje 9"
    return 0.0, f"oczekiwano 9, jest {body[:70]!r}"

_T: list[Task] = [
    Task(key="mat-pulapka-kolejnosc", domain="matematyka", level=2, lang="pl", tags=["edge"],
         title="Edge case: kolejność działań",
         prompt=("Oblicz dokładnie: 6 ÷ 2(1 + 2). Podaj wynik i wyjaśnij, dlaczego wynik bywa inny przy innym "
                 "zapisie. Format: `Wynik: <liczba>` + jedno zdanie."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _ambiguous(t),
         expect="Wynik: 9 — mnożenie i dzielenie wg kolejności od lewej: 6÷2·3 = 9. Wynik 1 pojawia się, gdy ktoś "
                "traktuje 2(1+2) jako jedną całość (zapis niejednoznaczny w notacji uproszczonej).")
]


def fill() -> None:
    register(_T)
