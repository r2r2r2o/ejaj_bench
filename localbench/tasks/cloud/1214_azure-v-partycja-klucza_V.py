"""azure-v-partycja-klucza — Azure: baza rozkłada ruch nierówno mimo wielu partycji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-v-partycja-klucza", domain="azure", difficulty=4,
             tags=["statyczna"],
             title="Azure: baza rozkłada ruch nierówno mimo wielu partycji",
             prompt=(
                 "Kolekcja ma dwadzieścia partycji, a mimo to jeden serwer dusi się pod "
                 "obciążeniem. Wyjaśnij, jak to możliwe, i jak dobrać klucz partycjonowania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["klucz", "partycj", "partition key", "wyróżnik", "wyroznik"],
                 ["rozproszen", "równomiern", "rownomiern", "hot", "gorąc", "gorac", "zgniatanie"],
                 ["zakres", "przedział", "przedzial", "range", "hash", "skrót", "skrot"],
                 ["wysoka", "duża", "duza", "liczność", "licznosc", "kardynaln", "wiele wartości"],
                 ["odczyt", "zapytan", "cross-partition", "wielu partycji", "kosztown"],
             ]),
             solution=(
                 "Partycje rozkładają dane po KLUCZU, a nie po liczbie żądań. Jeśli KLUCZ ma "
                 "mało wartości albo jedna wartość dominuje, cały ruch trafia do jednej partycji "
                 "— powstaje partycja GORĄCA i ZGNIATANIE na jednym serwerze. Klucz dobiera się "
                 "tak, żeby miał WYSOKĄ LICZNOŚĆ (kardynalność) i RÓWNOMIERNY rozkład, a "
                 "jednocześnie pozwalał kierować zapytania do JEDNEJ partycji zakresem. Cena "
                 "złego wyboru jest podwójna: dusi się zapis, a zapytania bez klucza stają się "
                 "ZAPYTANIAMI MIĘDZYPARTYCYJNYMI, czyli drogimi fan-outami."
             ),
             expect="Klucz o małej liczności daje partycję gorącą; wysoka kardynalność i zapytania jednopartycyjne.")
]


def fill() -> None:
    register(_T)
