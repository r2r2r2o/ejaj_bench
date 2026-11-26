"""mvvm-u-stan-wielu-ekranow — MVVM: ten sam stan na trzech ekranach rozjeżdża się

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-u-stan-wielu-ekranow", domain="mvvm", difficulty=5,
             tags=["statyczna"],
             title="MVVM: ten sam stan na trzech ekranach rozjeżdża się",
             prompt=(
                 "Trzy ekrany pokazują te same dane i po edycji na jednym pozostałe pokazują "
                 "stare wartości. Opisz model wspólnego stanu i wskaż, co jest trudne przy jego "
                 "utrzymaniu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wspóln", "wspoln", "jeden model", "jedno źródło", "jedno zrodlo", "centraln", "stan"],
                 ["powiadomien", "obserwowaln", "subskrypcj", "nasłuch", "nasluch", "zdarzen", "reaktywn"],
                 ["kopi", "duplikacj", "przepisan", "własn kopia", "wlasn kopia", "niezależn", "niezalezn"],
                 ["cykl", "zakres", "zasięg", "zasieg", "czas życia", "czas zycia", "zwolnien", "odpinan", "wyciek"],
                 ["zapis", "walidacj", "spójn", "spojn", "transakcj", "konflikt", "kolejnośc", "kolejnosc"],
             ]),
             solution=(
                 "Potrzebny JEDEN wspólny model stanu, do którego wszystkie ekrany się "
                 "PRZYWIĄZUJĄ i który POWIADAMIA o zmianach — zamiast trzech KOPII danych "
                 "przepisywanych między ekranami. Trudności: (1) CZAS ŻYCIA — stan musi żyć "
                 "dłużej niż ekran, ale nie wiecznie; bez kontroli powstają WYCIEKI, bo ekrany "
                 "zostają w pamięci przez nieodpięte SUBSKRYPCJE; (2) SPÓJNOŚĆ ZAPISU — edycja "
                 "na jednym ekranie musi przejść WALIDACJĘ i trafić do źródła w jednym kroku, "
                 "inaczej pozostałe pokażą wersję pośrednią; (3) KOLEJNOŚĆ — dwa ekrany mogą "
                 "zmienić to samo pole niemal równocześnie, więc potrzebna reguła rozstrzygania "
                 "(ostatni wygrywa, blokada pola, wersja); (4) wielokrotne ODPINANIE i "
                 "PODPINANIE przy nawigacji musi być idempotentne. Zasada: stan ma jedno miejsce "
                 "prawdy, ekrany tylko go pokazują i zgłaszają intencje, a każdy widok dba o "
                 "odpięcie w swoim cyklu życia."
             ),
             expect="Jeden wspólny model z powiadomieniami; problemy z czasem życia, spójnością zapisu i kolejnością zmian.")
]


def fill() -> None:
    register(_T)
