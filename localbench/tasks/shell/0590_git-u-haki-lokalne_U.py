"""git-u-haki-lokalne — Git: egzekwowanie reguł przed commitem

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-u-haki-lokalne", domain="git", difficulty=5,
             title="Git: egzekwowanie reguł przed commitem",
             prompt=(
                 "Zespół chce, by żadna zmiana nie weszła bez sprawdzeń i formatowania. Opisz "
                 "warstwy, które to zapewniają, i ich słabe punkty."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["hook", "haczyk"],
                 ["pre-commit", "pre push"],
                 ["lokaln", "po stronie klienta", "można obejść", "pomin"],
                 ["serwer", "zdaln", "ci"],
                 ["no-verify", "pomiń", "obejś"],
                 ["wersjonowan", "core.hookspath", "udostępni"],
             ]),
             solution=(
                 "Haki lokalne (`pre-commit`, `pre-push`) działają PO STRONIE KLIENTA, więc każdy "
                 "może je OBEJŚĆ przez `--no-verify` — nie są zabezpieczeniem, tylko wygodą. "
                 "Dlatego reguły muszą być też na SERWERZE albo w CI, które sprawdza to samo, ale "
                 "już nieusuwalnie. Problem praktyczny: katalog haków nie jest WERSJONOWANY "
                 "domyślnie, więc trzeba ustawić `core.hooksPath` na katalog w repozytorium albo "
                 "używać narzędzia, które instaluje haki przy starcie. Wniosek: hak lokalny = "
                 "szybka informacja, CI = faktyczna bramka."
             ),
             expect="Haki lokalne można ominąć --no-verify; bramką jest CI/serwer, hookspath.")
]


def fill() -> None:
    register(_T)
