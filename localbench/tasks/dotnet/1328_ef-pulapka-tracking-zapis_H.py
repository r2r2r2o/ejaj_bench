"""ef-pulapka-tracking-zapis — EF Core: pułapka AsNoTracking i brak zapisu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-pulapka-tracking-zapis", domain="entityframework", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="EF Core: pułapka AsNoTracking i brak zapisu",
             prompt=("Po dodaniu `AsNoTracking()` do zapytania zmiany przestały się zapisywać. "
                     "Dlaczego? Jak poprawnie aktualizować encję w takim scenariuszu (API)?"),
             max_tokens=1000,
             # F0404: ponowne pobranie ŚLEDZONĄ ścieżką to pełnoprawne lekarstwo —
             # grupa remediów przyjmuje też wariant requery, nie tylko Update/Attach.
             evaluator=must_have([
                 [["asnotracking"]],
                 [["changetracker", "change tracker", "sledzen", "śledzen", "nie jest sledz"]],
                 [["update", "attach", "modify", "entry", "pobierz encję", "pobierz encje",
                   "pobierz ponownie", "bez asnotracking", "sledzon", "zwykł",
                   "tracking query"]],
                 [["savechanges"]],
             ]),
             expect="`AsNoTracking()` zwraca encje nieśledzone, więc ChangeTracker nie widzi zmian i "
                    "`SaveChanges()` nic nie zapisuje. W API albo użyj zapytania śledzącego dla "
                    "operacji zapisu, albo `context.Update(encja)` / `Attach` + `EntityState.Modified` "
                    "przed `SaveChanges()`.",
             solution="AsNoTracking zwraca obiekty nieśledzone — ChangeTracker nie wykryje zmian, "
                      "SaveChanges nic nie zapisze. Rozwiązanie: dla zapisu pobierz encję bez "
                      "AsNoTracking albo `context.Update(entity)` (Attach + Modified) przed SaveChanges.")
]


def fill() -> None:
    register(_T)
