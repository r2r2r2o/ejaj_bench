"""yaml-zakotwiczenia — YAML: zakotwiczenia, aliasy i merge key

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-zakotwiczenia", domain="yaml", kind="text", difficulty=2,
             tags=["statyczna"],
             title="YAML: zakotwiczenia, aliasy i merge key",
             prompt=("W YAML masz `domyslne: &d {host: localhost, port: 5432}` oraz "
                     "`produkcja: {<<: *d, port: 6432}`. Wyjaśnij, co robi `&d`, co robi `*d`, "
                     "i jaka będzie wartość `host` w `produkcja`."),
             max_tokens=320,
             evaluator=must_have([
                 ['zakotwiczenie', 'kotwic', 'anchor', 'definicj'],
                 ['alias', 'odwołanie', 'odwolanie', 'referencj'],
                 ['nadpisuje', 'nadpis', 'przykrywa', 'priorytet ma'],
                 ['localhost', 'wartość z kotwicy', 'zostaje z kotwicy'],
             ]),
             expect="`&d` definiuje zakotwiczenie (nazwany blok), `*d` to alias (referencja do niego). "
                    "`<<` (merge key) wciąga pary z kotwicy, a `port: 6432` nadpisuje odziedziczony. "
                    "`host` w `produkcja` to `localhost`.",
             solution="`&d` tworzy zakotwiczenie o nazwie d, `*d` to alias odwołujący się do niego. "
                      "Klucz `<<` (merge) wciąga pary z mapy-źródła, a jawnie podany `port: 6432` "
                      "nadpisuje wartość z kotwicy. Dlatego host w produkcja to localhost.")
]


def fill() -> None:
    register(_T)
