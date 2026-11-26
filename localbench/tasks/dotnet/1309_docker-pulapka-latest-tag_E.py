"""docker-pulapka-latest-tag — Docker: pułapka tagu `latest` i pinned wersji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-pulapka-latest-tag", domain="docker", kind="text", difficulty=2,
             tags=["statyczna", "edge"],
             title="Docker: pułapka tagu `latest` i pinned wersji",
             prompt=("Dlaczego `FROM python:latest` w produkcji jest złym pomysłem? Co się dzieje "
                     "przy `docker build` za pół roku i jak to naprawić? Wspomnij o digest."),
             max_tokens=900,
             evaluator=must_have([
                 ['przesuwa', 'przesuw', 'wskazuje na najnowsze', 'nie jest powtarzalny', 'niepowtarzaln'],
                 ['konkretną wersję', 'konkretna wersje', 'pinuj', 'przypnij'],
                 ['nigdy się nie zmienia', 'nie zmienia sie', 'niezmienn', 'sha256'],
                 ['zależy od dnia', 'zalezy od dnia', 'inny obraz', 'rozjedzie', 'w innym czasie'],
             ]),
             expect="`latest` to tylko domyślna etykieta, która przesuwa się przy nowych wydaniach — "
                    "ten sam Dockerfile za pół roku zbuduje inny obraz (może z innym Pythonem i "
                    "innymi bibliotekami). Pinuj konkretny tag (`python:3.12.7-slim`) albo digest "
                    "(`python@sha256:...`), który jest niezmienny.",
             solution="latest wskazuje na najnowsze wydanie i przesuwa się — build za pół roku da inny "
                      "obraz, więc wynik nie jest powtarzalny. Pinuj konkretną wersję (python:3.12.7-slim) "
                      "lub digest sha256, który nigdy się nie zmienia.")
]


def fill() -> None:
    register(_T)
