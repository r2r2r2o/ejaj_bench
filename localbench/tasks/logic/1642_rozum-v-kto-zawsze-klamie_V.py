# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-v-kto-zawsze-klamie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""rozum-v-kto-zawsze-klamie — Rozumowanie: dwa plemiona i jedno pytanie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-v-kto-zawsze-klamie", domain="rozumowanie",
             level=5,
             title="Rozumowanie: dwa plemiona i jedno pytanie (V)",
             prompt=(
                 "Mieszkańcy wyspy dzielą się na tych, którzy zawsze mówią prawdę, i tych, "
                 "którzy zawsze kłamią. Spotykasz dwóch. Pierwszy mówi: „Oboje jesteśmy z "
                 "kłamiących”. Co można wywnioskować o każdym z nich?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["nie może", "niemożliw", "niemozliw", "sprzecznoś", "sprzecznos"],
                 ["kłamie", "klamie", "kłamc", "klamc", "kłamc"],
                 ["prawdę", "prawde", "prawdomówn", "prawdomown"],
                 ["drugi", "drugim", "jego towarzysz", "jego towarzysz", "towarzysz"],
                 ["pierwszy", "pierwszym", "mówiący", "mowiacy", "wypowiadaj"],
             ]),
             solution=(
                 "Zdanie „oboje jesteśmy KŁAMIĄCY” nie może być prawdziwe, więc PIERWSZY nie "
                 "jest prawdomówny: gdyby mówił PRAWDĘ, prawdą byłoby, że sam należy do "
                 "kłamców — SPRZECZNOŚĆ. Wynika stąd, że pierwszy KŁAMIE, czyli jego zdanie "
                 "jest fałszywe; fałszem jest, że obaj są kłamcami, więc przynajmniej jeden "
                 "jest prawdomówny — skoro pierwszy kłamie, drugi musi mówić PRAWDĘ. "
                 "Rezultat: pierwszy kłamie, drugi jest prawdomówny. Klucz do zagadki: "
                 "sprawdzaj, czy wypowiedź może być prawdziwa "
                 "PRZY ZAŁOŻENIU, że mówiący mówi prawdę — jeśli nie może, mówiący MUSI kłamać. "
                 "Ten jeden test rozwiązuje większość zadań tego typu, bez zgadywania."
             ),
             expect="Pierwszy kłamie (jego zdanie nie może być prawdziwe), więc drugi mówi "
                    "prawdę — przynajmniej jeden z nich nie jest kłamcą.")
]


def fill() -> None:
    register(_T)
