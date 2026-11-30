# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-u-kpi-nie-monotoniczne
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
"""dane-u-kpi-nie-monotoniczne — Dane: wskaźnik liczony na dwóch różnych mianownikach (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='dane-u-kpi-nie-monotoniczne', domain='dane',
             level=6,
             tags=[],
             title='Dane: wskaźnik liczony na dwóch różnych mianownikach (U)',
             prompt='Wskaźnik konwersji liczony jako „zamówienia / wejścia” spadł, choć liczba zamówień wzrosła. Jak to możliwe i jak sprawdzić, czy to prawdziwy spadek?',
             max_tokens=1100,
             evaluator=must_have([
                 ['mianownik', 'mianowniku', 'denominator'],
                 ['wejść', 'wejsc', 'wejścia', 'wejscia', 'ruch'],
                 ['kampanii', 'intencji zakupu', 'sprowadza dużo osób', 'sprowadza duzo osob'],
                 ['segment', 'kohort', 'rozbij', 'grupy', 'źródł', 'zrodl'],
             ]),
             solution='Wskaźnik to iloraz, więc spada, gdy MIANOWNIK rośnie proporcjonalnie szybciej niż licznik. Skoro liczba WEJŚĆ wzrosła mocniej niż zamówień, iloraz spada, mimo że wartości bezwzględne rosną. To nie błąd, tylko skutek zmiany ruchu — często po kampanii, która sprowadza dużo osób o niższej intencji zakupu. Sprawdzenie: rozbić wskaźnik na SEGMENTY albo KOHORTY (źródło ruchu, urządzenie, nowi vs powracający) i policzyć go w każdej grupie osobno. Jeśli w każdej grupie wskaźnik jest stabilny, a całość spadła, to efekt mieszania (Simpson) — zmienił się skład ruchu, nie skuteczność. Decyzja powinna opierać się na porównaniu grup, a nie na zagregowanej liczbie.', expect="""Wskaźnik to iloraz, więc spada, gdy MIANOWNIK rośnie proporcjonalnie szybciej niż licznik. Skoro liczba WEJŚĆ wzrosła mocniej niż zamówień, iloraz spada, mimo że wartości bezwzględne rosną. To nie błąd, tylko skutek zmiany ruchu — często po kampanii, która sprowadza dużo osób o niższej intencji zakupu. Sprawdzenie: rozbić wskaźnik na SEGMENTY albo KOHORTY (źródło ruchu, urządzenie, nowi vs powracający) i policzyć go w każdej grupie osobno. Jeśli w każdej grupie wskaźnik jest stabilny, a całość spadła, to efekt mieszania (Simpson) — zmienił się skład ruchu, nie skuteczność. Decyzja powinna opierać się na porównaniu grup, a nie na zagregowanej liczbie.""")
]


def fill() -> None:
    register(_T)
