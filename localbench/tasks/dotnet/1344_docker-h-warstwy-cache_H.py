"""docker-h-warstwy-cache — Docker: unieważnianie cache warstw (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-warstwy-cache", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: unieważnianie cache warstw (hard)",
             prompt=(
                 "W Dockerfile skopiowanie całego kontekstu następuje wcześniej niż "
                 "instalacja pakietów. Efekt: każda, nawet drobna, zmiana w kodzie "
                 "powoduje ponowną instalację pakietów. Wyjaśnij mechanizm i podaj, "
                 "co zrobić inaczej."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["warstwa", "warstwie", "layer"],
                 ["unieważni", "uniewazni", "invalidat", "przestaje pasować", "przestaje pasowac", "przebudow"],
                 ["requirements.txt", "requirements"],
                 ["najpierw", "przed", "kolejność", "kolejnosc", "na końcu", "na koncu"],
             ]),
             solution=(
                 'Każda instrukcja tworzy warstwę, a zmiana zawartości unieważnia TĘ '
                 'warstwę i wszystkie po niej. `COPY . .` zmienia się przy każdej edycji '
                 'źródeł, więc warstwa `RUN pip install` po nim też jest przebudowywana. '
                 'Poprawna kolejność: najpierw `COPY requirements.txt .`, potem '
                 '`RUN pip install -r requirements.txt`, a `COPY . .` NA KOŃCU.'
             ),
             expect="COPY źródeł unieważnia kolejne warstwy; requirements przed COPY . .")
]


def fill() -> None:
    register(_T)
