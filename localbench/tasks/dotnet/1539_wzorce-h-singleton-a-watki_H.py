"""wzorce-h-singleton-a-watki — Wzorce: singleton a bezpieczeństwo wątków (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wzorce-h-singleton-a-watki', domain='wzorce', difficulty=3, tags=["edge"],
             title='Wzorce: singleton a bezpieczeństwo wątków (H)',
             prompt='Singleton z leniwą inicjalizacją w wielu wątkach tworzy DWIE instancje. Jaki wzorzec i jaka konstrukcja języków to rozwiązują?',
             max_tokens=900,
             evaluator=must_have([
                 ['wyścig', 'wyscig', 'null', 'sprawdzenie', 'równocześ', 'rownoczes'],
                 ['lock', 'synchroniz', 'blokad', 'lazy<t>', 'holder', 'konstruktorze statycznym', 'pole inicjalizowane raz'],
             ]),
             solution='Wyścig między sprawdzeniem null a utworzeniem pozwala wątkom stworzyć dwie instancje. Bezpieczne rozwiązanie: cały odczyt i inicjalizację chronić jedną blokadą lock; konstruktor jest prywatny. Alternatywnie użyć Lazy<T> w trybie bezpiecznym wątkowo lub holdera. Double-checked locking wymaga właściwej semantyki publikacji i pamięci dla danego języka.',
             expect='Wyścig sprawdzenia i utworzenia; poprawny lock na całym dostępie albo bezpieczny Lazy<T>/holder.')
]


def fill() -> None:
    register(_T)
