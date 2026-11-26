"""git-v-praca-rownolegla — Git: dwie gałęzie zmieniają ten sam plik

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.partial_review import partial_review

_T: list[Task] = [
    Task(key="git-v-praca-rownolegla", domain="git", difficulty=4,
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
             expect="Osobne gałęzie mogą przyjąć oba push; dla rozbieżnych historii tej samej gałęzi możliwy non-fast-forward, fetch i merge/rebase, ewentualny konflikt.")
]


def fill() -> None:
    register(_T)
