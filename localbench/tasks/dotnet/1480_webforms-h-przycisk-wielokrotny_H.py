"""webforms-h-przycisk-wielokrotny — WebForms: zamówienie zapisane dwa razy po podwójnym kliknięciu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-h-przycisk-wielokrotny", domain="webforms", difficulty=3,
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
