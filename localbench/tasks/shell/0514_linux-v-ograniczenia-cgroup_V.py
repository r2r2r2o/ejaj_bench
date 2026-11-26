"""linux-v-ograniczenia-cgroup — Linux: proces zjadający całą pamięć

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-v-ograniczenia-cgroup", domain="linux", difficulty=4,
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
             expect="Cgroup memory.max, świadomy swap; OOM killer zabija w grupie.")
]


def fill() -> None:
    register(_T)
