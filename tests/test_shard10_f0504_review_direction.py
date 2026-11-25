"""Regresja F0504: cs-review — rady odwrotne nie punktują.

Liczyły się niezależne trafienia API-keywordów bez kierunku rady, więc
„dodaj więcej ToList / twórz DbContext ręcznie / włącz tracking" dawało
1.0. Problem liczy się tylko w parze z poprawką o właściwym kierunku.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-review")
REVERSED = ("1) Dodaj ToList() jeszcze wcześniej, żeby wszystko było w pamięci.\n"
            "2) Twórz AppDbContext ręcznie przez new — DI tylko spowalnia.\n"
            "3) Włącz śledzenie zmian (tracking), żeby EF pilnował encji.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_odwrotne_rady_nie_przechodza():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3


def test_dobra_odpowiedz_wlasnymi_slowami_przechodzi():
    odp = ("1) ToList pobiera całą tabelę do pamięci — przenieś filtr Where przed ToList, żeby filtrowała baza.\n"
           "2) Kontekst jest tworzony ręcznie zamiast przez kontener — wstrzyknij DbContext przez DI (scoped).\n"
           "3) Zbędne śledzenie encji — dodaj AsNoTracking do zapytania tylko do odczytu.")
    assert _evaluate(TASK, odp)[0] == 1.0
