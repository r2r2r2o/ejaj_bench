"""js-u-bezpieczenstwo-przegladarki — JavaScript: dane wprowadzone przez użytkownika wykonują się w przeglądarce

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-u-bezpieczenstwo-przegladarki", domain="javascript", difficulty=5,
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
