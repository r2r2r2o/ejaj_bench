"""Regresja F0505: cs-dotnet-pojecia — każdy kontrast w dobrą stronę.

Luźne dopasowania terminów dawały 1.0 przy wszystkich kierunkach
odwróconych. Każdy kontrast wymaga obu połów; odwrócenie tnie do 0.5.
Testowana zdolność: wyliczanie vs drzewo wyrażeń (nie stereotyp SQL).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-dotnet-pojecia")
REVERSED = ("struct to typ referencyjny (sterta), class to typ wartościowy (stos).\n"
            "IEnumerable tłumaczy drzewo wyrażeń na SQL, IQueryable wylicza dane w pamięci.\n"
            "ValueTask zawsze alokuje na stercie, Task unika alokacji.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_odwrocone_kontrasty_nie_przechodza():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3


def test_czesciowy_kontrast_czesciowo():
    odp = "struct to typ wartościowy na stosie, a class to typ referencyjny na stercie."
    assert _evaluate(TASK, odp)[0] == 1 / 3
