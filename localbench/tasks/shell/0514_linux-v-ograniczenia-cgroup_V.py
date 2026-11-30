# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-v-ograniczenia-cgroup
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
"""linux-v-ograniczenia-cgroup — Linux: proces zjadający całą pamięć

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-v-ograniczenia-cgroup", domain="linux", level=5,
             title="Linux: proces zjadający całą pamięć",
             prompt=(
                 "Jeden proces potrafi doprowadzić maszynę do stanu, w którym system przestaje "
                 "odpowiadać. Opisz mechanizmy ograniczania i ich różnice."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["cgroup", "grupa kontroln"],
                 ["limit", "memory.max", "memory.limit"],
                 ["swap", "pamięć wymienn"],
                 ["oom", "killer", "zabij"],
                 ["rss", "rezydentn", "zużycie pamięci"],
             ]),
             solution=(
                 "Skuteczne ograniczenie daje CGROUP, nie limit procesu: `memory.max` w grupie "
                 "obejmuje wszystkie procesy w niej razem i blokuje wzrost po przekroczeniu progu. "
                 "Samo `ulimit` jest bezużyteczne dla pamięci, bo dotyczy adresowania, a nie "
                 "faktycznego zużycia. Trzeba też świadomie ustawić SWAP — dokładanie pamięci "
                 "wymiennej odsuwa w czasie awarię, ale potrafi zamrozić maszynę na minutach. Po "
                 "przekroczeniu limitu jądro uruchamia OOM KILLER i zabija proces w grupie, co "
                 "przynajmniej kończy się przewidywalnie. Diagnoza: śledzić RSS procesów w grupie."
             ),
             expect="""Cgroup memory.max, świadomy swap; OOM killer zabija w grupie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rss, rezydentn, zużycie pamięci.""")
]


def fill() -> None:
    register(_T)
