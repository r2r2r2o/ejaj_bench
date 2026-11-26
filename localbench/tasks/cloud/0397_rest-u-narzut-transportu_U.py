"""rest-u-narzut-transportu — REST: narzut przy wielu małych żądaniach

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="rest-u-narzut-transportu", domain="rest", difficulty=5,
             title="REST: narzut przy wielu małych żądaniach",
             prompt=(
                 "Klient i serwer wymieniają bardzo dużo małych żądań. Jakie mechanizmy warstwy "
                 "transportu i protokołu zmniejszą narzut i czego przy tym pilnować?"
             ),
             max_tokens=750,
             # F0494: multipleksing usuwa kolejkowanie warstwy HTTP, ale NIE TCP
             # head-of-line blocking — utrata pakietu stalluje wszystkie strumienie.
             evaluator=reject_specific_claim(must_have([
                 ["http/2", "http2", "multipleks"],
                 ["keep-alive", "połączen", "tcp"],
                 ["nagłówk", "hpack", "kompresj"],
                 ["batch", "grupowan", "bulk"],
                 ["timeout", "limit czasu", "backoff"],
                 ["head-of-line", "blokowan", "kolejk", "utrata pakietu", "strumie"],
             ]), ["nie blokuja", "nie blokuje innych", "bez kolejkowania",
                   "eliminuje blokowanie", "usuwa head-of-line", "koniec z head-of-line"]),
             solution=(
                 "Na poziomie transportu: trzymać połączenia (`keep-alive`) zamiast zrywać TCP/TLS "
                 "przy każdym żądaniu, a przy HTTP/2 włączyć MULTIPLEKSING — wiele żądań równolegle "
                 "po jednym połączeniu, co usuwa kolejkowanie WARSTWY HTTP. Nagłówki kompresuje "
                 "HPACK, co przy dużym wolumenie małymi żądaniami daje realny zysk. Na poziomie "
                 "API: BATCH (grupowanie operacji w jedno żądanie) albo BULK. Czego pilnować: "
                 "TIMEOUT i BACKOFF przy ponowieniach, limit współbieżności, i świadomość, że "
                 "TCP HEAD-OF-LINE BLOCKING ZOSTAJE — utrata pakietu stalluje WSZYSTKIE STRUMIENIE "
                 "współdzielonego połączenia naraz, bo multipleksing nie usuwa współdzielonego "
                 "transportu."
             ),
             expect="keep-alive, HTTP/2 multipleks + HPACK, batch; timeout/backoff.")
]


def fill() -> None:
    register(_T)
