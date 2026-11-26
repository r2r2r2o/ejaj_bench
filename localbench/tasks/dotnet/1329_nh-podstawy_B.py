"""nh-podstawy — NHibernate: sesja, transakcja, ISessionFactory (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-podstawy", domain="nhibernate", kind="text", difficulty=1,
             tags=["statyczna"],
             title="NHibernate: sesja, transakcja, ISessionFactory (banalne)",
             prompt=("Wyjaśnij rolę dwóch kluczowych obiektów NHibernate: fabryki tworzącej "
                     "połączenia i jednostki pracy. Dlaczego dwie jednostki pracy widzą inne dane "
                     "i czym jest operacja synchronizująca stan z bazą (flush)?"),
             max_tokens=650,
             evaluator=must_have([
                 [["sessionfactory"]],
                 [["session"]],
                 [["flush"]],
                 [["transakcj", "transaction"]],
                 [["cache", "pierwszego poziomu", "first level", "kontekst"]],
             ]),
             expect="ISessionFactory tworzy się raz na aplikację (ciężka, trzyma metadane i cache "
                    "drugiego poziomu). ISession to krótka jednostka pracy z cache pierwszego "
                    "poziomu — dwie sesje nie widzą swoich zmian. Flush synchronizuje stan w pamięci "
                    "z bazą (zwykle w transakcji, przed commitem).",
             solution="ISessionFactory: singleton na aplikację (metadane, cache 2. poziomu). ISession: "
                      "krótka jednostka pracy, cache 1. poziomu. Flush synchronizuje stan z bazą "
                      "i zwykle wykonuje się w transakcji przed commitem; druga sesja ma własny "
                      "cache pierwszego poziomu — stąd różnice.")
]


def fill() -> None:
    register(_T)
