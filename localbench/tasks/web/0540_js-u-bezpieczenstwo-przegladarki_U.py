# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-u-bezpieczenstwo-przegladarki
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
"""js-u-bezpieczenstwo-przegladarki — JavaScript: dane wprowadzone przez użytkownika wykonują się w przeglądarce

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-u-bezpieczenstwo-przegladarki", domain="javascript", level=6,
             title="JavaScript: dane wprowadzone przez użytkownika wykonują się w przeglądarce",
             prompt=(
                 "Aplikacja wyświetla treści od użytkowników i potrafi wykonać wpisany kod. "
                 "Opisz warstwy obrony i wskaż miejsca, w których pozornie bezpieczne "
                 "rozwiązanie nadal przepuszcza wykonanie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["kodowan", "escapowan", "encj", "sanitiz", "oczyszczan", "oczyszczenie", "html"],
                 ["wstawian", "innerhtml", "wstrzykiwan", "wstrzyknien", "tekst", "textcontent", "treść"],
                 ["nagłów", "naglow", "polityk", "csp", "content security", "źródł", "zrodl", "nonce"],
                 ["ciasteczk", "cookie", "httponly", "flag", "sesj", "token"],
                 ["adres", "url", "przekierowan", "javascript:", "schemat", "walidacj"],
             ]),
             solution=(
                 "Obrona wielowarstwowa. (1) Kodowanie WYJŚCIA: dane użytkownika wstawiać jako "
                 "TEKST, nie jako HTML — element tekstowy zamiast wstawiania HTML; tam, gdzie "
                 "HTML jest konieczny, przechodzi przez SANITYZACJĘ z listą dozwolonych znaczników. "
                 "(2) Polityka bezpieczeństwa treści (CSP) w NAGŁÓWKACH: blokuje wykonywanie "
                 "kodu z nieznanych ŹRÓDEŁ i wstawionego inline, a NONCE pozwala na własne "
                 "skrypty. (3) Ciasteczka sesyjne z flagami HttpOnly (niedostępne dla skryptu), "
                 "Secure i ograniczeniem do ścieżki — inaczej kradzież sesji obchodzi całą "
                 "ochronę. (4) Walidacja ADRESÓW: schemat javascript: w linku albo w "
                 "PRZEKIEROWANIU wykonuje kod, więc dozwalać tylko znanych schematów i hostów. "
                 "Miejsca pozornie bezpieczne: sanityzacja liczona raz przy zapisie (a wyświetlana "
                 "wielokrotnie i w innym kontekście), szablony po stronie serwera, które "
                 "„escapują” tylko część znaków, oraz wstawianie do atrybutów, gdzie zwykłe "
                 "kodowanie tekstu nie wystarcza."
             ),
             expect="Kodowanie wyjścia i sanityzacja, CSP z nonce, HttpOnly, walidacja schematu URL; pułapki kontekstu.")
]


def fill() -> None:
    register(_T)
