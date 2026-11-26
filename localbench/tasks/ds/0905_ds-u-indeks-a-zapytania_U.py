"""ds-u-indeks-a-zapytania — Struktury: indeks bazy nie pomaga przy jednym z zapytań

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-indeks-a-zapytania", domain="struktury_danych", difficulty=5,
             title="Struktury: indeks bazy nie pomaga przy jednym z zapytań",
             prompt=(
                 "Część zapytań przyspieszyła po dodaniu indeksu, a jedno zrobiło się nawet "
                 "wolniejsze. Opisz, jak rodzaj struktury indeksu współpracuje z typem warunku i "
                 "sortowania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["drzewo b", "b-drzew", "b drzew", "zrównoważon", "zrownowazon", "b+"],
                 ["zakres", "przedzia", "większ", "wieksz", "mniejsz", "między", "miedzy", "sortowan"],
                 ["równośc", "rownosc", "równ", "rown", "punktow", "dokładn", "dokladn"],
                 ["kolejnośc", "kolejnosc", "kolumn", "złożon", "zlozon", "prefiks", "pierwsz"],
                 ["koszt", "zapis", "aktualizacj", "miejsca", "utrzyman", "nadmiar"],
             ]),
             solution=(
                 "Indeks to DRZEWO B (B-DRZEWO/B+), które trzyma klucze w porządku, więc obsługuje "
                 "warunki RÓWNOŚCI i ZAKRESU oraz dostarcza danych w KOLEJNOŚCI sortowania. "
                 "Struktura oparta na mieszaniu (hash) obsłuży tylko RÓWNOŚĆ — nie odpowie na "
                 "przedział i nie pomoże w sortowaniu. Dlatego zapytanie z warunkiem zakresowym "
                 "na kolumnie bez porządku (albo z indeksem mieszającym) nie korzysta z "
                 "przyspieszenia, a niekiedy jest wolniejsze, bo optymalizator wybiera gorszą "
                 "drogę. Drugi wymiar: indeks ZŁOŻONY jest zwykle najskuteczniejszy przy warunkach "
                 "na jego wiodących kolumnach, lecz brak warunku na pierwszej kolumnie nie "
                 "wyklucza użycia indeksu. Zależy to od silnika, wersji i planu; PostgreSQL 18 "
                 "może w odpowiednich przypadkach użyć skip scan. Cena: każdy "
                 "indeks zwiększa KOSZT ZAPISU i zużycie MIEJSCA, więc nadmiar indeksów spowalnia "
                 "aktualizacje — dobiera się je pod rzeczywiste wzorce zapytań, a nie „na wszelki "
                 "wypadek”."
             ),
             expect="Drzewo B dla równości i zakresu oraz kolejności; hash tylko równość; prefiks w indeksie złożonym; koszt zapisu.")
]


def fill() -> None:
    register(_T)
