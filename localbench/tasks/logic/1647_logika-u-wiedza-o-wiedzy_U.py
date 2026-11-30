# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-u-wiedza-o-wiedzy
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
"""logika-u-wiedza-o-wiedzy — Logika: kapelusze i wiedza o wiedzy (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logika-u-wiedza-o-wiedzy", domain="logika",
             level=6,
             title="Logika: kapelusze i wiedza o wiedzy (U)",
             prompt=(
                 "Trzej mędrcy mają kapelusze — wiadomo, że co najmniej jeden jest biały, a "
                 "każdy widzi kapelusze pozostałych, ale nie swój. Pytani po kolei, czy wiedzą, "
                 "jaki mają kolor, pierwszy mówi „nie wiem”, drugi mówi „nie wiem”, a trzeci "
                 "mówi „wiem”. Wyjaśnij, co dokładnie pozwoliło trzeciemu wywnioskować kolor."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["gdyby", "jeżeli", "jezeli", "założ"],
                 ["od razu", "natychmiast", "bez wahania", "od pierwsz"],
                 ["dwóch czerwonych", "dwoch czerwonych", "dwa czerwone", "oba czerwone", "dwa niebiałe", "dwa niebiale", "dwóch niebiałych", "dwoch niebialych"],
                 ["milczen", "cisz", "nie wiedzia", "jego odpowiedź", "jego odpowiedz"],
                 ["wiedza o wiedzy", "wspóln", "wspoln", "common knowledge", "każdy wie, że każdy",
                  "kazdy wie, ze kazdy"],
             ]),
             solution=(
                 "GDYBY pierwszy widział DWA NIEBIAŁE kapelusze, wiedziałby OD RAZU, "
                 "że sam ma biały. Jego odpowiedź „nie wiem” wyklucza taki układ. "
                 "Gdyby trzeci miał niebiały kapelusz, drugi wywnioskowałby z pierwszej "
                 "odpowiedzi, że jego własny jest biały. Skoro drugi NIE WIEDZIAŁ, "
                 "trzeci ma biały kapelusz. To wnioskowanie wykorzystuje WSPÓLNĄ wiedzę "
                 "i obserwowanie tego, co wiedzą pozostali."
             ),
             expect="Gdyby pierwszy widział dwa czerwone kapelusze, wiedziałby od razu, że sam ma biały. Jego odpowiedź (milczenie) wyklucza taki układ; wiedza o wiedzy prowadzi trzeciego do wniosku, że ma biały kapelusz.")
]


def fill() -> None:
    register(_T)
