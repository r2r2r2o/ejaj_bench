# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-u-lock-file
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""nuget-u-lock-file — NuGet: przywracanie bierze inne wersje na serwerze (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nuget-u-lock-file', domain='nuget',
             level=6,
             tags=['statyczna'],
             title='NuGet: przywracanie bierze inne wersje na serwerze (U)',
             prompt='Lokalnie budowanie daje inne wersje pakietów niż na serwerze budowania, choć plik projektu się nie zmienił. Co sprawia, że przywracanie nie jest odtwarzalne?',
             max_tokens=1100,
             evaluator=must_have([
                 ['lock', 'pliku blokady', 'packages.lock.json'],
                 ['restore', 'przywrac'],
                 ['tranzytywn', 'pośredni', 'posredni', 'zależnoś', 'zaleznos'],
                 ['zmienn', 'zakres', 'widełk', 'widelk', 'gwiazdk'],
             ]),
             solution='Przywracanie może wybrać różne WERSJE zależności TRANZYTYWNYCH, bo zakresy wersji dopuszczają wieloznaczność, a w międzyczasie mogły pojawić się nowsze pakiety. Rozwiązanie: włączyć plik BLOKADY (packages.lock.json) i przywracać w trybie LOCKED — wtedy RESTORE musi użyć dokładnie zapisanych wersji i kończy się błędem, jeśli się nie da. Dodatkowo: unikać ZAKRESÓW i gwiazdek w wersjach zależności bezpośrednich, a podnosić wersje świadomie. Dzięki temu budowanie na serwerze jest odtwarzalne. Zasada: to, co nie jest zapisane w repozytorium, nie jest odtwarzalne — plik blokady jest częścią kodu.', expect="""Przywracanie może wybrać różne WERSJE zależności TRANZYTYWNYCH, bo zakresy wersji dopuszczają wieloznaczność, a w międzyczasie mogły pojawić się nowsze pakiety. Rozwiązanie: włączyć plik BLOKADY (packages.lock.json) i przywracać w trybie LOCKED — wtedy RESTORE musi użyć dokładnie zapisanych wersji i kończy się błędem, jeśli się nie da. Dodatkowo: unikać ZAKRESÓW i gwiazdek w wersjach zależności bezpośrednich, a podnosić wersje świadomie. Dzięki temu budowanie na serwerze jest odtwarzalne. Zasada: to, co nie jest zapisane w repozytorium, nie jest odtwarzalne — plik blokady jest częścią kodu.""")
]


def fill() -> None:
    register(_T)
