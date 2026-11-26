"""android-h-watki-ekran — Android: praca w tle blokuje odświeżanie ekranu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-h-watki-ekran", domain="android", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android: praca w tle blokuje odświeżanie ekranu",
             prompt=(
                 "Aplikacja pobiera listę plików w wątku roboczym, ale ekran zamarza na czas "
                 "tej operacji. Wątki nie są przecież zablokowane. Wyjaśnij, gdzie leży "
                 "problem i jak zmienić komunikację między wątkiem roboczym a widokiem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wątek główn", "watek glown", "ui thread", "main thread", "wątku ui"],
                 ["post", "handler", "runonuithread", "kolejk", "queue", "komunikat"],
                 ["nie wolno", "zakaz", "nie można", "nie mozna", "dotykać", "dotykac", "tylko wątek"],
                 ["join", "czeka", "blokuj", "wait", "synchronizac"],
             ]),
             solution=(
                 "Zamarza WĄTEK GŁÓWNY (UI), bo to on rysuje klatki. Wątek roboczy nie może "
                 "dotykać widoków — ale wystarczy, że wątek UI CZEKA (JOIN, latch, "
                 "future.get) na wynik, i już BLOKUJE pętlę komunikatów: klatki nie powstają. "
                 "Drugi częsty błąd to publikowanie każdego postępu osobno w ogromnej liczbie "
                 "POST-ów, co zalewa KOLEJKĘ komunikatów. Poprawnie: wątek roboczy tylko "
                 "przygotowuje dane i wrzuca JEDEN komunikat przez POST/HANDLER "
                 "(runOnUiThread), a widok aktualizuje się wyłącznie w WĄTKU GŁÓWNYM."
             ),
             expect="Wątek UI czeka na wynik; aktualizacja widoku tylko przez post/handler.")
]


def fill() -> None:
    register(_T)
