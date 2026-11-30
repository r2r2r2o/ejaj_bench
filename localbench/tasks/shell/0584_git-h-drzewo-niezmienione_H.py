# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-h-drzewo-niezmienione
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""git-h-drzewo-niezmienione — Git: dwa commity o tej samej treści

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-h-drzewo-niezmienione", domain="git", level=4, tags=["edge", "statyczna"],
             title="Git: dwa commity o tej samej treści",
             prompt=(
                 "Dwa commity w historii mają identyczne drzewo plików, a mimo to są osobnymi "
                 "wpisami. Wyjaśnij, co je różni, i kiedy to się zdarza."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["rodzic", "parent", "poprzedni commit"],
                 ["metadan", "autor", "data", "wiadomość"],
                 ["hash", "skrót", "sha"],
                 ["amend", "rebase", "ponown", "pusty commit"],
             ]),
             solution=(
                 "Commit ustala tożsamość przez skrót z całej zawartości: DRZEWA plików, wskaźnika "
                 "na RODZICA i METADANYCH (autor, data, wiadomość). Ta sama treść plików, ale inny "
                 "rodzic albo inna data, daje inny HASH — stąd dwa osobne commity. Zdarza się to po "
                 "`amend` (nowa data, ten sam efekt plikowy), po `rebase` (nowy rodzic), przy "
                 "świadomym pustym commicie i przy ponownym zastosowaniu tego samego zestawu zmian "
                 "na innej podstawie."
             ),
             expect="""Różni rodzic i metadane; hash liczy całość, nie tylko drzewo.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: amend, rebase, ponown, pusty commit.""")
]


def fill() -> None:
    register(_T)
