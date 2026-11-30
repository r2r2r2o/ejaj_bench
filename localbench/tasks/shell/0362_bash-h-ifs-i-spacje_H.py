# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-h-ifs-i-spacje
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
"""bash-h-ifs-i-spacje — Bash: IFS a spacje w nazwach plików (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bash-h-ifs-i-spacje', domain='bash', level=4, tags=["edge"],
             title='Bash: IFS a spacje w nazwach plików (H)',
             prompt='Pętla for f in $(ls *.txt) gubi pliki z odstępami w nazwie. Dlaczego i jak to naprawić?',
             max_tokens=900,
             evaluator=must_have([
                 ['ifs', 'rozdziela', 'dzieli na słowa', 'word splitting'],
                 ['glob', 'globowanie', 'nie dzieli nazw', 'podstaw glob'],
                 ['print0', 'find -print0', 'null', ' -d'],
                 ['mapfile', 'readarray', 'while read', 'xargs -0'],
             ]),
             solution="PRZYCZYNA: wynik $(ls *.txt) jest najpierw dzielony na słowa według IFS (domyślnie spacja, tabulator, nowa linia), a potem każdy kawałek podlega globowaniu. Plik „moj plik.txt” staje się dwoma elementami „moj” i „plik.txt”, a żaden z nich nie istnieje — pętla dostaje śmieci. Naprawa najprostsza: nie używaj ls, podstaw GLOB bezpośrednio w „for f in *.txt” — powłoka robi globowanie, ale NIE dzieli nazw na słowa. Gdy lista pochodzi z find, użyj „find . -name '*.txt' -print0” i „while IFS= read -r -d '' f”, albo mapfile -d ''; dla xargs odpowiednikiem jest -0. Reguła: dane (nazwy) i sterowanie nie mogą iść przez ten sam strumień tekstowy bez separatora, którego nie ma w danych.",
             expect="IFS dzieli wynik $(ls) na słowa, więc nazwy ze spacją pękają. Naprawa: glob bezpośrednio w for, a z find — -print0 + read -d ''/mapfile.")
]


def fill() -> None:
    register(_T)
