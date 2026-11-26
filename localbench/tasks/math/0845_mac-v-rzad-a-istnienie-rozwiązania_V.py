"""mac-v-rzad-a-istnienie-rozwiązania — Macierze: rząd mówi, czy rozwiązanie istnieje (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-v-rzad-a-istnienie-rozwiązania", domain="macierze",
             difficulty=4,
             title="Macierze: rząd mówi, czy rozwiązanie istnieje (V)",
             prompt=(
                 "Układ ma 3 równania i 3 niewiadome. Wyznacznik macierzy współczynników "
                 "wynosi 0, więc student ogłasza: „układ sprzeczny”. Kolega twierdzi, że układ "
                 "może mieć nieskończenie wiele rozwiązań. Kto ma rację i jak to rozstrzygnąć "
                 "bez rozwiązywania układu?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["rząd", "rzedu", "rząd", "rang"],
                 ["nieskończenie", "nieskonczenie", "nieskończon", "nieskonczon", "nieskończon"],
                 ["sprzeczn", "brak rozwiązań", "brak rozwiazan", "brak rozwiązania", "brak rozwiazania"],
                 ["dopisan", "dołącz", "dolacz", "rozszerzon", "uzupełnion", "uzupelnion"],
                 ["rz(a)", "rząd macierzy", "rząd macierzy", "porównaj rzędy", "porownaj rzedy",
                  "równa się rzędowi", "rowna sie rzedowi"],
             ]),
             solution=(
                 "Rację ma kolega: zerowy wyznacznik mówi tylko, że rozwiązanie nie jest "
                 "JEDNOZNACZNE, a nie że go nie ma. Rozstrzyga RZĄD macierzy A i RZĄD macierzy "
                 "ROZSZERZONEJ [A|b] (z DOPISANĄ kolumną wyrazów wolnych). Twierdzenie "
                 "Kroneckera–Capelliego: (1) jeśli rząd A < rząd [A|b], układ jest SPRZECZNY — "
                 "żadne rozwiązanie nie istnieje; (2) jeśli rzędy są RÓWNE i mniejszy od liczby "
                 "niewiadomych, rozwiązań jest NIESKOŃCZENIE wiele (n − r parametrów swobody); "
                 "(3) jeśli rząd równa się liczbie niewiadomych (tu 3), rozwiązanie jest "
                 "dokładnie jedno — ale to wyklucza zerowy wyznacznik, więc w tym zadaniu "
                 "zostają przypadki 1 i 2. Przykład na oba: równania x + y + z = 1, "
                 "2x + 2y + 2z = 2, 3x + 3y + 3z = 3 mają rząd 1 i rząd rozszerzonej też 1 — "
                 "nieskończenie wiele rozwiązań. Wystarczy zmienić trzeci wyraz wolny na 4: rząd "
                 "A = 1, rząd [A|b] = 2 — układ sprzeczny. Wniosek praktyczny: wyznacznik zero "
                 "to tylko sygnał „uważaj”, a nie diagnoza; przy macierzach niekwadratowych "
                 "wyznacznika w ogóle nie ma i rząd jest jedynym narzędziem."
             ),
             expect="Nie wiadomo bez rzędu: porównać rząd A i rząd [A|b]. Równe → nieskończenie "
                    "wiele; mniejszy → sprzeczny.")
]


def fill() -> None:
    register(_T)
