"""ef-v-include-i-filtrowanie-nawigacji — EF Core: Include z filtrem daje niepełne dane (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-v-include-i-filtrowanie-nawigacji", domain="entityframework",
             difficulty=4, tags=["statyczna"],
             title="EF Core: Include z filtrem daje niepełne dane (V)",
             prompt=(
                 "Zapytanie:\n\n"
                 "```csharp\n"
                 "var wynik = db.Zamowienia\n"
                 "    .Include(z => z.Pozycje.Where(p => p.Aktywna))\n"
                 "    .ToList();\n"
                 "```\n\n"
                 # F0407: filtrowane Include WPROWADZIŁO dopiero EF Core 5 (w 3.x brak
                 # wsparcia); w nowszych wynik zależy od trackera (fixup / loaded).
                 "Kod nie kompiluje się z tym Where w wersji 3, a w nowszych kompiluje się "
                 "i zwraca mniej danych niż oczekiwano, choć filtr wygląda na poprawny. "
                 "Wyjaśnij oba zachowania i podaj właściwe rozwiązanie."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["filtrowan", "filtrowane include", "filtered include", "where w include"],
                 ["wprowadził", "wprowadzil", "wprowadzone w 5", "od wersji 5",
                  "dopiero 5", "dopiero w 5", "wersja 5 wprowadza", "nowość w wersji 5",
                  "ef core 5 wspiera", "3.x", "wersji 3", "starsze nie"],
                 ["projekcj", "select", "dto"],
                 ["całej kolekcji", "calej kolekcji", "całą kolekcj", "cala kolekcj",
                  "wszystkie pozycje"],
                 ["asnotracking", "splitquery", "podzapytanie", "osobne zapytanie", "dwa zapytania"],
             ]),
             solution=(
                 "Są dwie rzeczy naraz. Filtrowane Include (`Where` w `Include`) WPROWADZIŁO "
                 "dopiero EF Core 5 — w 3.x i starszych `Include` przyjmował tylko proste "
                 "wyrażenie nawigacji, więc filtr się nie kompilował (brak wsparcia, nie wina "
                 "składni). Nowsze wersje filtr tłumaczą, ale wynik zależy od TRACKERA: filtr "
                 "działa na poziomie ładowania CAŁEJ KOLEKCJI — jeśli ta sama encja jest już "
                 "śledzona (np. wcześniej pobrana), fixup może dołożyć niepasujące śledzone "
                 "wiersze albo uznać nawigację za załadowaną i pominąć doładowanie; stąd dane "
                 "inne niż oczekiwane. Właściwe rozwiązanie: PROJEKCJA do DTO (`Select` "
                 "z anonimowym typem) — filtr siedzi w SQL i nie zależy od stanu kontekstu. "
                 "Gdy projekcja jest niemożliwa, filtrowane Include świadomie "
                 "(z `AsNoTracking()` i `AsSplitQuery()` przy wielu kolekcjach) i nie łączyć "
                 "tego z wcześniej śledzonymi encjami. Reguła: Include służy do ładowania "
                 "CAŁYCH relacji, a filtrowanie danych to zadanie projekcji."
             ),
             expect="Filtrowane Include WPROWADZIŁO EF Core 5 (w 3.x brak); wynik zależy od "
                    "trackera; właściwie projekcja Select do DTO.")
]


def fill() -> None:
    register(_T)
