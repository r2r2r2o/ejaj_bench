"""prog-v-wyscig-przy-tworzeniu-pliku — Programowanie: sprawdź, czy plik istnieje, i zapisz (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import os
import threading

_T: list[Task] = [
    Task(key="prog-v-wyscig-przy-tworzeniu-pliku", domain="programowanie",
             difficulty=4,
             title="Programowanie: sprawdź, czy plik istnieje, i zapisz (V)",
             prompt=(
                 "Serwer obsługuje żądania równolegle. Przy imporcie sprawdza "
                 "`if not os.path.exists(sciezka): zapisz(plik)` i raz na kilkaset importów "
                 "kończy się wyjątkiem albo nadpisaniem cudzych danych. Oba procesy działają "
                 "poprawnie, a mimo to wynik jest zły. Wyjaśnij problem i podaj poprawkę, "
                 "która nie polega na dodaniu blokady w aplikacji."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["wyścig", "wyscig", "race", "okno czasowe", "między sprawdzeniem", "miedzy sprawdzeniem"],
                 ["atomow", "niepodzieln", "jedna operacj", "jądro", "jadro", "system"],
                 ["os.open", "o_excl", "o_creat", "tryb x", "open(.*x)", "'x'", "\"x\""],
                 ["fileexistserror", "już istnieje", "juz istnieje", "wyjątek", "wyjatek"],
                 ["nadpis", "utrat", "utrac", "uszkodz"],
             ]),
             solution=(
                 "To klasyczny WYŚCIG (race condition) w oknie czasowym MIĘDZY SPRAWDZENIEM a "
                 "zapisem: oba procesy widzą „nie ma pliku”, oba tworzą go i jeden NADPISUJE "
                 "dane drugiego, albo drugi dostaje błąd przy próbie zapisu. Sprawdzenie i "
                 "utworzenie muszą być ATOMOWE — jedną operacją, którą wykonuje JĄDRO SYSTEMU, "
                 "a nie dwiema, między którymi można się wcisnąć. Rozwiązania systemowe: "
                 "`os.open(sciezka, os.O_CREAT | os.O_EXCL | os.O_WRONLY)` — flaga O_EXCL "
                 "sprawia, że utworzenie zawodzi, jeśli plik już istnieje, i to w jednej "
                 "niepodzielnej operacji jądra; w Pythonie prościej: `open(sciezka, 'x')` "
                 "(TRYB X), który rzuca `FileExistsError` zamiast nadpisywać. Wtedy przegrany "
                 "proces dostaje WYJĄTEK i może poczekać, odczytać cudzy wynik albo wybrać inną "
                 "nazwę — czyli obsłużyć konflikt zamiast go tworzyć. Blokada w aplikacji "
                 "(mutex, `threading.Lock`) nie wystarcza, bo działa tylko w obrębie JEDNEGO "
                 "procesu: przy wielu procesach, maszynach albo restartach trzeba blokady "
                 "rozproszonej albo właśnie atomowości w systemie plików. To samo dotyczy "
                 "„sprawdź, czy użytkownik istnieje, i dodaj” — tam potrzebny jest UNIKALNY "
                 "indeks w bazie, nie warunek w kodzie."
             ),
             expect="TOCTOU: sprawdzenie i zapis muszą być atomowe — open z O_EXCL / tryb 'x' "
                    "i obsługa FileExistsError.")
]


def fill() -> None:
    register(_T)
