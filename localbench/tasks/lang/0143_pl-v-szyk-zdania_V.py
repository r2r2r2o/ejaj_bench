# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-v-szyk-zdania
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-v-szyk-zdania — Polski: szyk a znaczenie (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-szyk-zdania", domain="polski", level=5, tags=["statyczna"],
             title="Polski: szyk a znaczenie (very hard)",
             prompt=(
                 "„Ala kocha Piotra” i „Piotra kocha Ala” znaczą coś innego? Wyjaśnij, jak szyk "
                 "wpływa na znaczenie w polszczyźnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["szyk", "kolejność", "kolejnosc", "ordering"],
                 ["przypadek", "końcówk", "koncowk", "fleksj", "odmian"],
                 ["temat", "rema", "nacisk", "akcent", "emfaz"],
                 ["na końcu", "na koncu", "koniec zdania", "wynika z"],
                 ["nie zmienia znaczenia", "to samo znaczenie", "znaczenie podstawowe", "sens ten sam"],
             ]),
             solution=(
                 "W polszczyźnie FUNKCJĘ zdania wyznacza PRZYPADEK (KOŃCÓWKA fleksyjna), a nie "
                 "kolejność — dlatego oba zdania znaczą to samo: Ala kocha Piotra. Różni je SZYK, "
                 "czyli nacisk: to, co stoi NA KOŃCU, jest REMATEM i niesie nową informację "
                 "(„Piotra kocha Ala” podkreśla, kogo kocha Ala… a właściwie kto kocha Piotra). "
                 "Szyk nie zmienia znaczenia podstawowego, ale przesuwa AKCENT i może zmieniać "
                 "odczytanie w kontekście."
             ),
             expect="""Znaczenie z przypadków, nie z szyku; szyk przesuwa remat i akcent.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przypadek, końcówk, koncowk, fleksj, odmian, na końcu, na koncu, koniec zdania, wynika z, nie zmienia znaczenia, to samo znaczenie, znaczenie podstawowe, sens ten sam.""")
]


def fill() -> None:
    register(_T)
