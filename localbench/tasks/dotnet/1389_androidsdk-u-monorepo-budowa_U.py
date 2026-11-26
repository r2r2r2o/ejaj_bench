"""androidsdk-u-monorepo-budowa — Android SDK: monorepo buduje wszystko przy każdej zmianie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-u-monorepo-budowa", domain="androidsdk", difficulty=5,
             tags=["statyczna"],
             title="Android SDK: monorepo buduje wszystko przy każdej zmianie",
             prompt=(
                 "W jednym repozytorium jest kilkanaście modułów Androida; zmiana w jednym "
                 "powoduje przebudowę wszystkich i pełny zestaw testów. Zaproponuj plan "
                 "ograniczenia pracy do zmienionego wycinka i wskaż, co może pójść nie tak."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zależnoś", "zaleznos", "graf", "dependency", "zależn"],
                 ["wpływu", "wplywu", "affected", "dotknięt", "dotkniet", "impact"],
                 ["pamięć podręczn", "pamiec podreczn", "cache", "zdaln", "remote", "bufor"],
                 ["wersjonowan", "wersjonowanie", "api", "kontrakt", "interfejs"],
                 ["ryzyk", "ryzyko", "nie tak", "pułapk", "pulapk", "fałszyw"],
             ]),
             solution=(
                 "Klucz to GRAF ZALEŻNOŚCI między modułami i liczenie ZBIORU DOTKNIĘTYCH "
                 "(affected) — narzędzie buduje tylko to, co zależy od zmienionego modułu. "
                 "Uzupełnienia: (1) PAMIĘĆ PODRĘCZNA — lokalna i ZDALNA (remote cache), żeby "
                 "nie przeliczać tych samych wejść; (2) WERSJONOWANIE API modułów: kontrakt "
                 "kompatybilny wstecz pozwala pomijać konsumentów; (3) konfiguracja zbudowana "
                 "deklaratywnie, bez logiki w skryptach, bo logika psuje trafność cache. Co "
                 "może pójść nie tak: FAŁSZYWIE POMINIĘTE zależności (ukryte przez konwencję "
                 "lub refleksję), nieaktualny cache po zmianie narzędzi oraz ROZJAZD wersji, "
                 "gdy moduły zaczynają żyć własnym rytmem — dlatego trzeba mieć nocną, pełną "
                 "budowę jako siatkę bezpieczeństwa."
             ),
             expect="Graf zależności i zbiór affected, cache lokalny/zdalny, wersjonowanie; ryzyko fałszywych pominięć.")
]


def fill() -> None:
    register(_T)
