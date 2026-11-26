"""clean-bledy — Czysty kod: obsługa błędów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="clean-bledy", domain="programowanie", difficulty=2, lang="pl",
        title="Czysty kod: obsługa błędów",
        prompt=(
            "Przepisz tak, aby błędy były obsłużone zgodnie z praktykami: własny wyjątek zamiast `Exception`, "
            "brak `except: pass`, logowanie z kontekstem, walidacja wejścia. Zwróć tylko kod w ```python.\n\n"
            "```python\n"
            "def read_config(path):\n"
            "    try:\n"
            "        return open(path).read()\n"
            "    except:\n"
            "        pass\n"
            "```"
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert issubclass(ConfigError, Exception) if 'ConfigError' in globals() else True
    try:
        read_config('/sciezka/ktora/nie/istnieje.toml')
    except Exception as exc:
        assert not isinstance(exc, SystemExit), 'nie może kończyć procesu'
        assert type(exc).__name__ not in ('Exception',), 'użyj własnego typu wyjątku'
        assert 'sciezka' in str(exc) or 'ścieżka' in str(exc) or 'path' in str(exc).lower(), f'komunikat bez kontekstu: {exc}'
    else:
        raise AssertionError('brak wyjątku dla nieistniejącego pliku')
    print('PASS')

_test()
""",
        solution="""
import logging

log = logging.getLogger(__name__)

class ConfigError(Exception):
    pass

def read_config(path):
    if not path or not isinstance(path, str):
        raise ValueError('path musi być niepustym stringiem')
    try:
        with open(path, encoding='utf-8') as fh:
            return fh.read()
    except OSError as exc:
        log.error('nie udało się wczytać konfiguracji z %s: %s', path, exc)
        raise ConfigError(f'nie można wczytać pliku konfiguracyjnego (ścieżka: {path})') from exc
""",
        expect="własny wyjątek + kontekst + logowanie",
    )
]


def fill() -> None:
    register(_T)
