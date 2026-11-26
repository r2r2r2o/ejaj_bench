"""csv-u-streaming-duzy-plik — CSV: 20 GB w strumieniu i agregacja (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.util import fold_diacritics
from localbench.static_eval import must_have

def _bounded_csv_eval(baza):
    import re
    from localbench.util import fold_diacritics
    def _ev(text: str, reference: str = "") -> tuple[float, str]:
        body = fold_diacritics((text or "").lower())
        disk = any(x in body for x in ("zewnetrzn", "na dysku", "dyskowej", "spill", "sqlite", "partycjon"))
        bound = bool(re.search(r"(?:ograniczon|limit|maksymaln).{0,70}(?:liczb|kardynaln).{0,40}(?:kontrah|klucz)", body))
        score, detail = baza(text, reference)
        if not (disk or bound):
            return min(score, 0.5), "brak sposobu ograniczenia pamięci agregacji po kluczach"
        return score, detail
    _ev.requires = baza.requires
    return _ev

_T: list[Task] = [
    Task(key="csv-u-streaming-duzy-plik", domain="csv", difficulty=5, tags=["statyczna"],
             title="CSV: 20 GB w strumieniu i agregacja (ultra hard)",
             prompt=(
                 "Masz plik CSV 20 GB i 4 GB RAM. Trzeba policzyć sumę i średnią po kolumnie "
                 "`kwota` oraz top 10 kontrahentów. Opisz rozwiązanie krok po kroku i wskaż, "
                 "gdzie łatwo o błąd."
             ),
             max_tokens=1200,
             evaluator=_bounded_csv_eval(must_have([
                 ['strumieniow', 'iterator', 'chunksize', 'partiami', 'kawałk'],
                 ['licznik', 'liczby rekord', 'liczba rekord'],
                 ['suma / licznik', 'sume przez liczbe', 'sumę przez liczbę', 'średnia z sumy'],
                 ['zewnętrzn', 'zewnetrzn', 'dysk', 'spill', 'partycjon', 'sqlite', 'ograniczon'],
                 ['top 10', 'heap', 'dziesięc', 'dziesiec'],
                 ['błąd', 'blad', 'brakuj', 'nie uśrednia', 'nie usrednia', 'wartości'],
             ])),
             solution=("Czytać CSV strumieniowo iteratorem; utrzymywać sumę i licznik, a średnią "
                       "wyliczyć jako suma / licznik. Nie uśredniać średnich z partii. Liczba "
                       "kontrahentów może być ogromna, więc słownik bez limitu nie gwarantuje "
                       "4 GB RAM. Użyj zewnętrznego sortowania po kluczu lub dyskowej agregacji "
                       "(np. SQLite z ograniczonym cache); strumieniowo sumuj każdą grupę, a "
                       "następnie utrzymuj kopiec top 10. Limituj bufory i kontroluj miejsce na "
                       "dysku, poprawność kwot oraz brakujące wartości."),
             expect="Strumień i suma / licznik; nieograniczony słownik może przekroczyć RAM. Dyskowa agregacja lub zewnętrzny sort oraz ograniczony kopiec top 10.")
]


def fill() -> None:
    register(_T)
