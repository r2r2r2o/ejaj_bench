# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-h-obsluga-duzych-plikow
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
"""git-h-obsluga-duzych-plikow — Git: duże pliki binarne w repozytorium

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="git-h-obsluga-duzych-plikow", domain="git", level=4, tags=["edge", "statyczna"],
             title="Git: duże pliki binarne w repozytorium",
             prompt=(
                 "Repozytorium puchnie po każdym commicie z plikami binarnymi. Wyjaśnij, dlaczego "
                 "same commity tego nie rozwiązują, i co zrobić."
             ),
             max_tokens=650,
             evaluator=reject_specific_claim(must_have([
                 ["każd", "nowa wersja", "cały plik", "całkowicie"],
                 ["histori", "nie znika", "zostaje w historii"],
                 ["lfs", "large file storage"],
                 ["filter-repo", "bfg", "przepisz historię", "przepisanie"],
                 ["force", "wymus", "wszyscy klon"],
             ]), [r"binar\w*[^.!?\n]{0,35}nie potrafi[^.!?\n]{0,40}delt"]),
             solution=(
                 "Git zachowuje w historii KAŻDĄ różną wersję pliku jako obiekt. Pliki binarne "
                 "mogą być pakowane deltami, lecz zmienione lub już skompresowane dane często "
                 "nie dają dobrych delt, więc repozytorium może rosnąć. Skasowanie pliku w "
                 "kolejnym commicie nic nie daje, bo "
                 "stara zawartość ZOSTAJE W HISTORII. Rozwiązanie: LFS dla nowych plików, a dla "
                 "istniejących przepisanie historii (`filter-repo` albo BFG), co wymaga "
                 "WYMUSZONEGO wypchnięcia i przegenerowania klonów u wszystkich."
             ),
             expect="Każda wersja w historii; LFS + filter-repo i force push.")
]


def fill() -> None:
    register(_T)
