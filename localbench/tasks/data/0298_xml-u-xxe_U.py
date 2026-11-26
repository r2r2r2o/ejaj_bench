"""xml-u-xxe — XML: diagnoza podatności parsera (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-u-xxe", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: diagnoza podatności parsera (ultra hard)",
             prompt=(
                 "Zespół zgłasza: „aplikacja przyjmuje XML od użytkownika i po wgraniu "
                 "pewnego pliku w odpowiedzi pojawiła się zawartość pliku konfiguracyjnego "
                 "serwera”. Parser ma włączone DTD.\n"
                 "Zdiagnozuj: (a) jak nazywa się klasa ataku, (b) przez jaki element "
                 "dokumentu XML następuje wstrzyknięcie, (c) jakiej dyrektywy użyto, "
                 "(d) jaka jedna zmiana w konfiguracji parsera zamyka całą klasę, "
                 "(e) dlaczego to nie jest to samo, co atak na pamięć przez rekurencyjne "
                 "definicje."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["xxe", "external entit", "encj"],
                 ["doctype", "dtd"],
                 ["system", "file:", "z zewnątrz", "zewnętrzn", "zewnetrzn"],
                 ["disallow-doctype-decl", "resolve_entities=false", "resolve_entities = false",
                  "wyłącz dtd", "wylacz dtd", "zakaz dtd", "wyłączyć dtd"],
                 ["billion laughs", "ekspansj", "wybuch pamięci", "wybuch pamieci", "dos"],
                 ["nie da się", "nie mozna", "wyłączenie encji", "wylaczenie encji", "to samo lekarstwo"],
             ]),
             solution=(
                 '(a) XXE — XML External Entity. (b) Wstrzyknięcie idzie przez encję '
                 'zdefiniowaną w DTD wewnętrznym dokumentu (`<!ENTITY ... SYSTEM "...">`), '
                 'którą parser podstawia w treści. (c) Użyto dyrektywy SYSTEM wskazującej '
                 'na plik lokalny — parser wczytał go i wstawił do dokumentu. '
                 '(d) Jedna zmiana: wyłączenie przetwarzania DTD '
                 '(`disallow-doctype-decl = true` w Javie, `resolve_entities=False` w lxml) '
                 '— bez DTD nie ma definicji encji. (e) Rekurencyjne encje wewnętrzne '
                 '(billion laughs) to atak na pamięć (DoS), a XXE to wyciek danych; '
                 'oba znikają po wyłączeniu encji — nie da się ich rozróżnić po objawie '
                 '"aplikacja się zawiesiła", dlatego blokuje się całą klasę.'
             ),
             expect="XXE: encja SYSTEM w DTD wstawia plik do dokumentu; wyłączyć DTD.")
]


def fill() -> None:
    register(_T)
