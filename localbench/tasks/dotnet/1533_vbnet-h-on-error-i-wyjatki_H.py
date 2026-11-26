"""vbnet-h-on-error-i-wyjatki — VB.NET: On Error a Try (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='vbnet-h-on-error-i-wyjatki', domain='vbnet', difficulty=3, tags=["edge", "statyczna"],
             title='VB.NET: On Error a Try (H)',
             prompt='Kod w VB.NET łapie błąd przez On Error Resume Next, a Try/Catch w tym samym miejscu nie działa. Dlaczego i jaka jest reguła?',
             max_tokens=900,
             evaluator=must_have([
                 ['niestrukturalnej obsługi', 'niestrukturalnej obslugi', 'czasów vb6', 'czasow vb6'],
                 ['try/catch', 'strukturalna obsługa', 'strukturalna obsluga'],
                 ['nie laczy', 'nie łączy', 'wyklucza', 'zastepuje', 'zastępuje', 'obejmuje cala', 'całą'],
                 ['err.description', 'ex.message', 'ex.stacktrace'],
             ]),
             solution='On Error to mechanizm NIESTRUKTURALNEJ obsługi błędów z czasów VB6: działa na poziomie PROCEDURY i obejmuje CAŁĄ procedurę od miejsca włączenia — a wewnątrz bloku Try jest IGNOROWANY (albo odwrotnie: On Error Resume Next wyłącza przechwytywanie przez Try). Nie można łączyć obu stylów w jednej procedurze. Dodatkowo On Error Resume Next pomija błąd i idzie dalej, więc kod kontynuuje z niezainicjalizowanymi wartościami — najczęstsze źródło „cichych” błędów. Reguła: w nowym kodzie wyłącznie Try/Catch/Finally (strukturalna obsługa), a informacje o błędzie czytaj z obiektu WYJĄTKU (ex.Message, ex.StackTrace), nie z Err.Description. Jeśli On Error musi zostać (stary kod), ogranicz go do jednej procedury i natychmiast sprawdzaj Err.Number.',
             expect='On Error to obsługa niestrukturalna obejmująca całą procedurę i wyklucza się z Try/Catch. W nowym kodzie: tylko Try/Catch, informacje z obiektu wyjątku.')
]


def fill() -> None:
    register(_T)
