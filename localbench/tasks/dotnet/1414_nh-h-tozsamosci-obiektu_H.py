"""nh-h-tozsamosci-obiektu — NHibernate: dwie zmienne wskazują ten sam wiersz, a obiekty są różne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-h-tozsamosci-obiektu", domain="nhibernate", difficulty=3,
             tags=["edge", "statyczna"],
             title="NHibernate: dwie zmienne wskazują ten sam wiersz, a obiekty są różne",
             prompt=(
                 "Dwa konteksty pobierają ten sam wiersz i zwracają różne instancje; porównanie "
                 "ich daje fałsz. Wyjaśnij, czym jest tożsamość encji w tej warstwie i jak je "
                 "porównywać."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sesj", "session", "zakres", "scope", "jednostka pracy", "unit of work"],
                 ["jeden obiekt", "ta sama instancja", "mapa tożsamośc", "mapa tozsamosci", "keš", "kesz", "cache"],
                 ["identyfikator", "klucz główn", "klucz glown", "id", "równośc", "rownosc"],
                 ["równośc", "rownosc", "equals", "hashcode", "wartościow", "wartosciow"],
             ]),
             solution=(
                 "Tożsamość obiektu gwarantuje KONTEKST (SESJA): w obrębie jednej sesji ten sam "
                 "wiersz jest TĄ SAMĄ INSTANCJĄ, bo warstwa trzyma MAPĘ TOŻSAMOŚCI. Dwie różne "
                 "sesje to dwa niezależne konteksty, więc powstaną DWA OBIEKTY reprezentujące "
                 "jeden wiersz — i domyślne porównanie referencji zwróci fałsz. Zasady: encje "
                 "porównywać po KLUCZU GŁÓWNYM, definiując RÓWNOŚĆ i SKRÓT na podstawie "
                 "identyfikatora (z ostrożnością dla obiektów jeszcze niezapisanych), a nie po "
                 "referencji ani po wszystkich polach. Kolejna konsekwencja: zakres sesji "
                 "wyznacza granice spójności — poza nim dane mogą się różnić."
             ),
             expect="Tożsamość ważna w obrębie sesji; dwie sesje dają dwa obiekty. Porównywać po kluczu głównym.")
]


def fill() -> None:
    register(_T)
