# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-u-synchronized-a-korutyny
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
"""kt-u-synchronized-a-korutyny — Kotlin: `synchronized` w korutynie blokuje wątek (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kt-u-synchronized-a-korutyny', domain='kotlin',
             level=6,
             tags=[],
             title='Kotlin: `synchronized` w korutynie blokuje wątek (U)',
             prompt='Funkcja suspendująca wykonuje operację wejścia/wyjścia pod blokadą i aplikacja przestaje odpowiadać. Dlaczego w korutynach to szczególnie groźne?',
             max_tokens=1100,
             evaluator=must_have([
                 ['blokuje wątek', 'blokuje watek', 'zablokuje wątek'],
                 ['mutex', 'withlock', 'zawiesza korutynę'],
                 ['wiele korutyn', 'obsługiwać wiele', 'stoją'],
                 ['zawęzić sekcję', 'zawezic sekcje', 'nie trzymać blokady', 'niweczy'],
             ]),
             solution='Blokada typu synchronized ZABLOKUJE WĄTEK, na którym korutyna jest uruchomiona — a wątek może obsługiwać wiele KORUTYN, więc wszystkie stoją. Gdy w sekcji krytycznej jest operacja WEJŚCIA/WYJŚCIA, blokada trwa długo i wątek nie może przejść do innych zadań, co niweczy cały sens korutyn. Poprawka: użyć MUTEX z biblioteki korutyn, która ZAWIESZA korutynę, a nie wątek, i nie trzymać blokady podczas operacji I/O (zawęzić sekcję do zmiany stanu). Zasada: w świecie korutyn blokowanie wątku jest błędem, nawet jeśli kod „wygląda” poprawnie.', expect="""Blokada typu synchronized ZABLOKUJE WĄTEK, na którym korutyna jest uruchomiona — a wątek może obsługiwać wiele KORUTYN, więc wszystkie stoją. Gdy w sekcji krytycznej jest operacja WEJŚCIA/WYJŚCIA, blokada trwa długo i wątek nie może przejść do innych zadań, co niweczy cały sens korutyn. Poprawka: użyć MUTEX z biblioteki korutyn, która ZAWIESZA korutynę, a nie wątek, i nie trzymać blokady podczas operacji I/O (zawęzić sekcję do zmiany stanu). Zasada: w świecie korutyn blokowanie wątku jest błędem, nawet jeśli kod „wygląda” poprawnie.""")
]


def fill() -> None:
    register(_T)
