# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-h-duplikat-a-klucz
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
"""hurtownia-h-duplikat-a-klucz — Hurtownia: klucz naturalny bez kolacji (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='hurtownia-h-duplikat-a-klucz', domain='hurtownia', level=4, tags=["edge", "statyczna"],
             title='Hurtownia: klucz naturalny bez kolacji (H)',
             prompt='Ładowanie faktów kończy się duplikatami po ponownym uruchomieniu, choć klucz tabeli faktów jest unikalny. Jak to możliwe?',
             max_tokens=900,
             evaluator=must_have([
                 ['technicz', 'surrogat', 'zastępcz', 'zastepcz'],
                 ['zdarzen', 'biznesow', 'naturaln', 'zamówien', 'zamowien'],
                 ['identyfikator', 'klucz', 'id '],
                 ['idempotent', 'merge', 'upsert', 'unique', 'unikalnoś', 'unikalnos'],
             ]),
             solution=('Unikalne techniczne ID faktu może być generowane od nowa przy każdym '
                       'uruchomieniu. Różne ID mogą oznaczać to samo zdarzenie biznesowe. '
                       'Zdefiniuj ziarno oraz stabilny klucz biznesowy zdarzenia, a następnie '
                       'wymuś unikalność na właściwym kluczu i idempotentny MERGE lub UPSERT. '
                       'Zmiany kluczy wymiarów są inną możliwą przyczyną, nie założeniem.'),
             expect='Techniczne ID nie gwarantuje unikalności zdarzenia; stabilny klucz biznesowy i idempotentne ładowanie.')
]


def fill() -> None:
    register(_T)
