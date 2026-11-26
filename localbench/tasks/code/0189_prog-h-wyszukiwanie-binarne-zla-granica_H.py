"""prog-h-wyszukiwanie-binarne-zla-granica — Programowanie: wyszukiwanie binarne gubi element (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-h-wyszukiwanie-binarne-zla-granica", domain="programowanie", difficulty=3,
             tags=["edge"],
             title="Programowanie: wyszukiwanie binarne gubi element (H)",
             prompt=(
                 "Wyszukiwanie binarne działa dla większości danych, ale dla pewnych tablic zwraca "
                 "„nie ma”, choć element jest. Kod: `while (lo < hi) { mid = (lo+hi)/2; if (a[mid] "
                 "< x) lo = mid; else hi = mid; }`. Wskaż błąd i podaj poprawną wersję."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["mid + 1", "mid+1", "lo = mid + 1", "lo = mid+1", "nie przesuwa", "stoi w miejscu", "zapętla", "zapetla"],
                 ["nieskończon", "nieskonczon", "pętla", "petla", "nie zbiega", "zacina"],
                 ["hi = mid + 1", "hi = mid+1", "hi = mid - 1", "hi = mid-1", "przedział", "przedzial"],
                 ["(lo + hi)", "lo + (hi - lo)", "przepełnien", "przepelnien", "przekroczen", "overflow"],
                 ["indeks", "zakres", "poza", "granic"],
             ]),
             solution=(
                 "Błąd: `lo = mid` przy `a[mid] < x` NIE PRZESUWA granicy, gdy `mid == lo` — "
                 "zakres się nie zmniejsza i pętla nie ZBIEGA (NIESKOŃCZONA pętla / ZACINA). "
                 "Poprawnie: `lo = mid + 1` i `hi = mid` (albo symetrycznie `hi = mid - 1` z "
                 "warunkiem `lo <= hi` i zwracaniem po równości), tak żeby każdy obrót zmniejszał "
                 "PRZEDZIAŁ o co najmniej jeden element. Druga pułapka: `mid = (lo + hi) / 2` "
                 "PRZEKRACZA zakres `int` przy dużych indeksach — bezpiecznie `lo + (hi - lo) / 2`. "
                 "Trzecia: granice INDEKSÓW muszą być połotwarte i spójne, inaczej wychodzi się "
                 "POZA ZAKRES przy `hi == n`. Zasada ogólna: pętla musi mieć miarę postępu."
             ),
             expect="lo = mid nie zmniejsza zakresu → nieskończona pętla; trzeba mid+1 / hi=mid; "
                    "przepełnienie (lo+hi)/2; spójne granice indeksów.")
]


def fill() -> None:
    register(_T)
