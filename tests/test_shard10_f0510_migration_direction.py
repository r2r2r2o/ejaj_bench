"""Regresja F0510: asp-ef-migration — kierunek relacji i pełne komendy.

Odwrócona relacja (Invoice.HasMany) z gołymi sufiksami komend dawała 1.0.
Wymagany kierunek Customer→Invoices i `dotnet ef` w komendach.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("asp-ef-migration")
REVERSED = ("1) Model: klasy Customer i Invoice, Invoice ma CustomerId i nawigację. "
            "DbSet<Invoice> w DbContext. 2) Relacja: "
            "modelBuilder.Entity<Invoice>().HasMany(i => i.Customers).WithOne(). "
            "3) Migracja: migrations add AddInvoice. 4) Baza: database update.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_odwrocona_nie_przechodzi():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3


def test_gole_sufiksy_nie_przechodza():
    odp = TASK.solution.replace("dotnet ef migrations add", "migrations add")
    assert _evaluate(TASK, odp)[0] < 2 / 3
