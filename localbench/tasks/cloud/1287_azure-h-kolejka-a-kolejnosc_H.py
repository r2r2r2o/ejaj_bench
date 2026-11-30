# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-h-kolejka-a-kolejnosc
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
"""azure-h-kolejka-a-kolejnosc — Azure: kolejka nie gwarantuje kolejności (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='azure-h-kolejka-a-kolejnosc', domain='azure', level=4, tags=["edge", "statyczna"],
             title='Azure: kolejka nie gwarantuje kolejności (H)',
             prompt='Wiadomości wysłane do kolejki Storage Queue w kolejności 1, 2, 3 są przetwarzane w innej kolejności. Jak to możliwe i czego użyć, gdy kolejność jest wymagana?',
             max_tokens=900,
             evaluator=must_have([
                 ['best effort', 'nie gwarantuje kolejności', 'nie gwarantuje kolejnosci', 'widoczności'],
                 ['sesj', 'session'],
                 ['service bus', 'servicebus'],
                 ['duplikat', 'at-least-once', 'co najmniej raz', 'idempotent'],
             ]),
             solution='Storage Queue nie GWARANTUJE kolejności FIFO: komunikat staje się widoczny po czasie widoczności, a przy wielu konsumentach i ponowieniach kolejność przetwarzania może się zmienić (kolejka oferuje „best effort” ordering, a nie gwarancję). Do tego dostarczanie jest typu at-least-once, więc ten sam komunikat może przyjść DWA RAZY — dlatego konsument musi być IDEMPOTENTNY (klucz komunikatu, deduplikacja). Gdy kolejność jest wymagana, użyj Azure Service Bus z SESJAMI: komunikaty z tą samą SessionId są dostarczane po kolei i przetwarzane przez jednego konsumenta na raz. Warto pamiętać, że „kolejność” i „skala” są w konflikcie: gwarancja kolejności zawsze ogranicza równoległość, więc wybieraj ją świadomie tylko tam, gdzie ma znaczenie biznesowe.',
             expect='Storage Queue nie gwarantuje kolejności i dostarcza co najmniej raz — wymagana idempotencja. Do kolejności: Service Bus z sesjami (SessionId).')
]


def fill() -> None:
    register(_T)
