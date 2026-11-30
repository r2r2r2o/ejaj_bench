# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-v-sqs-widocznosc
# verifier_kind=consistency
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
"""aws-v-sqs-widocznosc — AWS: komunikat wraca mimo przetworzenia (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='aws-v-sqs-widocznosc', domain='aws',
             level=5,
             tags=[],
             title='AWS: komunikat wraca mimo przetworzenia (V)',
             prompt='Kolejka SQS, konsument przetwarza komunikat dziesięć sekund, a zadanie trwa trzydzieści. Komunikat wraca i zostaje przetworzony dwa razy. Co odpowiada za powrót i jak to naprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['visibility', 'widocznoś', 'widocznos', 'niewidoczny'],
                 ['timeout', 'limit czasu', 'przekroczen', 'dłuższy niż', 'dluzszy niz'],
                 ['heartbeat', 'keepalive', 'przedłuż', 'przedluz', 'odśwież', 'odswiez'],
                 ['idempotent', 'dwa razy', 'powtórz', 'powtorz', 'duplikat'],
             ]),
             solution='Za powrót odpowiada VISIBILITY TIMEOUT: po odebraniu komunikat staje się NIEWIDOCZNY tylko na zadany czas (domyślnie 30 s), a jeśli konsument nie usunie go wcześniej, SQS uzna, że przetwarzanie się nie udało, i udostępni komunikat ponownie. Skoro zadanie trwa dłużej niż TEN LIMIT, komunikat wraca w trakcie pracy. Naprawa: wydłużyć timeout powyżej najdłuższego przetwarzania albo, przy nieprzewidywalnym czasie, PRZEDŁUŻAĆ go w trakcie pracy (heartbeat, ChangeMessageVisibility). Niezależnie od tego konsument musi być IDEMPOTENTNY, bo SQS gwarantuje co najmniej jedno dostarczenie — duplikat jest normalnym zdarzeniem, a nie awarią. Dodatkowo: martwa litera (DLQ) na komunikaty, które padają wielokrotnie.',
             expect='Za powrót odpowiada VISIBILITY TIMEOUT: po odebraniu komunikat staje się NIEWIDOCZNY tylko na zadany czas (domyślnie 30 s), a jeśli konsument nie usunie go wcześniej, SQS uzna, że przetwarzanie się nie udało, i udostępni komunikat ponownie.')
]


def fill() -> None:
    register(_T)
