"""azure-u-managed-identity — Azure: sekret w konfiguracji zamiast tożsamości (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='azure-u-managed-identity', domain='azure',
             difficulty=5,
             tags=['statyczna'],
             title='Azure: sekret w konfiguracji zamiast tożsamości (U)',
             prompt='Aplikacja łączy się z usługą za pomocą hasła zapisanego w konfiguracji. Jak to zastąpić tożsamością zarządzaną i co się zmienia w uprawnieniach?',
             max_tokens=1100,
             evaluator=must_have([
                 ['managed identity', 'tożsamość zarządzan', 'tozsamosc zarzadzan', 'msi'],
                 ['rol', 'rbac'],
                 ['sekret', 'hasło', 'haslo', 'klucz'],
                 ['token', 'zamiast', 'eliminuj', 'usuwa'],
             ]),
             solution='Tożsamość zarządzana (MANAGED IDENTITY) daje aplikacji TOKEN wystawiany przez platformę, więc znika potrzebę trzymania SEKRETU. Aplikacja otrzymuje tożsamość (systemową albo przypisaną przez użytkownika), a dostęp nadaje się przez ROLE (RBAC) na docelowym zasobie — zamiast hasła w konfiguracji. Zmiany w uprawnieniach: trzeba przyznać roli dostęp do zasobu i usunąć stary KLUCZ; rotacja przestaje być potrzebna, bo token jest krótkotrwały. W kodzie wystarczy użyć domyślnego dostawcy poświadczeń, który sam sięgnie po tożsamość. Zasada: hasła i klucze w konfiguracji ELIMINUJE się, a nie „lepiej chroni” — tożsamość ma być nadawana przez platformę.')
]


def fill() -> None:
    register(_T)
