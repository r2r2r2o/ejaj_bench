"""olap-h-drill-through — OLAP: drill-through i jego koszt (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-h-drill-through", domain="olap", difficulty=3, tags=["edge", "statyczna"],
             title="OLAP: drill-through i jego koszt (hard)",
             prompt=(
                 "Użytkownik widzi w kostce liczbę 1 234 i chce „wejść w szczegóły”. "
                 "Wyjaśnij, czym jest drill-through i dlaczego bywa kosztowny."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['wiersze szczegółowe', 'wierszy szczegółowych', 'wiersze szczegolowe', 'poziom transakcji'],
                 ['nie odczytuje kostki', 'nie czyta kostki', 'poza kostką', 'poza kostka', 'omija kostkę'],
                 ['tabela faktów', 'tabela faktow', 'tabelę faktów', 'tabele faktow'],
                 ['pełny skan', 'pelny skan', 'skanuj', 'skanowanie', 'wolniejsz'],
                 ['indeks', 'ograniczenie liczby wierszy', 'limit wierszy', 'zawęzi', 'zawezi'],
             ]),
             solution=(
                 "Drill-through to zejście z liczby zagregowanej w kostce do WIERSZY SZCZEGÓŁOWYCH "
                 "(na poziomie transakcji). Koszt jest wysoki, bo zwykłe zapytanie nie odczytuje kostki wstecz, "
                 "a drill-through musi odpytać tabelę FAKTÓW — często pełny "
                 "skan dużej tabeli z filtrami. Dlatego bywa wolny i obciąża bazę; łagodzi się go "
                 "indeksami, ograniczeniem liczby wierszy i wstępnymi filtrami."
             ),
             expect="Zejście do wierszy transakcji z tabeli faktów = pełny/skan filtrowany, więc wolno.")
]


def fill() -> None:
    register(_T)
