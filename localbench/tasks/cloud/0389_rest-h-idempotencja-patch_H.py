# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-h-idempotencja-patch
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
"""rest-h-idempotencja-patch — PATCH, PUT i klucz idempotencji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-h-idempotencja-patch", domain="rest", level=4, tags=["edge", "statyczna"],
             title="PATCH, PUT i klucz idempotencji",
             prompt=(
                 "Klient ponawia zapis po timeoucie: raz przez `PUT` z pełnym zasobem, raz przez "
                 "`POST` z nagłówkiem `Idempotency-Key`. Opisz efekt każdego ponowienia i wskaż, co "
                 "się stanie, jeśli serwer zgubi ślad pierwszego żądania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nadpis", "zastępuje", "ten sam stan"],
                 ["duplikat", "utworzy nowy zasób", "kolejny zasób"],
                 ["zapamiętan", "pamięta pierwsze", "rejestr", "cache odpowiedzi"],
                 ["409", "konflikt", "odrzuc"],
             ]),
             solution='PUT jest IDEMPOTENTNY: ponowienie z tym samym ciałem NADPISUJE zasób tym samym stanem, więc drugi raz nic nie zmienia. POST bez zabezpieczenia nie jest idempotentny — ponowienie utworzy NOWY ZASÓB, czyli DUPLIKAT, bo serwer nie wie, że to ten sam klient. Z nagłówkiem Idempotency-Key serwer ZAPAMIĘTUJE pierwsze żądanie w REJESTRZE i zwraca zapisaną odpowiedź, nie tworząc nic nowego. Jeśli ślad zginie (restart, brak trwałości), ochrona znika i duplikat powstaje; bezpieczniej dodatkowo odrzucić konflikt starego klucza kodem 409.',
             expect="""PUT nadpisuje, POST duplikuje; klucz idempotencji zapamiętany.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: duplikat, utworzy nowy zasób, kolejny zasób, 409, konflikt, odrzuc.""")
]


def fill() -> None:
    register(_T)
