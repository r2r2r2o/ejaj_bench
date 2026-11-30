# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-v-problem-details
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rest-v-problem-details — REST: jednolity format błędów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-v-problem-details", domain="rest", level=5,
             title="REST: jednolity format błędów",
             prompt=(
                 "Klient potrzebuje jednolitego formatu błędów z informacją, które pole jest złe. "
                 "Opisz strukturę odpowiedzi i dobór kodów."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["application/problem+json", "problem+json", "rfc 9457", "rfc 7807"],
                 ["type", "\"title\"", "detail", "instance"],
                 ["422", "unprocessable"],
                 ["errors", "lista błęd", "tablic"],
                 ["400", "bad request", "walidacj"],
             ]),
             solution=(
                 "Standardem jest `application/problem+json` z RFC 9457 (wcześniej 7807) i polami "
                 "`type` (URI klasy problemu), `title` (krótki opis), `detail` (szczegóły tej "
                 "instancji) oraz `instance` (identyfikator zdarzenia do korelacji w logach). Do "
                 "tego rozszerzenie `errors`: tablica obiektów z nazwą pola, kodem i komunikatem. "
                 "Kody: `400 Bad Request` dla błędu składni lub złego żądania, `422 Unprocessable "
                 "Content` dla danych składniowo poprawnych, ale odrzuconych przez WALIDACJĘ "
                 "biznesową. Ten sam kształt dla wszystkich błędów pozwala klientowi obsłużyć je "
                 "jednym kodem."
             ),
             expect="problem+json z type/title/detail/instance + errors; 400 vs 422.")
]


def fill() -> None:
    register(_T)
