"""mvvm-u-testowanie-modelu — MVVM: model widoku da się przetestować tylko przez interfejs

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-u-testowanie-modelu", domain="mvvm", difficulty=5,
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
             expect="Abstrakcje nawigacji, dialogów i zegara wstrzykiwane; testy na atrapach sprawdzają stan i wyjścia.")
]


def fill() -> None:
    register(_T)
