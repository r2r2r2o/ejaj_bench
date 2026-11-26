"""js-u-petla-zdarzen — JavaScript: operacja dławi aplikację mimo asynchroniczności

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-u-petla-zdarzen", domain="javascript", difficulty=5,
             title="JavaScript: operacja dławi aplikację mimo asynchroniczności",
             prompt=(
                 "Aplikacja przeglądarkowa zacina się na kilka sekund przy dużej operacji, "
                 "choć cała komunikacja jest asynchroniczna. Opisz, jak działa kolejka i jak "
                 "podzielić pracę, aby zachować płynność."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pętla zdarzen", "petla zdarzen", "event loop", "kolejk", "zadan", "mikrozadan", "mikrozadania"],
                 ["jeden wątek", "jednowątkow", "jednowatkow", "main thread", "wątek główn", "watek glown"],
                 ["renderowan", "klatk", "odświeżan", "odswiezan", "przerysowan", "rame"],
                 ["podziel", "porcj", "chunk", "kawałk", "kawalk", "oddech", "wolna chwila", "yield"],
                 ["pracownik", "worker", "wątek robocz", "watek robocz", "osobny kontekst", "przenieś poza"],
             ]),
             solution=(
                 "Asynchroniczność nie znaczy WSPÓŁBIEŻNOŚĆ: jest JEDEN WĄTEK, a PĘTLA ZDARZEŃ "
                 "wykonuje zadania po kolei. Długa operacja SYNCHRONICZNA zajmuje wątek GŁÓWNY, "
                 "więc RENDEROWANIE KLATEK czeka, a po niej jeszcze wykonują się MIKROZADANIA z "
                 "kolejki, które potrafią odwlec powrót sterowania. Rozwiązania: (1) PODZIELIĆ "
                 "pracę na PORCJE i oddawać sterowanie między nimi (yield, setTimeout 0, "
                 "scheduler), żeby między porcjami powstała klatka; (2) przenieść obliczenia do "
                 "PRACOWNIKA (worker) i odbierać wynik komunikatem — wtedy wątek główny tylko "
                 "rysuje; (3) przy dużych danych unikać kopiowania i serializacji, bo transfer "
                 "też kosztuje. Wniosek: asynchroniczność pomaga czekać na wejście–wyjście, ale "
                 "nie skraca obliczeń na wątku głównym."
             ),
             expect="Jeden wątek i pętla zdarzeń; dzielić na porcje z oddawaniem sterowania lub przenieść do workera.")
]


def fill() -> None:
    register(_T)
