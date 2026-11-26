"""ef-podstawy — Entity Framework Core: DbContext i DbSet (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.static_eval import must_have

def _ef_no_tracking(text: str, reference: str = "") -> tuple[float, str]:
    grade = must_have(["dbcontext", "dbset", ["tracking", "śledzen", "change tracker"],
                       ["tylko do odczytu", "read-only", "odczyt", "bez zapisu"],
                       ["pamięc", "alokacj", "przechowywania wpisów"]])
    score, detail = grade(text, reference)
    body = text or ""
    per_query = re.search(r"(?i)\bAsNoTracking(?:WithIdentityResolution)?\b", body)
    configured = re.search(r"(?i)\b(?:QueryTrackingBehavior\s*\.\s*NoTracking(?:WithIdentityResolution)?\b|"
                           r"UseQueryTrackingBehavior\s*\(\s*NoTracking(?:WithIdentityResolution)?\s*\))", body)
    if not (per_query or configured):
        return min(score, 0.5), "brak nazwy metody wyłączającej śledzenie | " + detail
    return score, detail

_T: list[Task] = [
    Task(key="ef-podstawy", domain="entityframework", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Entity Framework Core: DbContext i DbSet (banalne)",
             prompt=("Wyjaśnij rolę obiektu sesji w EF Core oraz różnicę między domyślnym trybem "
                     "pracy a jego wyłączeniem dla zapytań. Podaj metodę, która to wyłącza, i "
                     "wskaż przypadek, w którym warto jej użyć — uzasadnij kosztem pamięci."),
             max_tokens=900,
             evaluator=_ef_no_tracking,
             expect="DbContext to sesja pracy z bazą: DbSety, śledzenie zmian, transakcje, zapis "
                    "przez SaveChanges. Domyślnie encje są śledzone (ChangeTracker), a "
                    "`AsNoTracking()` wyłącza śledzenie — szybsze i lżejsze zapytania tylko do "
                    "odczytu, bez możliwości zapisu zmian przez SaveChanges.",
             solution="DbContext = jednostka pracy: DbSety, ChangeTracker, transakcje i SaveChanges. "
                      "AsNoTracking() wyłącza śledzenie zmian — używaj w zapytaniach tylko do "
                      "odczytu (szybciej, mniej pamięci, brak zapisu).")
]


def fill() -> None:
    register(_T)
