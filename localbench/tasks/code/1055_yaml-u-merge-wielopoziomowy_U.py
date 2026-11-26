"""yaml-u-merge-wielopoziomowy — YAML: merge key w kilku poziomach (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-u-merge-wielopoziomowy", domain="yaml", difficulty=5, tags=["statyczna"],
             title="YAML: merge key w kilku poziomach (ultra hard)",
             prompt=(
                 "Masz trzy definicje: bazową, środowiskową i produkcyjną, gdzie każda dziedziczy "
                 "z poprzedniej. Zaprojektuj to w YAML i omów, co wygrywa przy konflikcie."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["kotwic", "kotwice", "anchor", "&"],
                 ["alias", "*"],
                 ["merge", "<<", "merge key", "klucz merge"],
                 ["własn", "wlasn", "jawn", "explicit", "lokaln", "nadpisuje"],
                 ["kolejno", "kolejność", "kolejnosci", "pierwszy", "wcześniejsz", "wczesniejsz"],
                 ["płytk", "plytk", "shallow", "nie rekurencyj", "nie zagnieżdż", "tylko pierwszy poziom"],
             ]),
             solution=(
                 "Definiuje się KOTWICĘ (`&baza`) na poziomie bazowym, a kolejne poziomy łączą ją "
                 "przez MERGE KEY `<<: *baza` i dopisują własne klucze. Przy konflikcie wygrywa "
                 "wartość JAWNA zapisana w mapie, a nie ta z merge — własny klucz NADPISUJE "
                 "odziedziczony. Przy kilku `<<` (lista aliasów) znaczenie ma KOLEJNOŚĆ: "
                 "wcześniejszy alias ma priorytet nad późniejszym. Uwaga: merge jest PŁYTKI "
                 "(shallow) — nie scala rekurencyjnie zagnieżdżonych map, więc cała sekcja pod "
                 "kluczem jest podmieniana, a nie łączona."
             ),
             expect="Kotwica + << merge; jawny klucz wygrywa, wcześniejszy alias ma priorytet, merge płytki.")
]


def fill() -> None:
    register(_T)
