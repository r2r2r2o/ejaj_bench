# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-u-przyrost-wierszy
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""csv-u-przyrost-wierszy — CSV: import dubluje wiersze przy każdym uruchomieniu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='csv-u-przyrost-wierszy', domain='csv',
             level=6,
             tags=[],
             title='CSV: import dubluje wiersze przy każdym uruchomieniu (U)',
             prompt='Proces importuje plik CSV co godzinę i po kilku dniach tabela ma wielokrotnie więcej wierszy niż plik. Jak wykryć duplikaty i jak zaprojektować import?',
             max_tokens=1100,
             evaluator=must_have([
                 ['klucz', 'identyfikator', 'business key'],
                 ['upsert', 'merge', 'aktualizuj', 'wstaw albo'],
                 ['duplikat', 'dubl', 'powtórz', 'powtorz'],
                 ['hash', 'suma kontrolna', 'znacznik', 'data modyfikacji', 'wersj'],
                 ['idempotent', 'powtórzone uruchomienie', 'powtorzone uruchomienie'],
                 ['ograniczeni', 'unique', 'klucz obcy', 'wymusić go'],
                 ['idempotent', 'powtórzone uruchomienie', 'powtorzone uruchomienie'],
                 ['ograniczeni', 'unique', 'klucz obcy', 'wymusić go'],
             ]),
             solution='Import wstawia (insert) bezwarunkowo, więc każde uruchomienie dokłada cały plik. Wykrycie duplikatów: porównać liczbę wierszy z liczbą unikalnych KLUCZY, a nie z liczbą rekordów. Projekt importu: (1) zdefiniować KLUCZ biznesowy (albo kilka kolumn) i wymusić go ograniczeniem w tabeli; (2) używać UPSERT/MERGE, który wstawia nowe i AKTUALIZUJE istniejące; (3) przy dużych plikach porównywać HASH albo DATĘ MODYFIKACJI, żeby przetwarzać tylko zmienione wiersze; (4) zapisywać znacznik ostatniego udanego importu. Dodatkowo: import powinien być idempotentny — powtórzone uruchomienie nie może zmienić wyniku.', expect="""Import wstawia (insert) bezwarunkowo, więc każde uruchomienie dokłada cały plik. Wykrycie duplikatów: porównać liczbę wierszy z liczbą unikalnych KLUCZY, a nie z liczbą rekordów. Projekt importu: (1) zdefiniować KLUCZ biznesowy (albo kilka kolumn) i wymusić go ograniczeniem w tabeli; (2) używać UPSERT/MERGE, który wstawia nowe i AKTUALIZUJE istniejące; (3) przy dużych plikach porównywać HASH albo DATĘ MODYFIKACJI, żeby przetwarzać tylko zmienione wiersze; (4) zapisywać znacznik ostatniego udanego importu. Dodatkowo: import powinien być idempotentny — powtórzone uruchomienie nie może zmienić wyniku.""")
]


def fill() -> None:
    register(_T)
