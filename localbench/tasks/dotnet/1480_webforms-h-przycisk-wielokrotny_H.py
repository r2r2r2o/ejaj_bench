# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-h-przycisk-wielokrotny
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
"""webforms-h-przycisk-wielokrotny — WebForms: zamówienie zapisane dwa razy po podwójnym kliknięciu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-h-przycisk-wielokrotny", domain="webforms", level=4,
             tags=["edge", "statyczna"],
             title="WebForms: zamówienie zapisane dwa razy po podwójnym kliknięciu",
             prompt=(
                 "Użytkownik kliknął przycisk kilka razy w pośpiechu i w efekcie powstały trzy "
                 "identyczne rekordy. Wyjaśnij, jak do tego dochodzi w aplikacji webowej i jak "
                 "temu zapobiec, żeby zapis wykonał się tylko raz — także wtedy, gdy żądanie "
                 "dotrze ponownie po odświeżeniu strony."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["dwukrotn", "podwojn", "kilkukrotn", "wielokrotn", "dwa"],
                 ["postback", "przesłan", "przeslan", "zadań", "zadan"],
                 ["token", "klucz"],
                 ["serwer", "baz", "transakcj", "ograniczen", "sprawdzen", "zapisan"],
             ]),
             solution=(
                 "Przycisk wysyła ŻĄDANIE, a szybkie kliknięcie to DWA osobne PRZESŁANE żądania; "
                 "serwer przetwarza je niezależnie, bo nie wie, że dotyczą tej samej intencji. "
                 "Sama blokada w przeglądarce nie wystarcza — wyłączony przycisk można obejść, a "
                 "odświeżenie strony powtarza POSTBACK. Obrona po stronie SERWERA: TOKEN "
                 "JEDNORAZOWY/ KLUCZ operacji wysyłany ze formularzem i zapisywany, a przy "
                 "POWTÓRZENIU odrzucany; dodatkowo WARUNEK UNIKALNOŚCI w BAZIE i zapis w jednej "
                 "TRANSAKCJI. Wtedy DUPLIKAT nie powstaje niezależnie od tego, jak zachowa się "
                 "przeglądarka. Dobra praktyka: po udanym zapisie PRZEKIEROWAĆ na inny adres, żeby "
                 "odświeżenie nie powtarzało operacji."
             ),
             expect="Dwa kliknięcia to dwa żądania; token jednorazowy/klucz operacji plus unikalność w bazie i przekierowanie po zapisie.")
]


def fill() -> None:
    register(_T)
