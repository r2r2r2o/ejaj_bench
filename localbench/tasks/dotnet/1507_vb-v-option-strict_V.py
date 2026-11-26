"""vb-v-option-strict — VB.NET: konwersja bez zgody kompilatora (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='vb-v-option-strict', domain='vbnet',
             difficulty=4,
             tags=['statyczna'],
             title='VB.NET: konwersja bez zgody kompilatora (V)',
             prompt='Przypisanie tekstu do liczby kompiluje się bez błędu i daje zero zamiast wyjątku. Jaka opcja na to pozwala i co się zmieni po jej włączeniu?',
             max_tokens=950,
             evaluator=must_have([
                 ['option strict', 'optionstrict'],
                 ['konwersj', 'konwersje', 'rzutowan'],
                 ['późn', 'pozn', 'late binding', 'późne wiązanie', 'pozne wiazanie'],
                 ['błąd kompilacji', 'blad kompilacji', 'kompilator'],
             ]),
             solution='Za ciche konwersje odpowiada wyłączony OPTION STRICT (domyślnie w projektach dziedziczonych bywa Off). Wtedy kompilator pozwala na KONWERSJE zawężające bez jawnego rzutowania i na PÓŹNE WIĄZANIE, więc błąd wychodzi dopiero w czasie działania albo daje zero. Po włączeniu Option Strict kompilator wymaga jawnej KONWERSJI i zgłasza BŁĄD KOMPILACJI w miejscach, gdzie typy nie pasują. Efekt: błędy typów łapie się na etapie budowania, a nie na produkcji. Włączenie w istniejącym projekcie zwykle ujawnia wiele miejsc — warto to robić stopniowo, projekt po projekcie. Option Strict On nie zastępuje Option Explicit On, który wymaga deklarowania zmiennych.',
             expect='Za ciche konwersje odpowiada wyłączony OPTION STRICT (domyślnie w projektach dziedziczonych bywa Off).')
]


def fill() -> None:
    register(_T)
