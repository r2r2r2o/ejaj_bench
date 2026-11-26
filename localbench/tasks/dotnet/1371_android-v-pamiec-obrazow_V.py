"""android-v-pamiec-obrazow — Android: galeria zdjęć wywraca aplikację

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-v-pamiec-obrazow", domain="android", difficulty=4,
             tags=["statyczna"],
             title="Android: galeria zdjęć wywraca aplikację",
             prompt=(
                 "Lista miniaturek działa, ale po przewinięciu kilkudziesięciu zdjęć aplikacja "
                 "kończy się błędem braku pamięci. Wyjaśnij, co pochłania pamięć i jak temu zaradzić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["bitmap", "mapa bitow", "bitmapa"],
                 ["pełn", "pełnej rozdzielczo", "oryginaln", "oryginaln", "nie skalow"],
                 ["recykl", "recyclerview", "ponown", "reuse", "viewholder"],
                 ["skal", "próbkow", "probkow", "inssample", "podpróbkow", "inSampleSize"],
                 ["cache", "lru", "bufor", "pamięć podręczn"],
             ]),
             solution=(
                 "Każde zdjęcie jest dekodowane do PEŁNEJ rozdzielczości jako BITMAP, a kilka "
                 "takich map bitowych wyczerpuje stertę — zwłaszcza że widoki są PRZEWIJANE, ale "
                 "bitmapy zostają. Poprawnie: (1) SKALOWAĆ przy dekodowaniu przez próbkowanie "
                 "(INSAMPLESIZE), licząc rozmiar docelowy z wymiarów widoku; (2) odzyskiwać "
                 "widoki przez RECYCLING/VIEWHOLDER, żeby nie trzymać bitmap dla niewidocznych "
                 "elementów; (3) trzymać obrazy w CACHE typu LRU o ograniczonym rozmiarze."
             ),
             expect="Pełne bitmapy bez próbkowania; inSampleSize, recykling widoków, cache LRU.")
]


def fill() -> None:
    register(_T)
