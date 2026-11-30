# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-h-blokada-indeksu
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
"""git-h-blokada-indeksu — Git: plik blokady i przerwana operacja

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-h-blokada-indeksu", domain="git", level=4, tags=["edge", "statyczna"],
             title="Git: plik blokady i przerwana operacja",
             prompt=(
                 "Polecenie odmawia pracy komunikatem o istniejącym pliku blokady. Pokaż, jak "
                 "ustalić przyczynę i jak bezpiecznie wyjść z sytuacji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["index.lock", "lock"],
                 ["proces", "działa", "równoległ", "inna sesja"],
                 ["edytor", "merge", "rebase", "przerwan"],
                 ["stash", "nie usuwaj", "sprawdź status", "backup"],
             ]),
             solution=(
                 "Plik `index.lock` tworzy każda operacja, która zmienia indeks — jeśli proces się "
                 "przerwał (albo EDYTOR został otwarty w trakcie `rebase`/`merge`), blokada "
                 "zostaje. Najpierw sprawdź, czy nie działa RÓWNOLEGŁY proces lub INNA SESJA: "
                 "dwa gity naraz to najczęstsza przyczyna, a skasowanie blokady psuje indeks. "
                 "Dopiero gdy masz pewność, że nic nie pracuje, usuń plik. Zanim to zrobisz, "
                 "obejrzyjstan i zrób `stash`/kopię, bo przerwana operacja mogła zostawić "
                 "niedokończone zmiany — NIE usuwaj ich bez sprawdzenia."
             ),
             expect="index.lock po przerwanej operacji; sprawdzić procesy, stash przed usunięciem.")
]


def fill() -> None:
    register(_T)
