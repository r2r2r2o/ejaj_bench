# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-h-cache-control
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
"""rest-h-cache-control — REST: buforowanie odpowiedzi

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-h-cache-control", domain="rest", level=4, tags=["edge", "statyczna"],
             title="REST: buforowanie odpowiedzi",
             prompt=(
                 "Endpoint zwraca dane, które zmieniają się rzadko. Opisz nagłówki sterujące "
                 "buforowaniem i wskaż błąd, który powoduje serwowanie nieaktualnych danych."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["cache-control", "max-age"],
                 ["no-store", "no-cache", "private", "public"],
                 ["etag", "last-modified"],
                 ["304", "not modified", "nieaktualn", "przestarza"],
             ]),
             solution=(
                 "Podstawą jest `Cache-Control` z `max-age` (jak długo wolno trzymać odpowiedź) oraz "
                 "`public`/`private` (czy mogą buforować pośrednicy). Dane wrażliwe: `private, "
                 "no-store`. Drugi filar to walidatory `ETag` albo `Last-Modified`: klient pyta "
                 "warunkowo, a serwer odpowiada `304 Not Modified` bez ciała, gdy nic się nie "
                 "zmieniło. Typowy błąd to włączone `no-cache` przy założeniu, że wyłącza "
                 "buforowanie — ono tylko wymusza rewalidację, więc odpowiedź wciąż może być "
                 "przestarzała, jeśli serwer błędnie potwierdzi ważność."
             ),
             expect="Cache-Control max-age + ETag/304; no-cache znaczy rewaliduj.")
]


def fill() -> None:
    register(_T)
