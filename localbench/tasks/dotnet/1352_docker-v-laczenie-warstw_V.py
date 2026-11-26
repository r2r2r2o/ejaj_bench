"""docker-v-laczenie-warstw — Docker: każda instrukcja to warstwa (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-v-laczenie-warstw", domain="docker", difficulty=4, tags=["statyczna"],
             title="Docker: każda instrukcja to warstwa (very hard)",
             prompt=(
                 "Obraz ma 1,2 GB, choć aplikacja waży 40 MB. W Dockerfile jest 20 osobnych "
                 "`RUN`-ów, z których jeden pobiera i usuwa archiwum w dwóch krokach. Wyjaśnij "
                 "mechanizm i podaj poprawki."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["warstw", "layer"],
                 ["każda instrukcj", "kazda instrukcj", "osobn", "jedna instrukcja"],
                 ["usuwa w kolejnej", "usunięcie w kolejnej", "nie zmniejsza", "nadal jest", "zostaje w poprzedniej"],
                 ["&&", "jednym run", "jedna instrukcj", "połączy", "polaczy"],
                 ["multistage", "wieloetapow", "wieloetap"],
             ]),
             solution=(
                 "Obraz jest sumą WARSTW: każda instrukcja `RUN` dopisuje warstwę, a pliki usunięte "
                 "w KOLEJNEJ warstwie nadal siedzą w poprzedniej — usunięcie nie zmniejsza obrazu. "
                 "Poprawka: łączyć kroki w jednym `RUN` przez `&&` (pobierz i usuń w tej samej "
                 "warstwie), a zależności budowania wynieść do osobnego etapu MULTISTAGE, żeby do "
                 "finalnego obrazu trafiły tylko artefakty."
             ),
             expect="Warstwy się sumują; rm w kolejnej warstwie nie pomaga — łączyć && i multistage.")
]


def fill() -> None:
    register(_T)
