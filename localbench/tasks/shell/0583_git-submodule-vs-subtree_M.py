"""git-submodule-vs-subtree — Git: submoduł czy subtree

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-submodule-vs-subtree", domain="git", difficulty=3, lang="pl", title="Git: submoduł czy subtree",
         prompt=("Porównaj `git submodule` i `git subtree`: po dwie zalety/wady oraz wskaż, który wybrać, gdy "
                 "zespół nie zna Gita (uzasadnij jednym zdaniem)."),
         max_tokens=800,
         evaluator=kw([("submodule wady", ["trzeba inicjali", "git submodule update", "wskaźnik", "wskaznik", "łatwo zapomnie", "latwo zapomnie", "osobn"]),
                       ("subtree zalety", ["skopiowan", "bez dodatkowej wiedzy", "zwykł", "zwykl", "jeden klon"]),
                       ("wybór", ["subtree", "submoduł", "submodul"])]),
         expect="Submoduł: tylko wskaźnik do commita, wymaga `git submodule update --init`, łatwo zapomnieć o "
                "aktualizacji; ale czysta historia i niezależne repo. Subtree: kod skopiowany do repo, zwykły "
                "clone wystarcza, ale historia się rozrasta i mergowanie jest trudniejsze. Dla zespołu bez "
                "doświadczenia — subtree.")
]


def fill() -> None:
    register(_T)
