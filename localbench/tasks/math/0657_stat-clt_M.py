"""stat-clt — Statystyka: centralne twierdzenie graniczne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-clt", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: centralne twierdzenie graniczne",
         prompt=("Czym jest CLT i dlaczego ma znaczenie przy małych próbach? Wyjaśnij w 3 zdaniach, "
                 "w tym jedno o rozkładzie średniej z próby."),
         max_tokens=400,
         # F0442: słowa kluczowe premiowały tezę „normalność dokładna i
         # automatyczna nawet dla małych prób" (0,75). Teraz: obiekt CLT +
         # zbieżność z warunkami + jawne „nie-dokładne dla małych n".
         evaluator=kw([("obiekt CLT", ["rozkład średniej", "rozklad sredniej",
                                       "średnia z próby", "srednia z proby"]),
                       ("zbieżność z warunkami", ["dąży", "dazy", "zbiega", "asymptotyczn",
                                                 "przybliż", "przybliz", "wraz z n", "duże n", "duze n",
                                                 "n rośnie", "n rosnie", "skończonej wariancji",
                                                 "skonczonej wariancji", "warunki", "założenia", "zalozenia"]),
                       ("nie-dokładne dla małych n", ["przybliżenie", "przyblizenie",
                                                     "niewystarczające", "niewystarczajace",
                                                     "nie jest dokładna", "nie jest dokladna",
                                                     "nie gwarantuje", "nie zawsze", "nie automatycznie",
                                                     "skośn", "skosn", "ciężkie ogony", "ciezkie ogony",
                                                     "ostrożnie", "ostroznie"]),
                       ("niezależność", ["niezależn", "niezalezn", "identyczn", "iid"])]),
         expect="CLT: średnia z próby (niezależnych obserwacji o skończonej wariancji) dąży do rozkładu "
                "normalnego wraz z n. Dzięki temu można budować przedziały ufności i testy nawet dla danych "
                "niebędących normalnymi. Przy małych próbach i skośnych danych CLT bywa niewystarczające.")
]


def fill() -> None:
    register(_T)
