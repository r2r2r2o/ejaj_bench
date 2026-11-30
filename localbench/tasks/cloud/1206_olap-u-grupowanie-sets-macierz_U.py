# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-u-grupowanie-sets-macierz
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""olap-u-grupowanie-sets-macierz — OLAP: macierz rok × region jednym zapytaniem (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-u-grupowanie-sets-macierz", domain="olap", level=6, tags=["statyczna"],
             title="OLAP: macierz rok × region jednym zapytaniem (ultra hard)",
             prompt=(
                 "Potrzebujesz macierzy: wiersze = region, kolumny = rok, plus wiersz i kolumna "
                 "„Razem”, oraz suma globalna. Zaproponuj rozwiązanie w SQL i omów koszt."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["grouping sets", "grouping sets", "rollup", "cube"],
                 ["case", "if(", "warunek", "pivot"],
                 ["sum(case", "sum(case when", "case when", "agregacj warunkow"],
                 ["razem", "total", "suma globaln", "grand total", "ogółem", "ogolem"],
                 ["null", "grouping(", "rozróżn", "rozrozn", "odróżni"],
                 ["skan", "koszt", "jeden przebieg", "jednym przejściu", "pełny", "pelny"],
             ]),
             solution=(
                 "Najprościej: `GROUP BY GROUPING SETS ((region, rok), (region), (rok), ())`, "
                 "a potem wartości rozłożyć na kolumny przez `SUM(CASE WHEN rok = ... THEN kwota END)` "
                 "(pivot warunkowy). Wiersz i kolumna „Razem” to właśnie dodatkowe zbiory grupowań, "
                 "a suma globalna to zestaw `()`. Trzeba odróżnić prawdziwy NULL od wiersza "
                 "podsumowania — służy do tego `GROUPING()`. Koszt: jeden skan tabeli (plus sortowanie/"
                 "hash), a nie cztery osobne zapytania."
             ),
             expect="""GROUPING SETS + SUM(CASE…) pivot + GROUPING(); jeden skan zamiast czterech.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: razem, total, suma globaln, grand total, ogółem, ogolem.""")
]


def fill() -> None:
    register(_T)
