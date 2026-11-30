# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-u-backpressure-strumien
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""grpc-u-backpressure-strumien — gRPC: strumień bez kontroli tempa (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.grpc_review import flow_eval

_T: list[Task] = [
    Task(key='grpc-u-backpressure-strumien', domain='grpc',
             level=6,
             tags=['statyczna'],
             title='gRPC: strumień bez kontroli tempa (U)',
             prompt='Serwer wysyła strumień danych szybciej, niż klient je przetwarza, i pamięć rośnie. Kto kontroluje tempo w gRPC i co trzeba zrobić po obu stronach?',
             max_tokens=1100,
             evaluator=flow_eval(),
             solution='W gRPC domyślnie działa transportowa kontrola przepływu: gdy klient przestaje odbierać, po wyczerpaniu okien nadawca musi czekać na gotowość zapisu. Serwer powinien respektować write/await i ograniczać liczbę komunikatów w locie oraz własne kolejki. Klient powinien przetwarzać dane na bieżąco i ograniczać bufory; własne potwierdzenia aplikacyjne są opcjonalne, gdy potrzebne jest potwierdzenie przetworzenia.', expect="""W gRPC domyślnie działa transportowa kontrola przepływu: gdy klient przestaje odbierać, po wyczerpaniu okien nadawca musi czekać na gotowość zapisu. Serwer powinien respektować write/await i ograniczać liczbę komunikatów w locie oraz własne kolejki. Klient powinien przetwarzać dane na bieżąco i ograniczać bufory; własne potwierdzenia aplikacyjne są opcjonalne, gdy potrzebne jest potwierdzenie przetworzenia.""")
]


def fill() -> None:
    register(_T)
