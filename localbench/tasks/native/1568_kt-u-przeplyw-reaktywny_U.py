"""kt-u-przeplyw-reaktywny — Kotlin: strumień danych wysyła wartości po zamknięciu ekranu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-u-przeplyw-reaktywny", domain="kotlin", difficulty=5,
             title="Kotlin: strumień danych wysyła wartości po zamknięciu ekranu",
             prompt=(
                 "Ekran subskrybuje strumień danych i po jego zamknięciu dalej dostaje "
                 "wartości; w skrajnym przypadku proces trzyma zamknięty ekran w pamięci. "
                 "Opisz model cyklu życia strumienia i zasady bezpiecznego zbierania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zakres", "zasięg", "zasieg", "scope", "cykl życia", "cykl zycia", "anulowan"],
                 ["zbieranie", "collect", "subskrypcj", "obserwator", "nasłuchiwacz", "nasluchiwacz"],
                 ["pamięc", "pamiec", "wyciek", "trzyma referencj", "trzyma ekran", "przeciek"],
                 ["gorąc", "gorac", "hot", "zimn", "cold", "wielu odbiorc", "jednego odbiorc", "współdzielon"],
                 ["konfiguracj", "zmian", "odtworzen", "reaktywacj", "restart", "wznów", "wznow"],
             ]),
             solution=(
                 "Strumień ma cykl życia niezależny od ekranu, więc zbieranie musi być przywiązane "
                 "do ZAKRESU o właściwym CYKLU ŻYCIA (zakres widoku) i ANULOWANE przy jego "
                 "zamknięciu — inaczej SUBSKRYPCJA żyje dalej, dostarcza wartości do martwego "
                 "ekranu i TRZYMA jego referencję (WYCIEK). Drugie rozróżnienie: strumień ZIMNY "
                 "startuje od nowa dla każdego odbiorcy, a GORĄCY jest WSPÓŁDZIELONY i ma stan "
                 "niezależny od subskrybentów — przy gorącym trzeba świadomie zdecydować, czy "
                 "wznawiać obserwację i od którego miejsca. Trzecia rzecz: KONFIGURACJA zmienia "
                 "się przy ODTWORZENIU ekranu; zbieranie musi być odporne na wielokrotne "
                 "uruchomienie w tym samym zakresie albo używać trybu, który przeżywa taką "
                 "zmianę. Praktyka: zbierać w jednym miejscu cyklu życia, nie w konstruktorze i "
                 "nie w metodzie wywoływanej wielokrotnie; stan UI trzymać poza strumieniem."
             ),
             expect="Zbieranie w zakresie cyklu życia i anulowanie przy zamknięciu; gorący vs zimny, odtwarzanie konfiguracji.")
]


def fill() -> None:
    register(_T)
