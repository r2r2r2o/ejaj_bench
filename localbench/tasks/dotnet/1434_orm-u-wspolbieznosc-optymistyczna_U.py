"""orm-u-wspolbieznosc-optymistyczna — ORM: dwie sesje nadpisują sobie zmiany

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-u-wspolbieznosc-optymistyczna", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: dwie sesje nadpisują sobie zmiany",
             prompt=(
                 "Dwóch użytkowników edytuje ten sam rekord; zapis drugiego po cichu usuwa "
                 "zmiany pierwszego. Opisz mechanizm wykrywania takich kolizji i sposób "
                 "postępowania w aplikacji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "licznik", "znacznik", "stempel", "timestamp", "rowversion"],
                 ["konflikt", "kolizj", "równoczesn", "rownoczesn", "rozjech"],
                 ["wyjątek", "wyjatek", "błąd", "blad", "zgłoś", "zglos", "odrzuć", "odrzuc"],
                 ["nadpis", "ostatni", "wygra", "utrac", "zgub", "cich"],
                 ["scal", "połącz", "polacz", "porównaj", "porownaj", "pokaż różnice", "pokaz roznice", "odśwież", "odswiez"],
             ]),
             solution=(
                 "Potrzebny LICZNIK WERSJI (albo ZNACZNIK czasu) na encji, podnoszony przy "
                 "każdym zapisie. Warstwa dołącza go do warunku aktualizacji: jeśli wiersz zmienił "
                 "się od odczytu, aktualizacja dotknie zera rekordów i zostanie zgłoszony "
                 "WYJĄTEK KONFLIKTU. Bez tego obowiązuje „OSTATNI NADPISUJE” i zmiany pierwszego "
                 "użytkownika GINĄ po cichu. W aplikacji trzeba to obsłużyć: pokazać KOMUNIKAT, "
                 "ODŚWIEŻYĆ dane, pokazać RÓŻNICE i pozwolić SCALIĆ ręcznie — albo świadomie "
                 "wybrać politykę „ostatni wygrywa”, ale jako decyzję, nie przypadek. Warianty: "
                 "blokada pesymistyczna (rezerwacja rekordu) — prostsza w rozumieniu, gorsza przy "
                 "długich edycjach i braku cierpliwości użytkowników; przy operacjach bezstanowych "
                 "wystarczy warunek na oczekiwaną wartość pola."
             ),
             expect="Licznik wersji w warunku aktualizacji wykrywa konflikt; obsłużyć komunikatem, różnicami i scalaniem.")
]


def fill() -> None:
    register(_T)
