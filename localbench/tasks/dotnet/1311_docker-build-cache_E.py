"""docker-build-cache — Docker: cache warstw w praktyce (jak nie przebudowywać wszystkiego)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-build-cache", domain="docker", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Docker: cache warstw w praktyce (jak nie przebudowywać wszystkiego)",
             prompt=("Dockerfile robi `COPY . .` przed `RUN pip install -r requirements.txt`. Każda "
                     "zmiana w kodzie powoduje ponowną instalację wszystkich paczek. Wyjaśnij dlaczego "
                     "i podaj poprawną kolejność instrukcji oraz rolę `.dockerignore`."),
             max_tokens=1000,
             evaluator=must_have([
                 ['unieważnia', 'uniewaznia', 'psuje cache', 'trafia cała warstwa', 'zmienia sie kontekst'],
                 ['najpierw zależności', 'najpierw zaleznosci', 'przed kopiowaniem kodu', 'requirements przed'],
                 ['kontekst', 'kontekstu', 'wysyła mniej', 'wysyla mniej', 'mniejszy kontekst'],
                 ['rzedko', 'rzadko', 'stabiln', 'nie zmieniają się', 'nie zmieniaja sie'],
             ]),
             expect="`COPY . .` tworzy warstwę z całym kodem — zmiana jednego pliku unieważnia cache "
                    "wszystkich kolejnych instrukcji, w tym `pip install`. Kolejność: najpierw "
                    "`COPY requirements.txt`, potem `RUN pip install`, a na końcu `COPY . .`. "
                    "`.dockerignore` zmniejsza kontekst builda (bez .git, node_modules, __pycache__).",
             solution='COPY . . przed pip install sprawia, że każda zmiana kodu unieważnia cache instalacji. Poprawnie: najpierw zależności — COPY requirements.txt . , potem RUN pip install -r requirements.txt , na końcu COPY . . ; warstwa z paczkami zostaje w cache, bo zależności zmieniają się rzadko. .dockerignore wycina .git, node_modules i __pycache__ z kontekstu, więc wysyła mniej danych, a przebudowa unieważnia mniej warstw.')
]


def fill() -> None:
    register(_T)
