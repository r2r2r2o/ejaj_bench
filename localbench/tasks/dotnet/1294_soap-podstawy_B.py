# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-podstawy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""soap-podstawy — SOAP: koperta i różnice wobec REST (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-podstawy", domain="soap", kind="text", level=1,
             tags=["statyczna"],
             title="SOAP: koperta i różnice wobec REST (banalne)",
             prompt=("Z czego składa się komunikat SOAP i czym różni się od REST? "
                     "Wymień elementy koperty i powiedz, jaki protokół transportowy jest typowy."),
             max_tokens=450,
             evaluator=must_have([
                 [["envelope", "koperta"]],
                 [["header", "naglow"]],
                 [["body", "cial"]],
                 [["xml"]],
                 [["http", "https", "smtp"]],
             ]),
             expect="Koperta SOAP = Envelope (Header opcjonalny + Body, ewentualnie Fault). "
                    "Wiadomość jest w XML, zwykle transportowana po HTTP/HTTPS, z WSDL opisującym "
                    "kontrakt. REST to styl oparty na zasobach i metodach HTTP, a SOAP to protokół "
                    "z własną kopertą i kontraktem.",
             solution="SOAP to protokół: Envelope, opcjonalny Header, Body (i Fault w razie błędu), "
                      "wszystko w XML, zwykle po HTTP/HTTPS (bywa SMTP). Kontrakt opisuje WSDL. "
                      "REST to styl architektoniczny na zasobach i metodach HTTP, bez koperty.")
]


def fill() -> None:
    register(_T)
