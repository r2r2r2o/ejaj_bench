"""docker-u-sekrety-w-obrazie — Docker: sekrety w obrazie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-u-sekrety-w-obrazie", domain="docker", difficulty=5, tags=["statyczna"],
             title="Docker: sekrety w obrazie (ultra hard)",
             prompt=(
                 "W obrazie wyciekł klucz API. Ktoś „naprawił” to, dopisując `RUN rm` na pliku z "
                 "kluczem. Wyjaśnij, dlaczego to nie naprawia problemu, i jak budować z sekretami."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["warstw", "layer", "histori", "docker history", "w poprzedniej warstwie"],
                 ["nadpisanie tagu", "nowy tag", "wypchni", "registry", "stary obraz", "wyciekł", "wyciekl"],
                 ["obróć", "obroc", "unieważnij", "uniewaznij", "rotacj", "zmień klucz", "zmien klucz"],
                 ["buildkit", "mount=secret", "secrets", "secret mount", "docker secret"],
                 ["zmienna", "env", "argument", "arg", "runtime", "wstrzykiw"],
                 ["nie commituj", "nigdy w repo", "git", "secrets manager", "vault", "ssm"],
             ]),
             solution=(
                 "`RUN rm` dodaje NOWĄ warstwę — plik z kluczem nadal jest w POPRZEDNIEJ WARSTWIE "
                 "i da się go wyciągnąć z historii (`docker history`, rozpakowanie warstw). Co "
                 "gorsza, obraz mógł już zostać wypchnięty do REGISTRY, a pod starym tagiem leży w "
                 "cache — więc trzeba OBRÓCIĆ (unieważnić) klucz, a nie tylko zbudować nowy obraz. "
                 "Budowanie z sekretami: BuildKit `RUN --mount=type=secret`, sekrety wstrzykiwane "
                 "w RUNTIME (zmienne środowiskowe z secrets managera) lub Vault/SSM. Nigdy nie "
                 "commitujemy sekretów do GIT-a ani nie wkładamy ich w ARG/ENV."
             ),
             expect="rm nie usuwa z poprzedniej warstwy; obrócić klucz; BuildKit secret mount + runtime.")
]


def fill() -> None:
    register(_T)
