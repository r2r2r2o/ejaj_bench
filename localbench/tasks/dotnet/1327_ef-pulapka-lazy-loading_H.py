"""ef-pulapka-lazy-loading — EF Core: pułapka serializacji encji z nawigacją

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-pulapka-lazy-loading", domain="entityframework", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="EF Core: pułapka serializacji encji z nawigacją",
             prompt=("API zwraca `db.Zamowienia.ToList()` i kończy się błędem serializacji albo "
                     "ogromnym JSON-em. Wyjaśnij mechanizm, który prowadzi do zapętlenia grafów "
                     "obiektów, nazwij go i podaj dwa poprawne rozwiązania (jedno po stronie "
                     "zapytania, drugie po stronie modelu odpowiedzi)."),
             max_tokens=1000,
             evaluator=must_have([
                 [["nawigacj", "navigation", "wlasciwosc nawigacyjn", "referencj"]],
                 [["cykliczn", "cycle", "petl", "pętla", "object cycle"]],
                 [["dto", "projekcj", "select"]],
                 [["ignore", "jsonignore", "references", "asnotracking", "include"]],
             ]),
             expect="Encja ma nawigację zwrotną (Zamowienie → Klient → Zamowienia), więc serializator "
                    "wpada w cykl albo dociąga cały graf (lazy loading robi N+1). Rozwiązania: "
                    "projekcja do DTO (`Select(...)`), `AsNoTracking()` + jawne `Include`, albo "
                    "wyłączenie cykli/`[JsonIgnore]` — ale najczystsze jest DTO.",
             solution="Nawigacje tworzą cykl Zamowienie→Klient→Zamowienia; serializator się zapętla "
                      "lub dociąga cały graf. Najlepiej: projekcja do DTO (Select), ewentualnie "
                      "AsNoTracking + Include, a ReferenceHandler.IgnoreCycles / [JsonIgnore] "
                      "jako obejście.")
]


def fill() -> None:
    register(_T)
