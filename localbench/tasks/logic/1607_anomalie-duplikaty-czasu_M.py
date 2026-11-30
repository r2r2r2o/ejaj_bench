# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anomalie-duplikaty-czasu
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""anomalie-duplikaty-czasu — Wykrywanie anomalii: powtórzone timestampy

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anomalie-duplikaty-czasu", domain="anomalie", level=3,
             title="Wykrywanie anomalii: powtórzone timestampy",
             prompt=("Logi: 10:00:01, 10:00:02, 10:00:03, 10:00:03, 10:00:04, 10:00:04, "
                     "10:00:04, 10:00:05. Policz powtarzające się znaczniki czasu i wyjaśnij, "
                     "czy potwierdzają powtórne dostarczenie tych samych zdarzeń. Jak to sprawdzić?"),
             max_tokens=350,
             evaluator=must_have([
                 ["trzy razy", "3 razy", "trzy wpis", "3 wpis"],
                 ["dwa razy", "2 razy", "dwa wpis", "2 wpis"],
                 ["nie dowodzi", "nie potwierdz", "nie oznacza", "nie świadcz", "nie swiadcz"],
                 ["identyfikator", "request_id", "id zdarzen", "klucz", "rozdzielczoś", "rozdzielczos"],
             ]),
             solution="10:00:03 występuje dwa razy, a 10:00:04 trzy razy: pięć wpisów w grupach powtórzonych czasów. Sam czas nie dowodzi duplikatów zdarzeń; różne identyfikatory mogą przypadać na tę samą sekundę. Sprawdź identyfikator zdarzenia i rozdzielczość zegara; przy rzeczywistych ponowieniach stosuj idempotencję i deduplikację po kluczu.",
             expect="10:00:03 dwa razy, 10:00:04 trzy razy. To nie dowodzi duplikatów zdarzeń; sprawdź ID i rozdzielczość czasu.")
]


def fill() -> None:
    register(_T)
