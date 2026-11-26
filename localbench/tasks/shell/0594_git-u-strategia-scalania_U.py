"""git-u-strategia-scalania — Git: konflikt w pliku generowanym

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-u-strategia-scalania", domain="git", difficulty=5,
             title="Git: konflikt w pliku generowanym",
             prompt=(
                 "Przy każdym scaleniu wybucha konflikt w plikach generowanych automatycznie, choć "
                 "nikt ich nie edytuje ręcznie. Opisz strategię postępowania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["generowan", "wytwarz", "artefakt", "build"],
                 ["wyklucz", "ignoruj", "nie śledź", "gitignore"],
                 ["przegenerow", "odtwórz", "zbuduj ponown", "wytworz"],
                 ["merge", "sterownik", "union", "strategia"],
                 ["atrybut", "gitattributes", "właściwości"],
                 ["blokad", "porozumien", "uzgodni", "jeden właściciel"],
             ]),
             solution=(
                 "Plików GENEROWANYCH nie powinno się w ogóle śledzić — pierwszy krok to WYKLUCZYĆ "
                 "je i dodawać do repozytorium tylko źródło, z którego da się je PRZEGENEROWAĆ. "
                 "Jeśli muszą zostać (np. wymóg wdrożenia), ratunkiem jest wpis w pliku ATRYBUTÓW, "
                 "który wskazuje STEROWNIK scalania — np. traktujący plik jako binarny albo "
                 "wybierający jedną stronę — zamiast domyślnego porównywania linii. Drugie "
                 "rozwiązanie organizacyjne to BLOKADA: jedna osoba albo jeden proces odświeża "
                 "artefakt, reszta go nie dotyka. Konflikt w pliku generowanym to zawsze sygnał, że "
                 "granica między źródłem a wynikiem jest źle postawiona."
             ),
             expect="Nie śledzić artefaktów; gitattributes/sterownik scalania; blokada właściciela.")
]


def fill() -> None:
    register(_T)
