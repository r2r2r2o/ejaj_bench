"""rest-v-201-202 — REST: tworzenie asynchroniczne

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-v-201-202", domain="rest", difficulty=4,
             title="REST: tworzenie asynchroniczne",
             prompt=(
                 "Operacja tworzy zasób asynchronicznie. Zaprojektuj odpowiedź serwera: kody, "
                 "nagłówki i sposób sprawdzania postępu."
             ),
             max_tokens=700,
             # F0492: odpowiedź async-only (202 + monitor w treści, bez Location
             # i bez 201) jest poprawna — nie narzucamy jednego umieszczenia linku.
             evaluator=must_have([
                 ["202", "accepted"],
                 ["location", "link", "uri", "url", "adres"],
                 ["polling", "odpytyw", "status", "webhook", "w toku"],
                 ["gotowe", "ukończ", "ukoncz", "final", "docelow", "po sukcesie", "po zakończeniu"],
             ]),
             solution=(
                 "Gdy zasób powstaje od razu, odpowiadamy `201 Created` z nagłówkiem `Location` "
                 "wskazującym nowy zasób. Gdy przetwarzanie trwa, właściwa odpowiedź to `202 "
                 "Accepted`, a identyfikator operacji (job) podajemy w `Location` ALBO w treści "
                 "odpowiedzi (link do monitora) — obie konwencje są poprawne. Klient "
                 "sprawdza POSTĘP przez POLLING tego adresu (albo webhook), a odpowiedź monitora "
                 "niesie stan — w toku, gotowe, błąd — i po zakończeniu link do utworzonego zasobu. "
                 "Warto dodać `Retry-After` z sugerowanym odstępem."
             ),
             expect="202 + id operacji (Location lub treść); polling monitora; link do zasobu.")
]


def fill() -> None:
    register(_T)
