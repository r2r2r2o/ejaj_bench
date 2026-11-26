"""cs-u-kontrakt-nullable — C#: nullable reference types w granicach systemu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-u-kontrakt-nullable", domain="csharp", difficulty=5, tags=["statyczna"],
             title="C#: nullable reference types w granicach systemu (ultra hard)",
             prompt=(
                 "Włączono nullable reference types, ale ostrzeżenia znikają dopiero po "
                 "dodaniu `!` w kilkudziesięciu miejscach. Jak zrobić to porządnie?"
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["nie ufaj", "nie wierzymy", "walidacj", "waliduj", "sprawdź na granicy", "sprawdz na granicy"],
                 ["granic", "wejści", "wejsci", "deserializacj", "z zewnątrz", "api"],
                 ["warnings as errors", "traktuj ostrzeżenia", "traktuj ostrzezenia", "error", "build"],
                 ["ArgumentNullException", "ThrowIfNull", "ArgumentNull", "rzucaj", "wyjątek", "wyjatek"],
                 ["!", "null-forgiving", "wycisza", "tłumi", "tlumi", "ukrywa"],
                 ["NotnullWhen", "MaybeNull", "attribute", "atrybut", "adnotacj", "kontrakt"],
             ]),
             solution='`!` (null-forgiving) tylko WYCISZA ostrzeżenie, nie naprawia PROBLEMU — jeśli w tym miejscu naprawdę jest null, dostaniesz wyjątek w runtime. Porządnie: WALIDACJA na GRANICY systemu (deserializacja, API, wejście z zewnątrz), bo tam kompilator nic nie wie — użyć `ArgumentNullException.ThrowIfNull` albo `required`. W środku systemu nie ufaj `!`, tylko modeluj kontrakt: atrybuty `NotNullWhen`/`MaybeNull` opisują przypadki, których kompilator nie widzi. Do tego `Warnings as errors` w buildzie, żeby ostrzeżenia nie wróciły.',
             expect="Waliduj na granicy, nie używaj `!` do wyciszania, adnotacje i warnings-as-errors.")
]


def fill() -> None:
    register(_T)
