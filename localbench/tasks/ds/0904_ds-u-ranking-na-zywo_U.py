"""ds-u-ranking-na-zywo — Struktury: ranking aktualizowany tysiące razy na sekundę

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-ranking-na-zywo", domain="struktury_danych", difficulty=5,
             title="Struktury: ranking aktualizowany tysiące razy na sekundę",
             prompt=(
                 "System gier ma pokazywać sto najlepszych wyników; wyniki napływają nieustannie, "
                 "a tabela musi być zawsze aktualna i tania w utrzymaniu. Opisz dobór struktur i "
                 "ich współpracę."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["kopiec", "stog", "kolejk", "priorytet", "drzew", "uporządkowan", "uporzadkowan"],
                 ["mieszaj", "hash", "słownik", "slownik", "mapa"],
                 ["zbiór", "zbior", "limit", "tysiąc", "najlepsz", "prog"],
                 ["aktualizacj", "zmian", "wstaw", "logarytmicz", "koszt"],
                 ["spójn", "spojn", "stron", "bufor", "odczyt", "widok", "okresow"],
             ]),
             solution=(
                 "MAPA przechowuje aktualny wynik każdego gracza; użyj też uporządkowanej "
                 "strukturze, np. zrównoważonym DRZEWIE według pary (wynik, identyfikator); "
                 "ustal jednoznaczną kolejność remisów. Przy zmianie wyniku usuń stary klucz "
                 "z drzewa, wstaw nowy i zmień mapę jako jedną operację, np. pod blokadą "
                 "lub w pojedynczym wątku. Dotyczy to również zmniejszenia wyniku: struktura "
                 "wszystkich graczy pozwala wtedy znaleźć nową osobę na setnym miejscu. "
                 "Pierwsze 100 najlepszych pozycji można odczytać z drzewa albo publikować WIDOK atomowo "
                 "wraz z każdą zatwierdzoną zmianą, tak by odczyt nie widział starej wersji. "
                 "Okresowe odświeżanie bufora bez synchronizacji daje nieaktualny ranking; "
                 "jest dopuszczalne tylko po uzgodnieniu opóźnienia. Aktualizacja drzewa "
                 "kosztuje O(log n), odczyt setki jest ograniczony rozmiarem wyniku; wymaga "
                 "to pamięci dla wszystkich graczy i synchronizacji aktualizacji i odczytów."
             ),
             expect="Uporządkowana struktura wyników i mapa graczy, atomowa aktualizacja i publikacja dokładnego widoku; ewentualne opóźnienie wyłącznie za zgodą.")
]


def fill() -> None:
    register(_T)
