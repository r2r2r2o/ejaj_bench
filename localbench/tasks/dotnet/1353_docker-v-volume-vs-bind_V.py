"""docker-v-volume-vs-bind — Docker: volume czy bind mount (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-v-volume-vs-bind", domain="docker", difficulty=4, tags=["statyczna"],
             title="Docker: volume czy bind mount (very hard)",
             prompt=(
                 "Dane bazy w kontenerze znikają po `docker compose down`. Jak dobrać sposób "
                 "trwałości danych i czym różnią się dostępne mechanizmy?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["volume", "wolumen", "named volume"],
                 ["bind", "bind mount", "katalog hosta", "katalogu hosta", "montowanie katalogu"],
                 ["zarządz", "zarzadza", "docker zarządza", "docker zarzadza", "przenośn", "przenosn"],
                 ["host", "ścieżk", "sciezk", "zależ od systemu", "zalezy od systemu"],
                 ["uprawnie", "uprawnienia", "uid", "właściciel", "wlasciciel", "wolumen"],
             ]),
             solution=(
                 "Dane znikają, bo zapisują się w warstwie zapisywalnej kontenera, która żyje tyle "
                 "co kontener. Trwałość: VOLUME (nazwany wolumen) — Docker ZARZĄDZA nim sam, jest "
                 "prZENOŚNY i nie zależy od ścieżki na HOŚCIE; bind mount — wskazujesz ścieżkę na "
                 "hoście, wygodny w rozwoju, ale zależny od systemu i zwykle sprawia problemy z "
                 "UPRAWNIENIAMI (uid w kontenerze vs host). Do danych produkcyjnych: nazwany "
                 "wolumen albo wolumen sterownika (np. EBS); bind mount raczej do kodu w dev."
             ),
             expect="Named volume zarządzany przez Dockera; bind mount zależny od hosta i uprawnień.")
]


def fill() -> None:
    register(_T)
