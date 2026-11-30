# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=asp-ef-migration
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""asp-ef-migration — ASP.NET Core: EF Core + migracje

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _ef_migration(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Prompt wymienia „model", „relację" i „migrację", więc liczenie wystąpień tych
    # słów dawało punkty za przepisanie zadania. Sprawdzamy KONKRETNĄ implementację:
    # łańcuch HasMany(...).WithOne(...).HasForeignKey(...), nazwę klasy encji,
    # pełne polecenia `dotnet ef` oraz DbSet w kontekście.
    # F0510: sam łańcuch HasMany/WithOne nie wystarcza — liczy się KIERUNEK
    # (Customer ma wiele Invoices; FK na Invoice) oraz PEŁNE komendy z `dotnet ef`.
    ma_kierunek = (
        re.search(r"entity\s*<\s*customer\s*[^>]*>\s*\(\s*\)\s*\.hasmany", body) is not None
        or re.search(r"hasmany\s*\([^)]*invoice", body) is not None
        or ("customer" in body and "hasmany" in body
            and re.search(r"withone\s*\([^)]*(customer|invoice)", body) is not None
            and re.search(r"entity\s*<\s*invoice", body) is None)
    )
    odwrocona = re.search(r"entity\s*<\s*invoice\s*[^>]*>\s*\(\s*\)\s*\.hasmany", body) is not None
    checks = {
        "łańcuch relacji": (bool(re.search(r"hasmany\s*\([^)]*\)\s*\.?\s*withone\s*\(", body)) or
                            ("hasmany" in body and "withone" in body and "hasforeignkey" in body)),
        "kierunek Customer→Invoices": ma_kierunek and not odwrocona,
        "klasa Invoice": "class invoice" in body or "record invoice" in body,
        "DbSet": "dbset<invoice>" in body or "dbset<invoice>" in body.replace(" ", ""),
        "dotnet ef migrations add": "dotnet ef migrations add" in body,
        "dotnet ef database update": "dotnet ef database update" in body,
        "DbContext": "dbcontext" in body,
    }
    score = sum(checks.values()) / len(checks)
    if odwrocona or not ma_kierunek:
        score = min(score, 0.5)  # odwrócona relacja to sedno błędu
    if "migrations add" in body and "dotnet ef migrations add" not in body:
        score = min(score, 0.5)  # goły sufiks bez CLI
    if "database update" in body and "dotnet ef database update" not in body:
        score = min(score, 0.5)
    return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="asp-ef-migration", domain="csharp", level=3, lang="pl",
        title="ASP.NET Core: EF Core + migracje",
        prompt=(
            "Opisz w 4 krokach procedurę dodania encji `Invoice` z relacją 1-do-wielu do `Customer` "
            "w ASP.NET Core z EF Core: model, konfiguracja relacji, migracja, aktualizacja bazy. "
            "Podaj komendy `dotnet ef`."
        ),
        max_tokens=1150,
        evaluator=lambda text, _r=(""): _ef_migration(text),
        expect="""1) Dodaj klasy Invoice i Customer z właściwością CustomerId (klucz obcy): `public class Invoice { public int Id { get; set; } public int CustomerId { get; set; } public Customer Customer { get; set; } }` oraz DbSet w kontekście: `public DbSet<Invoice> Invoices => Set<Invoice>();` (klasa dziedziczy z DbContext). 2) Skonfiguruj relację w OnModelCreating: modelBuilder.Entity<Customer>().HasMany(c => c.Invoices).WithOne(i => i.Customer).HasForeignKey(i => i.CustomerId). 3) Utwórz migrację: `dotnet ef migrations add AddInvoice`. 4) Zastosuj: `dotnet ef database update`.""", solution=("1) Dodaj klasy Invoice i Customer z właściwością CustomerId (klucz obcy): "
                  "`public class Invoice { public int Id { get; set; } public int CustomerId { get; set; } "
                  "public Customer Customer { get; set; } }` oraz DbSet w kontekście: "
                  "`public DbSet<Invoice> Invoices => Set<Invoice>();` (klasa dziedziczy z DbContext). "
                  "2) Skonfiguruj relację w OnModelCreating: modelBuilder.Entity<Customer>().HasMany(c => c.Invoices)"
                  ".WithOne(i => i.Customer).HasForeignKey(i => i.CustomerId). "
                  "3) Utwórz migrację: `dotnet ef migrations add AddInvoice`. "
                  "4) Zastosuj: `dotnet ef database update`."),
    )
]


def fill() -> None:
    register(_T)
