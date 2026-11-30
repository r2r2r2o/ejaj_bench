# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-v-ponowienia-burza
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
"""azure-v-ponowienia-burza — Azure: ponowienia zalewają usługę po chwilowym spadku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-v-ponowienia-burza", domain="azure", level=5,
             tags=["statyczna"],
             title="Azure: ponowienia zalewają usługę po chwilowym spadku",
             prompt=(
                 "Po kilkusekundowym spadku dostępności usługa w chmurze dostaje wielokrotnie "
                 "więcej żądań niż przed awarią i przewraca się ponownie. Wyjaśnij mechanizm "
                 "i podaj środki po stronie klienta oraz bramy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["ponowie", "retry", "prób", "prob", "powtórz", "powtorz"],
                 ["wykładnicz", "wykladnicz", "exponential", "backoff", "odsunięc", "losow", "jitter"],
                 ["równolegle", "zbieżn", "zbiezn", "wszystkie naraz", "thundering", "synchronicz"],
                 ["bezpieczeństwie", "limit", "ogranicz", "circuit", "bezpiecznik", "przepustowoś", "przepustowosc"],
                 ["kolejk", "bufor", "obciążeni", "obciazeni", "odciąż", "odciaz"],
             ]),
             solution=(
                 "To BURZA PONOWIEŃ: wszyscy klienci dostali błąd w tej samej chwili i wszyscy "
                 "POWTARZAJĄ żądanie RÓWNOLEGLE, więc obciążenie po awarii jest większe niż "
                 "przed nią — typowe zjawisko zbieżności (thundering herd). Środki po stronie "
                 "klienta: WYKŁADNICZY BACKOFF z LOSOWYM odchyleniem (jitter), ograniczona "
                 "liczba prób i LIMIT równoległości. Po stronie bramy: BEZPIECZNIK (circuit "
                 "breaker), który szybko odrzuca ruch w czasie awarii, oraz KOLEJKA/BUFOR "
                 "odciążający usługę i wyrównujący szczyt. Bez jittera nawet backoff nie "
                 "pomaga, bo klienci zsynchronizują się w kolejnych próbach."
             ),
             expect="""Burza ponowień; backoff z jitterem, limit równoległości, bezpiecznik i kolejka.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: równolegle, zbieżn, zbiezn, wszystkie naraz, thundering, synchronicz.""")
]


def fill() -> None:
    register(_T)
