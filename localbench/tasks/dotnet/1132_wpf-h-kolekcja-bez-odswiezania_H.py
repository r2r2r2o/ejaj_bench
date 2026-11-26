"""wpf-h-kolekcja-bez-odswiezania — WPF: lista nie pokazuje nowych elementów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-h-kolekcja-bez-odswiezania", domain="wpf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WPF: lista nie pokazuje nowych elementów",
             prompt=(
                 "Widok listy jest powiązany ze zbiorem danych, ale po dodaniu elementów w kodzie "
                 "lista na ekranie się nie zmienia, choć dane są. Wyjaśnij, dlaczego widok nie "
                 "reaguje, i jak to poprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["powiadomie", "zawiadomie", "notyfikacj", "obserwowal", "obserwowan"],
                 ["obserwowaln", "inotify", "powiadamia"],
                 ["dodan", "odswiez", "odśwież", "aktualizacj"],
                 ["wątk", "watek", "dispatcher", "obserwowal", "ui"],
             ]),
             solution=(
                 "Zwykła KOLEKCJA nie informuje nikogo o ZMIANACH. Widok odświeża się tylko "
                 "wtedy, gdy kolekcja zgłasza ZMIANY przez mechanizm POWIADOMIEŃ (interfejs "
                 "kolekcji obserwowalnej / zdarzenia o DODANIU i usunięciu). Poprawka: użyć "
                 "kolekcji OBSERWOWALNEJ albo samodzielnie zgłaszać zmiany przy modyfikacji. "
                 "Drugi, częsty powód braku reakcji: zmiana wykonana z innego WĄTKU niż WĄTEK "
                 "INTERFEJSU — wtedy potrzebne jest przeniesienie przez DISPATCHER. Wniosek: "
                 "widok nie „czyta danych”, tylko reaguje na powiadomienia, więc kontraktem jest "
                 "zawiadamianie o zmianach."
             ),
             expect="Kolekcja musi zgłaszać powiadomienia o zmianach (obserwowalna); modyfikacje w wątku interfejsu.")
]


def fill() -> None:
    register(_T)
