"""ds-h-hash-przebudowa — Struktury: tablica mieszająca gubi wpisy po zapełnieniu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-h-hash-przebudowa", domain="struktury_danych", difficulty=3,
             tags=["edge", "statyczna"],
             title="Struktury: tablica mieszająca gubi wpisy po zapełnieniu",
             prompt=(
                 "Wyszukiwanie działa, dopóki elementów jest mało; po pewnym czasie część z nich "
                 "przestaje być znajdowana, choć nigdy nie zostały usunięte. Wyjaśnij przyczynę i "
                 "podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["współczynnik", "wspolczynnik", "obciążen", "obciazen", "zapełnien", "zapelnien", "load"],
                 ["przebudow", "rehash", "powiększ", "powieksz", "rozmiar", "dwukrotn"],
                 ["pozycj", "indeks", "miejsc", "kubełk", "kubelk", "numer"],
                 ["klucz", "funkcj", "mieszaj", "wyliczan", "wyliczenie", "przelicz"],
             ]),
             solution=(
                 "Po przekroczeniu założonego WSPÓŁCZYNNIKA OBCIĄŻENIA (zapełnienia) kolizje "
                 "przestają być rzadkie i wyszukiwanie zaczyna trafiać w cudze miejsca. Jeśli "
                 "implementacja powiększa rozmiar, ale nie PRZELICZA od nowa pozycji każdego "
                 "klucza, wpisy zostają w starych POZYCJACH, a nowe trafiają według nowej reguły "
                 "— część KLUCZY jest wtedy nieosiągalna. Poprawka: przy PRZEBUDOWIE utworzyć "
                 "nową tablicę i wstawić do niej wszystkie elementy od zera, licząc dla każdego "
                 "pozycję według nowego ROZMIARU. Weryfikacja: test, który po wielokrotnym "
                 "dodaniu sprawdza, że każdy dodany element jest znajdowany, oraz porównanie "
                 "liczby elementów przed i po przebudowie."
             ),
             expect="Zmiana rozmiaru bez ponownego przeliczenia pozycji; przebudowa musi wstawić wszystkie elementy według nowego rozmiaru.")
]


def fill() -> None:
    register(_T)
