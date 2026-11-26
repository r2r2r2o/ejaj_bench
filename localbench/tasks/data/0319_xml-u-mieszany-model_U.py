"""xml-u-mieszany-model — XML: model mieszany i jego modelowanie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-u-mieszany-model", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: model mieszany i jego modelowanie (ultra hard)",
             prompt=(
                 "Potrzebujesz oznaczyć fragmenty tekstu (np. `<b>`, `<i>`) w akapitach. Jak "
                 "modelować to w XML i XSD, i co to robi z przetwarzaniem?"
             ),
             max_tokens=2000,
             evaluator=must_have([
                 ["mixed", "mixed=\"true\"", "mieszan", "model mieszany", "mixed"],
                 ["tekst i element", "tekstu i element", "przeplatan", "przeplata", "interlinia"],
                 ["text()", "węzły tekst", "wezly tekst", "in-order", "kolejno", "kolejność tekstu"],
                 ["sequence", "choice", "xs:choice", "wybór", "wybor", "naprzemien"],
                 ["normaliz", "whitespace", "białe znaki", "biale znaki", "spacj"],
                 ["nie można", "nie mozna", "utrudnion", "utrudnia", "komplikacj", "trudn"],
             ]),
             solution=(
                 "Model mieszany: w XSD `mixed=\"true\"` z `xs:choice` (np. `b|i|text`) powtarzanym, "
                 "co pozwala przeplatać tekst i elementy w dowolnej kolejności. W treści trzeba "
                 "czytać węzły `text()` i elementy W KOLEJNOŚCI dokumentu, bo znaczenie zależy od "
                 "interlinii (`<b>` na jednym słowie, nie na całym akapicie). Utrudnienia: białe "
                 "znaki i wcięcia stają się częścią treści (wymagają normalizacji), a mapowanie na "
                 "struktury typu „pole = string” nie działa — potrzebny jest model drzewiasty, co "
                 "komplikuje walidację i konwersję."
             ),
             expect="mixed=true + xs:choice + czytanie text() w kolejności; whitespace i model drzewiasty.")
]


def fill() -> None:
    register(_T)
