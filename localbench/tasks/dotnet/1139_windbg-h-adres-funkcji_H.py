"""windbg-h-adres-funkcji — WinDbg: w stosie są adresy bez nazw

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-h-adres-funkcji", domain="windbg", difficulty=3,
             tags=["edge", "statyczna"],
             title="WinDbg: w stosie są adresy bez nazw",
             prompt=(
                 "Na liście ramek widać wpisy z samymi liczbami, bez nazw, choć sąsiednie są "
                 "opisane. Wyjaśnij, co to oznacza i jak ustalić, skąd pochodzi taki wpis — czego "
                 "trzeba, żeby nazwy były dostępne, i co jeszcze może sprawić, że lista wygląda "
                 "niespójnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["pust", "nieznan", "???", "niezidentyfikowan", "anonimow"],
                 ["bibliotek", "dll", "zakres", "obraz"],
                 ["symbol", "pdb", "ścieżk", "sciez", "wersj", "kompilacj"],
                 ["ramk", "stos", "wywołan", "wywolan", "uszkodzon", "nadpis", "odczyt"],
             ]),
             solution=(
                 "Adres BEZ NAZWY, czyli wpis PUSTY, oznacza, że debugger NIE ZNA SYMBOLU dla tego "
                 "ZAKRESU ADRESÓW "
                 "albo adres nie należy do żadnego znanego MODUŁU (biblioteki/DLL). Przyczyny: "
                 "brakujący SYMBOL, inna WERSJA/KOMPILACJA niż plik PDB, inna ŚCIEŻKA do serwera "
                 "symboli, kod generowany dynamicznie albo USZKODZONA RAMKA stosu (NADPISANY "
                 "stos). Ustalenie przynależności: sprawdzić, w jakim MODUŁU mieści się ADRES (lista "
                 "OBRAZÓW), porównać z zakresem i zweryfikować, czy WYWOŁANIE w tej RAMCE ma sens "
                 "względem sąsiednich. Praktyka: najpierw naprawić symbole, potem sądzić stos; "
                 "pojedyncza „dziwna” ramka w środku zwykle oznacza nadpisany stos, a nie "
                 "tajemniczą funkcję."
             ),
             expect="Brak symbolu dla adresu albo obcy moduł; sprawdzić moduły, zgodność PDB i ewentualnie nadpisany stos.")
]


def fill() -> None:
    register(_T)
