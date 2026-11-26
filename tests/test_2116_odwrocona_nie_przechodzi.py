"""test_2116_odwrocona_nie_przechodzi — wyodrębnione z tests/test_shard10_f0510_migration_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("asp-ef-migration")


REVERSED = ("1) Model: klasy Customer i Invoice, Invoice ma CustomerId i nawigację. "
            "DbSet<Invoice> w DbContext. 2) Relacja: "
            "modelBuilder.Entity<Invoice>().HasMany(i => i.Customers).WithOne(). "
            "3) Migracja: migrations add AddInvoice. 4) Baza: database update.")


def test_odwrocona_nie_przechodzi():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3

