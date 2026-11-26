"""olap-u-kostka-przyrostowa — OLAP: odświeżanie kostki bez pełnego przebudowania (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-u-kostka-przyrostowa", domain="olap", difficulty=5, tags=["statyczna"],
             title="OLAP: odświeżanie kostki bez pełnego przebudowania (ultra hard)",
             prompt=(
                 "Kostka OLAP ma 2 mld wierszy i przebudowa trwa 6 godzin. Nowe dane dochodzą co "
                 "godzinę. Zaprojektuj odświeżanie i wskaż ryzyka spójności."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["przyrostow", "inkremental", "incremental", "delty", "delta"],
                 ["partycj", "partycjonowanie", "zakres", "okres"],
                 ["agregacj", "preagregacj", "agregat"],
                 ["atomow", "transakcyjn", "przełącz", "przelacz", "swap", "wersjon"],
                 ["spóźnion", "spoznion", "późniejsz", "pozniejsz", "okno opóźnien", "okno opoznien"],
                 ["weryfikacj", "kontrol", "count", "suma kontrolna", "checksum"],
             ]),
             solution=(
                 "Odświeżanie PRZYROSTOWE na PARTYCJACH (np. dzień/miesiąc): dokładamy nowe "
                 "partycje i przeliczamy tylko dotknięte, a nowa wersja podmieniana jest ATOMOWO "
                 "(swap/transakcja) — bez 6-godzinnego okna. Preagregacje też aktualizujemy "
                 "przyrostowo. Ryzyka: dane spóźnione trafiają do już opublikowanych partycji "
                 "(potrzebne okno opóźnienia i okresowe przeliczanie), a rozjazd agregatów z "
                 "detalem trzeba łapać kontrolami (count/suma kontrolna) po każdej partii."
             ),
             expect="Partycje + atomowy swap + okno na spóźnione + kontrole count/checksum.")
]


def fill() -> None:
    register(_T)
