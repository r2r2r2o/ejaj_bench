"""bash-u-bezpieczne-usuwanie — Bash: usuwanie plików bez samobójstwa (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-u-bezpieczne-usuwanie", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: usuwanie plików bez samobójstwa (ultra hard)",
             prompt=(
                 "Skrypt ma czyścić katalog z plików starszych niż 30 dni. Zaprojektuj go tak, "
                 "żeby nie dało się skasować niczego poza celem."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["-maxdepth", "maxdepth", "ogranicz", "tylko w tym katalogu", "bez podkatalog"],
                 ["mtime", "30 dni", "starsze", "newer", "czas"],
                 ["-print", "dry", "test", "symulacj", "najpierw pokaz", "sprawdz"],
                 ["zmienn", "quoted", "cytuj", "spacj", "null", "print0"],
                 ["zmienna", "nie ustawion", "unset", "set -u", ":?", "wymagaj", "walidacj"],
                 ["rm -rf", "rm -r", "ryzyk", "zabezpiecz", "guard"],
             ]),
             solution=(
                 "`find` z `-maxdepth 1` ogranicza do TEGO katalogu (bez schodzenia w "
                 "podkatalogi), `-mtime +30` wybiera STARSZE pliki, a `-print` w trybie DRY-RUN "
                 "pozwala najpierw zobaczyć, co poleci. Ścieżkę celu trzymać w ZMIENNEJ i "
                 "sprawdzać, czy jest ustawiona i niepusta (`:?` przy `set -u`), bo `rm -rf "
                 "\"$PUSTA\"/…` kasuje wszystko. Nazwy ze SPACJĄ obsłużyć przez `-print0` z "
                 "`xargs -0`/`while read -d ''` i CYTOWAĆ zmienne. Dopiero po weryfikacji "
                 "podmienić `-print` na `-delete`."
             ),
             expect="-maxdepth 1 + -mtime +30 + dry-run -print; waliduj zmienną, -print0, potem -delete.")
]


def fill() -> None:
    register(_T)
