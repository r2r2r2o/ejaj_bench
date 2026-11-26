"""gcp-h-zapytanie-drogi — GCP: zapytanie o jeden rekord kosztuje jak skan całości

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-zapytanie-drogi", domain="gcp", difficulty=3,
             tags=["statyczna"],
             title="GCP: zapytanie o jeden rekord kosztuje jak skan całości",
             prompt=("Firestore Standard w GCP zawiera miliardy dokumentów. Zapytanie zwraca "
                     "jeden dokument, lecz rozlicza dużo odczytów wpisów indeksu. Od czego "
                     "zależy koszt i jak zbadać oraz ograniczyć liczbę odczytów?"),
             max_tokens=600,
             evaluator=must_have([
                 ["partii odczytanych wpis", "partie wpis", "index entries"],
                 ["plan", "query explain"],
                 ["indeks złożon", "indeks zlozon", "composite index"],
                 ["selektywn", "kolejność filtr", "kolejnosc filt", "zakres", "range"],
             ]),
             solution=("W Firestore Standard rozliczenie zależy od odczytów dokumentów i, "
                       "dla podlegających opłacie zapytań, partii odczytanych wpisów indeksu; "
                       "obowiązują wyjątki zależne od rodzaju i liczby pól zakresowych. Jeden "
                       "wynik nie gwarantuje małej liczby skanowanych wpisów. Sprawdź Query Explain "
                       "i metryki dokumentów oraz wpisów indeksu, a potem zmniejsz zakres skanu: "
                       "dobierz indeks złożony i kolejność pól zakresowych, zaczynając od bardziej "
                       "selektywnego, oraz sprawdź efekt i bieżący cennik. Brak wymaganego indeksu "
                       "w Standard zwykle skutkuje błędem, nie automatycznym skanem kolekcji. "
                       "Projekcja pól nie oznacza automatycznie mniejszej liczby rozliczanych odczytów."),
             expect="Firestore Standard: koszty dokumentów i kwalifikujących się wpisów indeksu, Query Explain, selektywność i odpowiedni indeks; istnieją wyjątki cennika.")
]


def fill() -> None:
    register(_T)
