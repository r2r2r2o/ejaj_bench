# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-u-testowanie-modelu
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
"""mvvm-u-testowanie-modelu — MVVM: model widoku da się przetestować tylko przez interfejs

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-u-testowanie-modelu", domain="mvvm", level=6,
             tags=["statyczna"],
             title="MVVM: model widoku da się przetestować tylko przez interfejs",
             prompt=(
                 "Zespół chce testować logikę prezentacji bez uruchamiania interfejsu, ale "
                 "model widoku odwołuje się do nawigacji, okien dialogowych i czasu. Opisz, co "
                 "wydzielić i jak zorganizować testy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["abstrakcj", "interfejs", "kontrakt", "wydziel", "oddziel", "odizoluj"],
                 ["nawigacj", "okien", "dialog", "powiadomien", "czas", "zegar", "zależnośc", "zaleznos"],
                 ["wstrzykiwan", "wstrzykniec", "podstaw", "atrap", "mock", "podmian", "wstrzykn"],
                 ["stan", "wynik", "asercj", "sprawdź", "sprawdz", "zachowanie", "wyjści", "wyjsci"],
                 ["szybk", "bez interfejsu", "bez ekranu", "deterministyczn", "powtarzaln", "jednostkow"],
             ]),
             solution=(
                 "Wszystko, co dotyczy świata zewnętrznego, wychodzi za ABSTRAKCJĘ: NAWIGACJA, "
                 "okna DIALOGOWE, POWIADOMIENIA, dostęp do CZASU (ZEGAR) i usługi danych. Model "
                 "widoku dostaje te kontrakty WSTRZYKIWANE, więc test PODSTAWIA ATRAPY i steruje "
                 "nimi: czy nawigacja została wywołana, czy komunikat się pojawił, jaki jest "
                 "STAN po akcji. Testy stają się SZYBKIE, DETERMINISTYCZNE (bo czas jest "
                 "podstawiany) i nie wymagają EKRANU. Ważne, by nie testować szczegółów "
                 "implementacji (prywatnych kolekcji), a ZACHOWANIE obserwowalne z zewnątrz: stan "
                 "właściwości, dostępność akcji, WYJŚCIA do usług. Czasem trzeba też wydzielić "
                 "logikę do osobnego obiektu (usługa domenowa), bo model widoku zaczyna puchnąć —"
                 "granica: model widoku zajmuje się stanem ekranu, nie regułami biznesowymi."
             ),
             expect="""Abstrakcje nawigacji, dialogów i zegara wstrzykiwane; testy na atrapach sprawdzają stan i wyjścia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: szybk, bez interfejsu, bez ekranu, deterministyczn, powtarzaln, jednostkow.""")
]


def fill() -> None:
    register(_T)
