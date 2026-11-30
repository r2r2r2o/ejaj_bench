# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-v-komunikacja-okien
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
"""mvvm-v-komunikacja-okien — MVVM: model widoku otwiera okno i nie da się go przetestować

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-v-komunikacja-okien", domain="mvvm", level=5,
             tags=["statyczna"],
             title="MVVM: model widoku otwiera okno i nie da się go przetestować",
             prompt=(
                 "Warstwa prezentacji tworzy okno bezpośrednio, przez co testy wymagają "
                 "uruchomionego ekranu. Wyjaśnij, na czym polega złamanie wzorca, i jak "
                 "zorganizować komunikację bez tej zależności."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["klasa widoku", "typ widoku", "warstwa widoku", "okno dialogow", "powiąż", "powiaz"],
                 ["jednostkow", "atrap", "mock", "podstaw", "bez interfejsu", "izolacj", "bez ekranu"],
                 ["usług", "serwis", "abstrakcj", "interfejs pośred", "interfejs posred", "kontrakt", "wstrzykiwan", "wstrzykniec"],
                 ["zdarzen", "powiadomien", "komunikat", "żądanie", "zadanie", "sygnał", "sygnal", "reakcja widoku"],
             ]),
             solution=(
                 "Model widoku, który tworzy WIDOK (albo odwołuje się do klasy okna), ma "
                 "BEZPOŚREDNIĄ ZALEŻNOŚĆ od interfejsu — nie da się go uruchomić w TEŚCIE "
                 "JEDNOSTKOWYM bez całego środowiska, a MOCK jest niemożliwy bez kompromisów. "
                 "Rozwiązanie: model widoku ogłasza ZDARZENIE albo woła ABSTRAKCYJNĄ USŁUGĘ "
                 "(interfejs/kontrakt), a warstwa widoku SUBKSKRYBUJE je i sama otwiera okno. "
                 "Model nie wie, że istnieje okno — wie tylko, że „ktoś powinien zareagować”. "
                 "Wtedy test podstawia ATRAPĘ usługi i sprawdza, CZY żądanie zostało zgłoszone. "
                 "Zasada ogólna: model widoku nie może znać typów z warstwy prezentacji; wszystko "
                 "co dotyczy okien, nawigacji i okien dialogowych wychodzi przez kontrakt "
                 "WSTRZYKIWANY z zewnątrz."
             ),
             expect="""Model widoku nie może tworzyć widoku; zdarzenie lub abstrakcyjna usługa, widok reaguje i test podstawia atrapę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: klasa widoku, typ widoku, warstwa widoku, okno dialogow, powiąż, powiaz.""")
]


def fill() -> None:
    register(_T)
