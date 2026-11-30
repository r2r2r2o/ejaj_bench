# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-u-while-read-podpowloka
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""bash-u-while-read-podpowloka — Bash: pętla czyta dane, a licznik zostaje zero (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bash-u-while-read-podpowloka', domain='bash',
             level=6,
             tags=[],
             title='Bash: pętla czyta dane, a licznik zostaje zero (U)',
             prompt='Skrypt czyta plik w pętli i zwiększa licznik, po pętli licznik wynosi zero, choć wiersze zostały przetworzone. Co jest przyczyną i jakie są dwa sposoby naprawy?',
             max_tokens=1100,
             evaluator=must_have([
                 ['podpowłok', 'podpowlok', 'subshell', 'rura', 'potok', '|'],
                 ['osobny proces', 'kopi', 'dziedzicz', 'nie wida'],
                 ['process substitution', 'przekierowan', 'redirekt'],
                 ['<', 'nie w potoku', 'bez rury', 'petla bez potoku', 'pętla bez potoku'],
             ]),
             solution='Gdy pętla jest po prawej stronie POTOKU (rury), bash uruchamia ją w PODPOWŁOCE — osobnym procesie, który dostaje KOPIĘ zmiennych, a zmiany nie wracają do procesu nadrzędnego. Stąd licznik w środku rośnie, a po zakończeniu widać zero. Dwa sposoby naprawy: (1) uniknąć potoku — przekierować plik na wejście pętli (`while read ...; do ...; done < plik`), wtedy pętla działa w bieżącej powłoce; (2) użyć PROCESS SUBSTITUTION (`done < <(polecenie)`), które również zostawia pętlę w bieżącej powłoce, a wynik polecenia podaje przez przekierowanie. Trzecia możliwość: policzyć wiersze po zakończeniu potoku, ale to zmienia logikę. Warto też pamiętać o `lastpipe` w bashu — opcja zmienia zachowanie, ale jest nieprzenośna.', expect="""Gdy pętla jest po prawej stronie POTOKU (rury), bash uruchamia ją w PODPOWŁOCE — osobnym procesie, który dostaje KOPIĘ zmiennych, a zmiany nie wracają do procesu nadrzędnego. Stąd licznik w środku rośnie, a po zakończeniu widać zero. Dwa sposoby naprawy: (1) uniknąć potoku — przekierować plik na wejście pętli (`while read ...; do ...; done < plik`), wtedy pętla działa w bieżącej powłoce; (2) użyć PROCESS SUBSTITUTION (`done < <(polecenie)`), które również zostawia pętlę w bieżącej powłoce, a wynik polecenia podaje przez przekierowanie. Trzecia możliwość: policzyć wiersze po zakończeniu potoku, ale to zmienia logikę. Warto też pamiętać o `lastpipe` w bashu — opcja zmienia zachowanie, ale jest nieprzenośna.""")
]


def fill() -> None:
    register(_T)
