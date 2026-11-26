"""mvvm-v-komunikacja-okien — MVVM: model widoku otwiera okno i nie da się go przetestować

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-v-komunikacja-okien", domain="mvvm", difficulty=4,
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
             expect="Model widoku nie może tworzyć widoku; zdarzenie lub abstrakcyjna usługa, widok reaguje i test podstawia atrapę.")
]


def fill() -> None:
    register(_T)
