# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-v-ponowienie-a-efekt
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
"""soap-v-ponowienie-a-efekt — SOAP: ponowienie po timeoucie wykonało operację dwa razy

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-v-ponowienie-a-efekt", domain="soap", level=5,
             tags=["statyczna"],
             title="SOAP: ponowienie po timeoucie wykonało operację dwa razy",
             prompt=(
                 "Wywołanie zakończyło się bez odpowiedzi; automatyczna kolejna próba utworzyła "
                 "nadmiarowy wpis. Wyjaśnij, jak zaprojektować wywołania i umowę, żeby ponawianie "
                 "było bezpieczne: co musi nieść żądanie i co musi zapisać strona usługi."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["timeout", "przekroczen", "brak odpowiedzi", "nie wiadomo", "strona wykonawcz"],
                 ["idempotentn", "idempotencj", "klucz", "identyfikator żądania", "identyfikator zadania"],
                 ["duplikat", "powtórzen", "powtorzen", "drugi rekord", "dwa razy"],
                 ["deduplikacj", "pamięt", "pamiet", "zapamięt", "zapamiet", "okno"],
             ]),
             solution=(
                 "Przekroczenie CZASU nie mówi, czy operacja się WYKONAŁA — to stan "
                 "nieokreślony. Bezpieczne ponowienie wymaga IDEMPOTENTNOŚCI: kontrakt przyjmuje "
                 "KLUCZ OPERACJI (identyfikator żądania), a strona wykonawcza go PAMIĘTA i przy "
                 "POWTÓRZENIU zwraca poprzedni wynik, nie wykonując pracy drugi raz. Wtedy "
                 "klient może ponawiać bez obawy o DUPLIKAT. Dodatkowo: retry tylko po stronie "
                 "operacji idempotentnych, backoff między próbami, ograniczona liczba prób i "
                 "logowanie klucza operacji. Trzecie wyjście, gdy kontraktu zmienić nie można: "
                 "przed ponowieniem zapytać o stan (odczyt po identyfikatorze nadanym przez "
                 "klienta). Zasada: każdą operację, którą można ponowić, projektuje się z "
                 "kluczem; te, których nie można, nie są ponawiane automatycznie."
             ),
             expect="""Timeout oznacza stan nieokreślony; klucz operacji i deduplikacja po stronie wykonawczej.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: duplikat, powtórzen, powtorzen, drugi rekord, dwa razy.""")
]


def fill() -> None:
    register(_T)
