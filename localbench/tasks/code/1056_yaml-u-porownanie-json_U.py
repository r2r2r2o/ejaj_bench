"""yaml-u-porownanie-json — YAML: zamiana na JSON i utrata informacji (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-u-porownanie-json", domain="yaml", difficulty=5, tags=["statyczna"],
             title="YAML: zamiana na JSON i utrata informacji (ultra hard)",
             prompt=(
                 "Konwersja YAML → JSON → YAML gubi część rzeczy w konfiguracji. Wymień, co "
                 "przepada i dlaczego, oraz jak temu zaradzić."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["kotwic", "alias", "anchor", "&", "*"],
                 ["komentarz", "komentarze", "#", "comment"],
                 ["kolejno", "kolejność kluczy", "kolejnosci kluczy", "ordering", "zachowan"],
                 ["tag", "tagi", "typ niestandardow", "typ"],
                 ["wielolinijk", "styl", "blok", "|", "formatowan", "formatowanie"],
                 ["dokument", "wielu dokument", "---", "wielodokument"],
             ]),
             solution=(
                 "Przepada: KOTWICE i ALIASY (rozwiązują się do kopii — tracisz dziedziczenie), "
                 "KOMENTARZE (JSON ich nie ma), informacja o TAGACH i typach niestandardowych, "
                 "STYL zapisu (blok `|` vs złożony, wielolinijkowość) oraz podział na WIELE "
                 "DOKUMENTÓW (`---`), bo jeden plik JSON to jedna struktura. Zostaje KOLEJNOŚĆ "
                 "kluczy, ale tylko jeśli parser jej nie posortuje — w wielu narzędziach ginie i "
                 "to. Zaradzić można generując konfigurację z jednego źródła prawdy "
                 "(szablon/render) zamiast konwertować tam i z powrotem."
             ),
             expect="Giną kotwice, komentarze, tagi, styl i podział na dokumenty; renderuj z jednego źródła.")
]


def fill() -> None:
    register(_T)
