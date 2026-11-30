# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-v-praca-rownolegla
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
"""git-v-praca-rownolegla — Git: dwie gałęzie zmieniają ten sam plik

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.partial_review import partial_review

_T: list[Task] = [
    Task(key="git-v-praca-rownolegla", domain="git", level=5,
             title="Git: dwie gałęzie zmieniają ten sam plik",
             prompt=(
                 "Dwie osoby równolegle zmieniają ten sam plik i obie wypychają zmiany. Opisz, co "
                 "się stanie, jak rozwiązać sytuację i jak jej unikać."
             ),
             max_tokens=700,
             evaluator=partial_review(must_have([
                 ["odrzucon", "rejected", "non-fast-forward", "nie można wypchn"],
                 ["pobierz", "fetch", "pull", "zaktualiz"],
                 ["konflikt", "rozwiązan", "ręczn"],
                 ["przepis", "rebase", "force", "nadpis"],
                 ["małe commity", "częste", "małe zmian", "komunikacj"],
             ]), 'git_push'),
             solution=(
                 "Wynik zależy od gałęzi docelowej i historii. Gdy wypychają osobne gałęzie, "
                 "oba push mogą się udać: sam wspólny plik nie powoduje konfliktu przy push. "
                 "Jeśli niezależne commity rozchodzą się względem tej samej zdalnej gałęzi, "
                 "drugi push jest odrzucony jako non-fast-forward. Zrób fetch, następnie "
                 "merge lub rebase i rozwiąż ewentualny konflikt, po czym wypchnij ponownie. "
                 "Nie używaj force na wspólnej gałęzi bez uzgodnienia: może nadpisać cudzą "
                 "pracę. Pomagają komunikacja i częste małe zmiany; konflikt nie jest pewny "
                 "tylko dlatego, że zmieniono ten sam plik."
             ),
             expect="Osobne gałęzie mogą przyjąć oba push — przy osobnych zdalnych gałęziach oba push kończą się sukcesem. Dla rozbieżnych historii tej samej gałęzi możliwy jest non-fast-forward — trzeba pobrać (git fetch) i scalić albo przebasować (merge/rebase); ewentualny konflikt rozwiązuje się ręcznie. Częste, małe commity i komunikacja pomagają unikać konfliktów.")
]


def fill() -> None:
    register(_T)
