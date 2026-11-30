# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-submodule-vs-subtree
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""git-submodule-vs-subtree — Git: submoduł czy subtree

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-submodule-vs-subtree", domain="git", level=3, lang="pl", title="Git: submoduł czy subtree",
         prompt=("Porównaj `git submodule` i `git subtree`: po dwie zalety/wady oraz wskaż, który wybrać, gdy "
                 "zespół nie zna Gita (uzasadnij jednym zdaniem)."),
         max_tokens=800,
         evaluator=kw([("submodule wady", ["trzeba inicjali", "git submodule update", "wskaźnik", "wskaznik", "łatwo zapomnie", "latwo zapomnie", "osobn"]),
                       ("subtree zalety", ["skopiowan", "bez dodatkowej wiedzy", "zwykł", "zwykl", "jeden klon"]),
                       ("wybór", ["subtree", "submoduł", "submodul"])]),
         expect="Submoduł: tylko wskaźnik do commita, wymaga `git submodule update --init`, łatwo zapomnieć o "
                "aktualizacji; ale czysta historia i niezależne repo. Subtree: kod skopiowany do repo, zwykły "
                "clone wystarcza, ale historia się rozrasta i mergowanie jest trudniejsze. Dla zespołu bez "
                "doświadczenia — subtree.")
]


def fill() -> None:
    register(_T)
