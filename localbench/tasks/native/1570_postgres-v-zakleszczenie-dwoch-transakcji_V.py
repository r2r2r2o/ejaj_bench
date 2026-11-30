# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-v-zakleszczenie-dwoch-transakcji
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""postgres-v-zakleszczenie-dwoch-transakcji — PostgreSQL: dwie transakcje blokują się nawzajem (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-v-zakleszczenie-dwoch-transakcji", domain="postgres", level=5,
             tags=["edge"],
             title="PostgreSQL: dwie transakcje blokują się nawzajem (V)",
             prompt=(
                 "Dwie transakcje aktualizują te same dwa wiersze, ale w odwrotnej kolejności. "
                 "PostgreSQL po chwili przerywa jedną z nich. Wyjaśnij przyczynę, jak baza "
                 "rozwiązuje sytuację, co powinna zrobić aplikacja i jak ograniczyć ryzyko jej powtórzenia."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zakleszcz", "deadlock", "cykl oczekiwa", "cykl czekania"],
                 ["deterministyczn", "stałej kolejności", "stalej kolejnosci", "identyczna kolejność", "identyczna kolejnosc", "rosnącym id", "ustalon kolejnoś"],
                 ["ofiar", "przerywa", "wycofu", "abort"],
                 ["ponowi", "ponow", "retry"],
             ]),
             solution=(
                 "To deadlock: A trzyma pierwszy wiersz i czeka na drugi, B odwrotnie, tworząc "
                 "cykl oczekiwania. PostgreSQL wykrywa cykl i przerywa jedną transakcję, "
                 "zwalniając jej blokady; nie da się zapewnić kontynuacji obu bez zwolnienia zasobu. "
                 "Aplikacja powinna ponowić całą wycofaną transakcję. Dla zapobiegania "
                 "należy stosować deterministyczną kolejność aktualizacji wierszy w każdej "
                 "transakcji oraz ograniczać czas trzymania blokad."
             ),
             expect="""Cykl oczekiwania; PostgreSQL przerywa ofiarę; aplikacja ponawia transakcję; stała kolejność aktualizacji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: deterministyczn, stałej kolejności, stalej kolejnosci, identyczna kolejność, identyczna kolejnosc, rosnącym id, ustalon kolejnoś, ponowi, ponow, retry.""")
]


def fill() -> None:
    register(_T)
