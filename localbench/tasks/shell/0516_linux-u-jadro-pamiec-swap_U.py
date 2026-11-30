# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-u-jadro-pamiec-swap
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
"""linux-u-jadro-pamiec-swap — Linux: maszyna zwalnia zamiast odpowiadać

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-u-jadro-pamiec-swap", domain="linux", level=6,
             title="Linux: maszyna zwalnia zamiast odpowiadać",
             prompt=(
                 "Maszyna ma dużo pamięci, ale przy pewnym obciążeniu wpada w stan, w którym wszystko "
                 "zwalnia i procesy czekają. Wyjaśnij mechanizm i sposoby złagodzenia."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["stronicowan", "paging", "wymian", "swap"],
                 ["prog", "swapiness", "swappiness"],
                 ["przydział", "numa", "strefa", "stref"],
                 ["nałożeni", "thrashing", "dławien", "przemielan"],
                 ["pamięć jądra", "slab", "cache", "odzyskiwan"],
                 ["przezroczyst", "transparent huge", "thp", "kompaktowan"],
             ]),
             solution=(
                 "To nie brak pamięci, a jej nadmierne rozdrobnienie i wymiana: procesy stale "
                 "stronicują, a jądro odzyskuje strony kosztem ciągłego PRZEMIELANIA (thrashing). "
                 "Parametr SWAPPINESS decyduje, jak chętnie jądro zrzuca strony do wymiany — zbyt "
                 "wysoki przy dużym obciążeniu daje efekt kuli śnieżnej. Drugi mechanizm to "
                 "PROGOWANIE stref: pamięć dzieli się na strefy i nawet przy wolnych bajtach w "
                 "jednej, inna może być wyczerpana. Trzeci: pamięć jądra (SLAB) i pamięci podręczne, "
                 "które nie są odzyskiwane wystarczająco szybko. Czwarty: przezroczyste wielkie "
                 "strony (TRANSPARENT HUGE) powodują kompaktowanie, widoczne jako chwilowe "
                 "zamrożenie. Łagodzenie: niższy swappiness, limity w cgroup, wyłączenie THP."
             ),
             expect="Stronicowanie/thrashing, swappiness, strefy, slab, THP.")
]


def fill() -> None:
    register(_T)
