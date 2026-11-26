"""orm-h-tozsamosci-encji — ORM: dwa obiekty ten sam wiersz, porównanie fałszywe

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-h-tozsamosci-encji", domain="orm", difficulty=3,
             tags=["edge", "statyczna"],
             title="ORM: dwa obiekty ten sam wiersz, porównanie fałszywe",
             prompt=(
                 "Dwa konteksty zwracają obiekty reprezentujące ten sam wiersz, a porównanie "
                 "daje fałsz; w jednym kontekście porównanie działa. Wyjaśnij, dlaczego i jak "
                 "porównywać encje."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kontekst", "sesj", "scope", "zakres", "jednostka pracy", "mapa tożsamośc", "mapa tozsamosci"],
                 ["ta sama instancja", "jeden obiekt", "keš", "kesz", "cache", "bufor", "pamięc"],
                 ["klucz", "identyfikator", "id", "klucz główn", "klucz glown"],
                 ["równośc", "rownosc", "equals", "hashcode", "wartościow", "wartosciow", "referencj"],
             ]),
             solution=(
                 "W jednym KONTEKŚCIE ten sam wiersz jest TĄ SAMĄ INSTANCJĄ, bo warstwa trzyma "
                 "MAPĘ TOŻSAMOŚCI (bufor). Dwa konteksty to dwa niezależne bufory, więc powstają "
                 "DWA OBIEKTY jednego wiersza i porównanie REFERENCJI daje fałsz. Zasada: encje "
                 "porównywać po KLUCZU GŁÓWNYM — definiować RÓWNOŚĆ i SKRÓT na podstawie "
                 "identyfikatora, z ostrożnością wobec obiektów jeszcze niezapisanych (klucz "
                 "jeszcze nie nadany). Nie porównywać po wszystkich polach, bo jedno pole "
                 "zmienione w jednym kontekście daje fałsz mimo tej samej encji; i nie używać "
                 "referencji poza granicami kontekstu."
             ),
             expect="Mapa tożsamości działa w obrębie kontekstu; dwa konteksty dają dwa obiekty, porównywać po kluczu.")
]


def fill() -> None:
    register(_T)
