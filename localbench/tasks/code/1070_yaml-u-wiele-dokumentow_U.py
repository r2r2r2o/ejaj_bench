# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-u-wiele-dokumentow
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""yaml-u-wiele-dokumentow — YAML: kilka dokumentów w jednym pliku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='yaml-u-wiele-dokumentow', domain='yaml',
             level=6,
             tags=[],
             title='YAML: kilka dokumentów w jednym pliku (U)',
             prompt='Plik zawiera kilka dokumentów rozdzielonych linią trzech myślników, a narzędzie wczytuje tylko pierwszy. Jak to obsłużyć poprawnie i o czym pamiętać przy konfiguracji?',
             max_tokens=1100,
             evaluator=must_have([
                 ['trzy myślniki', 'trzy myslniki', 'separator'],
                 ['dokument', 'dokumenty'],
                 ['wszystkie dokumenty', 'wszystkich dokumentów', 'strumień', 'strumien'],
                 ['separator', 'wielu dokumentów', 'wielu dokumentow'],
             ]),
             solution='Trzy myślniki to separator DOKUMENTÓW — plik jest strumieniem wielu dokumentów, a standardowy odczyt jednym wywołaniem zwraca TYLKO pierwszy. Trzeba czytać w PĘTLI i zbierać WSZYSTKIE dokumenty, albo użyć funkcji, która robi to od razu. W KONFIGURACJI i manifestach (np. Kubernetes) to standard: jeden plik, wiele obiektów. Uwagi: komentarz na początku i karcz wielu dokumentów wpływa na to, gdzie postawić separator; a narzędzia bywają niekonsekwentne, więc warto sprawdzić, czy obsługują wszystkie dokumenty. Diagnostyka: policzyć separatory w pliku i porównać z liczbą wczytanych obiektów.', expect="""Trzy myślniki to separator DOKUMENTÓW — plik jest strumieniem wielu dokumentów, a standardowy odczyt jednym wywołaniem zwraca TYLKO pierwszy. Trzeba czytać w PĘTLI i zbierać WSZYSTKIE dokumenty, albo użyć funkcji, która robi to od razu. W KONFIGURACJI i manifestach (np. Kubernetes) to standard: jeden plik, wiele obiektów. Uwagi: komentarz na początku i karcz wielu dokumentów wpływa na to, gdzie postawić separator; a narzędzia bywają niekonsekwentne, więc warto sprawdzić, czy obsługują wszystkie dokumenty. Diagnostyka: policzyć separatory w pliku i porównać z liczbą wczytanych obiektów.""")
]


def fill() -> None:
    register(_T)
