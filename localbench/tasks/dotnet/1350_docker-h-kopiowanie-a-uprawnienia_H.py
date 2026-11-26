"""docker-h-kopiowanie-a-uprawnienia — Docker: kolejność USER i COPY (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-kopiowanie-a-uprawnienia", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: kolejność USER i COPY (hard)",
             prompt=(
                 "W Dockerfile masz `USER appuser` przed `COPY --chown=appuser:appuser . .`, ale "
                 "aplikacja nie potrafi utworzyć pliku w katalogu roboczym. Co jest nie tak?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['właściciela plików', 'wlasciciela plikow', 'ustawia właściciela', 'owner'],
                 ['prawa zapisu', 'prawo zapisu', 'uprawnień do tego katalogu', 'uprawnien do tego katalogu'],
                 ['katalogu nadrzędnego', 'katalogu nadrzednego', 'katalog nadrzędny', 'parent'],
                 ['własnością roota', 'wlasnoscia roota', 'jako root', 'root'],
             ]),
             solution=(
                 "`USER` zmienia tylko kontekst wykonywania kolejnych instrukcji, ale sam katalog "
                 "(np. `/app` utworzony przez `WORKDIR`) pozostaje własnością roota. `COPY` z "
                 "`--chown` ustawia właściciela plików, ale nie daje prawa zapisu do samego katalogu "
                 "nadrzędnego — a zapis wymaga uprawnień do tego katalogu. Rozwiązanie: `RUN mkdir -p` "
                 "+ `chown` na katalogu (przed zmianą USER) albo kopiowanie z `--chown` i "
                 "dodatkowym `chown` katalogu."
             ),
             expect="USER nie zmienia właściciela katalogu; trzeba chown na katalogu nadrzędnym.")
]


def fill() -> None:
    register(_T)
