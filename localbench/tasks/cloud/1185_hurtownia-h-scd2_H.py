# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-h-scd2
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""hurtownia-h-scd2 — Hurtownia: SCD typ 2 (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-h-scd2", domain="hurtownia", level=4, tags=["edge", "statyczna"],
             title="Hurtownia: SCD typ 2 (hard)",
             prompt=(
                 "Klient zmienił adres. W hurtowni chcesz zachować HISTORIĘ przypisań "
                 "klienta do adresu, żeby raporty za poprzednie lata pokazywały stary adres.\n"
                 "Opisz kolumny, które trzeba dodać do wymiaru, i jak oznaczyć aktualny wiersz."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["valid_from", "data od", "obowiązuje od", "obowiazuje od", "ważny od"],
                 ["valid_to", "data do", "obowiązuje do", "obowiazuje do", "ważny do"],
                 ["aktualn", "current", "bieżąc", "biezac", "null", "flag"],
                 ["klucz", "key", "surrogate", "naturaln"],
             ]),
             solution=(
                 'To SCD typ 2: do wymiaru dodajesz `valid_from` i `valid_to` (zakres '
                 'obowiązywania wiersza) oraz flagę `is_current` (albo `valid_to = NULL`). '
                 'Zmiana adresu zamyka stary wiersz (valid_to = dziś, is_current = 0) '
                 'i wstawia nowy. Klucz biznesowy (naturalny) się powtarza, więc wymiar '
                 'potrzebuje klucza technicznego (surrogate key) — inaczej fakt nie wskaże, '
                 'której wersji dotyczy.'
             ),
             expect="valid_from/valid_to + flaga is_current; klucz techniczny zamiast naturalnego.")
]


def fill() -> None:
    register(_T)
