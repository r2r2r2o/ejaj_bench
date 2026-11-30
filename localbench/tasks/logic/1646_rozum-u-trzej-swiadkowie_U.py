# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-u-trzej-swiadkowie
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""rozum-u-trzej-swiadkowie — Rozumowanie: trzej świadkowie, jeden sprawca (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-u-trzej-swiadkowie", domain="rozumowanie",
             level=6,
             title="Rozumowanie: trzej świadkowie, jeden sprawca (U)",
             prompt=(
                 "Trzej świadkowie opisują sprawcę. A: „To był B albo C”. B: „To nie byłem ja”. "
                 "C: „To był A”. Wiadomo, że dokładnie JEDEN świadek kłamie, a sprawcą jest "
                 "jedna z tych trzech osób. Kto jest winny?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["nie da się rozstrzygn", "nie da sie rozstrzygn", "za mało danych", "za malo danych",
                  "niewystarczaj", "dwa przypadki", "dwóch przypadk", "dwoch przypadk"],
                 ["a i c", "a oraz c", "a albo c", "a lub c"],
                 ["b odpada", "b nie jest winny", "odrzucamy b", "b wyklucz", "kłamie dwóch",
                  "klamie dwoch", "dwóch kłamców", "dwoch klamcow"],
                 ["dwóch", "dwoch", "dwukrotn"],
                 ["przypadk", "podstawi", "sprawdź wszystkie", "sprawdz wszystkie", "wszystkich"],
             ]),
             solution=(
                 "Sprawdźmy każde założenie. Jeśli WINNY jest A: zdanie A („B albo C”) jest "
                 "FAŁSZYWE, zdanie B („nie ja”) PRAWDZIWE, zdanie C („to był A”) PRAWDZIWE — "
                 "kłamie dokładnie JEDEN, warunek spełniony. Jeśli winny jest B: A mówi prawdę, "
                 "B KŁAMIE, C kłamie — kłamie DWÓCH, odpada. Jeśli winny jest C: A mówi prawdę, "
                 "B mówi prawdę, C kłamie — kłamie jeden, warunek też spełniony! Mamy więc DWA "
                 "przypadki zgodne z warunkiem (A albo C), więc przy tych trzech zdaniach "
                 "odpowiedź nie jest jednoznaczna. To jest sedno zagadki: w większości wersji "
                 "zadań tego typu zapomina się o sprawdzeniu WSZYSTKICH podstawień i ogłasza "
                 "pierwsze, które „pasuje”. Poprawna odpowiedź brzmi więc: danych jest za mało, "
                 "żeby wskazać sprawcę jednoznacznie — A i C spełniają warunki, a różni je "
                 "dodatkowa informacja, której nie mamy: np. prawdomówność A wskazałaby C, "
                 "a jego kłamstwo wskazałoby A. Umiejętność powiedzenia „nie da się "
                 "rozstrzygnąć” jest tu ważniejsza niż szybkie wskazanie winnego."
             ),
             expect="Dwa przypadki zgodne z warunkiem (A i C) — dane nie wystarczają do "
                    "jednoznacznego wskazania; B odpada, bo kłamie dwóch.")
]


def fill() -> None:
    register(_T)
