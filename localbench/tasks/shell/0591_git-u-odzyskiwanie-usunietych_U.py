# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-u-odzyskiwanie-usunietych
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
"""git-u-odzyskiwanie-usunietych — Git: praca zniknęła po operacji przepisującej historię

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-u-odzyskiwanie-usunietych", domain="git", level=6,
             title="Git: praca zniknęła po operacji przepisującej historię",
             prompt=(
                 "Po przeniesieniu na nową podstawę i czyszczeniu część gałęzi zniknęła. Opisz, "
                 "gdzie szukać i jak ocenić, czy praca jest jeszcze do uratowania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["reflog", "log referencji"],
                 ["osiągaln", "unreachable", "nieosiągal"],
                 ["gc", "prune", "garbage", "wyczyszcz"],
                 ["fsck", "dangling", "wisząc"],
                 ["sha", "skrót", "hash"],
                 ["checkout", "branch", "przywróć"],
             ]),
             solution=(
                 "Ratunek zaczyna się od REFLOG, który przez kilkadziesiąt dni trzyma każdy ruch "
                 "wskaźnika — także commity, które wypadły z gałęzi. Znajdujesz tam SKRÓT i "
                 "odtwarzasz gałąź (`checkout`/`branch`). Drugie miejsce to commity OSIĄGALNE "
                 "jeszcze przez inne referencje, a trzecie — obiekty NIEOsiągalne, które widać przez "
                 "`fsck` jako DANGLING. One jednak są usuwane przez `gc`/`prune` (domyślnie po "
                 "dwóch tygodniach), więc im szybciej działasz, tym większa szansa. Gdy obiekt "
                 "zniknął z reflog i został wyczyszczony, nie ma czego odzyskiwać."
             ),
             expect="""Reflog trzyma ruchy; potem fsck/dangling; gc może już wyczyścić.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: osiągaln, unreachable, nieosiągal, sha, skrót, hash, checkout, branch, przywróć.""")
]


def fill() -> None:
    register(_T)
