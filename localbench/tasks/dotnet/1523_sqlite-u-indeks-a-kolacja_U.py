# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-u-indeks-a-kolacja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""sqlite-u-indeks-a-kolacja — SQLite: indeks istnieje, a zapytanie go nie używa (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='sqlite-u-indeks-a-kolacja', domain='sqlite',
             level=6,
             tags=[],
             title='SQLite: indeks istnieje, a zapytanie go nie używa (U)',
             prompt='Kolumna ma indeks, a zapytanie z porównaniem tekstu nadal skanuje całą tabelę. Co sprawdzić i dlaczego indeks bywa pomijany?',
             max_tokens=1100,
             evaluator=must_have([
                 ['kolacj', 'collate', 'nocase'],
                 ['typ', 'afinit', 'affinity', 'tekst', 'text'],
                 ['plan', 'explain', 'zapytania'],
                 ['wielkoś', 'wielkosc', 'case', 'wielo'],
             ]),
             solution='Sprawdź kolację, typ i afinitet oraz wyrażenia na kolumnie: COLLATE NOCASE lub funkcja mogą wymagać odpowiednio zdefiniowanego indeksu. Obejrzyj EXPLAIN QUERY PLAN: SCAN oznacza pełne skanowanie, ale SCAN USING COVERING INDEX może skanować cały indeks; SEARCH oznacza ograniczenie odwiedzanego zakresu. Sprawdzaj USING INDEX oraz predykaty, nie wyciągaj wniosku o braku indeksu z samego SCAN. Plan zależy też od kosztów i selektywności, więc dopasowany indeks nie gwarantuje wyboru. Testuj wielkość liter i dopasowanie kolacji.', expect="""Sprawdź kolację, typ i afinitet oraz wyrażenia na kolumnie: COLLATE NOCASE lub funkcja mogą wymagać odpowiednio zdefiniowanego indeksu. Obejrzyj EXPLAIN QUERY PLAN: SCAN oznacza pełne skanowanie, ale SCAN USING COVERING INDEX może skanować cały indeks; SEARCH oznacza ograniczenie odwiedzanego zakresu. Sprawdzaj USING INDEX oraz predykaty, nie wyciągaj wniosku o braku indeksu z samego SCAN. Plan zależy też od kosztów i selektywności, więc dopasowany indeks nie gwarantuje wyboru. Testuj wielkość liter i dopasowanie kolacji.""")
]


def fill() -> None:
    register(_T)
