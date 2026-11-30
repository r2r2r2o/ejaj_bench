# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-u-lock-a-await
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
"""prog-u-lock-a-await — Programowanie: blokada trzymana przez cały await (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prog-u-lock-a-await', domain='programowanie',
             level=6,
             tags=[],
             title='Programowanie: blokada trzymana przez cały await (U)',
             prompt='Usługa przetwarza żądania sekwencyjnie, choć działa w wielu wątkach. Blokada jest założona poprawnie, a mimo to drugie żądanie czeka, aż pierwsze skończy operację sieciową. Co przedłuża sekcję krytyczną i jak ją skrócić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['await', 'asynchroniczn', 'operacj sieciow', 'operacji sieciowej'],
                 ['w sekcji', 'wewnątrz', 'całej', 'trwa'],
                 ['zmniejsz', 'zawęzi', 'zawez', 'skróc', 'skroc', 'tylko odczyt'],
                 ['stan', 'kopi', 'odczytaj', 'zapisz wynik', 'poza blokad'],
             ]),
             solution='Sekcja krytyczna obejmuje cały AWAIT, czyli OPERACJĘ SIECIOWĄ, która trwa setki milisekund. Blokada jest trzymana przez cały ten czas, więc pozostałe wątki czekają — usługa staje się sekwencyjna, choć wygląda na równoległą. Naprawa: ZAWĘZIĆ sekcję krytyczną do samego ODCZYTU albo zapisu STANU, a operację sieciową wykonać POZA blokadą. Wzorzec: pod blokadą skopiuj potrzebny STAN i ustaw znacznik „w toku”, zwolnij blokadę, wykonaj żądanie, potem pod blokadą ZAPISZ WYNIK. Trzeba wtedy obsłużyć równoległe żądania o ten sam zasób (dedup po kluczu). Zasada: w sekcji krytycznej nie ma miejsca na oczekiwanie — ani na I/O, ani na inne blokady.', expect="""Sekcja krytyczna obejmuje cały AWAIT, czyli OPERACJĘ SIECIOWĄ, która trwa setki milisekund. Blokada jest trzymana przez cały ten czas, więc pozostałe wątki czekają — usługa staje się sekwencyjna, choć wygląda na równoległą. Naprawa: ZAWĘZIĆ sekcję krytyczną do samego ODCZYTU albo zapisu STANU, a operację sieciową wykonać POZA blokadą. Wzorzec: pod blokadą skopiuj potrzebny STAN i ustaw znacznik „w toku”, zwolnij blokadę, wykonaj żądanie, potem pod blokadą ZAPISZ WYNIK. Trzeba wtedy obsłużyć równoległe żądania o ten sam zasób (dedup po kluczu). Zasada: w sekcji krytycznej nie ma miejsca na oczekiwanie — ani na I/O, ani na inne blokady.""")
]


def fill() -> None:
    register(_T)
