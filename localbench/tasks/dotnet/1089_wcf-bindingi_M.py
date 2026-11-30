# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-bindingi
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wcf-bindingi — WCF: wybór bindingu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wcf-bindingi", domain="wcf", level=3, tags=STATIC,
             title="WCF: wybór bindingu",
             prompt=("Czym różnią się `basicHttpBinding`, `wsHttpBinding` i `netTcpBinding`? "
                     "Kiedy wybrać który?"),
             max_tokens=1000,
             evaluator=must_have([["basichttpbinding"], ["wshttpbinding"], ["nettcpbinding"],
                                  ["http", "tcp"]]),
             expect="`basicHttpBinding` — zgodność z ASMX/WS-I Basic Profile, SOAP 1.1, brak "
                    "zaawansowanego bezpieczeństwa. `wsHttpBinding` — WS-*, niezawodność i "
                    "bezpieczeństwo, SOAP 1.2. `netTcpBinding` — binarny po TCP, najszybszy, "
                    "tylko w sieci wewnętrznej.")
]


def fill() -> None:
    register(_T)
