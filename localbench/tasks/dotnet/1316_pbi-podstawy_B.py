"""pbi-podstawy — Power BI: tryby import vs DirectQuery (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

def _pbi_podstawy(text: str, _reference: str = "") -> tuple[float, str]:
    # F0516: decyzja dla historii to sedno pytania — jej brak tnie do 0.5.
    body = (text or "").lower()
    out = must_have([
        [["import"]],
        [["directquery", "direct query"]],
        [["szybk", "wydajn", "pamiec", "cache", "swiezy", "aktualn", "odswiez"]],
        [["rozmiar", "limit", "obciaz", "obciąż", "zrodl", "źródl"]],
        [["wybierz import", "wybór importu", "wybor importu", "import dla historii",
          "import dla historycznych", "rekomenduję import", "rekomenduje import",
          "stawiam na import", "decyzja: import", "proponuję import",
          "proponuje import"]],
    ])(text, _reference)
    decyzja = any(k in body for k in ("wybierz import", "wybór importu", "wybor importu",
                                      "import dla historii", "import dla historycznych",
                                      "rekomenduję import", "rekomenduje import",
                                      "stawiam na import", "decyzja: import",
                                      "proponuję import", "proponuje import"))
    if not decyzja:
        return min(out[0], 0.5), out[1] + " | brak decyzji dla historii"
    return out

_T: list[Task] = [
    Task(key="pbi-podstawy", domain="powerbi", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Power BI: tryby import vs DirectQuery (banalne)",
             prompt=("Power BI oferuje dwa tryby pobierania danych: jeden kopiuje dane do modelu, "
                     "drugi odpytuje źródło na bieżąco. Podaj nazwy obu trybów, po jednej zalecie "
                     "i jednej wadzie każdego oraz wskaż, który wybrać dla danych historycznych "
                     "o dużym wolumenie."),
             max_tokens=350,
             # F0516: prompt żąda DECYZJI dla historii — sam opis trybów nie wystarcza.
             evaluator=_pbi_podstawy,
             expect="Import: dane skopiowane do modelu, szybkie zapytania, ale trzeba odświeżać i "
                    "obowiązuje limit rozmiaru modelu. DirectQuery: zapytania lecą do źródła na "
                    "bieżąco (świeże dane, bez kopii), ale wolniejsze i obciąża źródło.",
             solution="Import: kopia w modelu → bardzo szybko, ale trzeba odświeżać i jest limit "
                      "rozmiaru. DirectQuery: dane na bieżąco ze źródła, ale każde kliknięcie to "
                      "zapytanie do źródła — wolniej i obciąża bazę. Dla dużych danych "
                      "historycznych wybierz Import — o ile kompresja, dostęp i pojemność "
                      "na to pozwalają; sam wolumen nie przesądza.")
]


def fill() -> None:
    register(_T)
