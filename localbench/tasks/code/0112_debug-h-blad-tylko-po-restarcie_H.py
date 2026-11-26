"""debug-h-blad-tylko-po-restarcie — Debug: błąd tylko po restarcie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-h-blad-tylko-po-restarcie', domain='debug', difficulty=3, tags=["edge"],
             title='Debug: błąd tylko po restarcie (H)',
             prompt='Testy przechodzą, aplikacja działa, ale po pierwszym restarcie zgłasza błąd inicjalizacji. Co jest najbardziej prawdopodobną przyczyną i jak to znaleźć?',
             max_tokens=900,
             evaluator=must_have([
                 ['kolejności inicjalizacji', 'kolejnosci inicjalizacji', 'statyczne inicjalizatory'],
                 ['stan', 'wspoldzielon', 'współdzielon', 'cache', 'globaln'],
                 ['log', 'dziennik', 'sledz', 'śledź', 'trace'],
                 ['reprodukcj', 'odtworz', 'odtwórz', 'start od zera', 'zimny'],
             ]),
             solution='Skoro błąd występuje TYLKO po restarcie, a nie w testach, to najbardziej prawdopodobna przyczyna jest w KOLEJNOŚCI INICJALIZACJI albo w stanie, który w testach był już ustawiony: (1) zależność między komponentami — coś używa obiektu, zanim ten został utworzony (statyczne inicjalizatory, moduły ładowane w innej kolejności); (2) WSPÓŁDZIELONY STAN lub CACHE, który w ciepłym procesie już istniał, a na zimno jest pusty; (3) konfiguracja wczytywana leniwie — pierwszy test ją ustawił. Metoda: odtwórz ZIMNY START (nowy proces, czysty katalog, świeża baza) i włącz możliwie szczegółowe LOGOWANIE z czasem oraz identyfikatorem wątku; porównaj kolejność zdarzeń między przebiegiem ciepłym i zimnym. Warto też sprawdzić, czy testy nie dzielą stanu między sobą (kolejność wykonania zmienia wynik) — to ten sam błąd w innym miejscu.',
             expect='Błąd zależy od kolejności inicjalizacji albo od ciepłego stanu/cache, którego testy już nie tworzą. Odtwórz zimny start, porównaj logi kolejności, sprawdź dzielony stan między testami.')
]


def fill() -> None:
    register(_T)
