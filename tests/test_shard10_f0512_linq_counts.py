"""Regresja F0512: cs-u-linq-lazy — N+(N+1) wywołań predykatu.

Dwa wyliczenia to nie dwa wywołania: predykat liczy się na element przy
każdym Count. Stare „dwa razy" zbijane strażnikiem do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-u-linq-lazy")
OLD = ("Predykat wykona się DWA RAZY — raz na każde wyliczenie (Count()), bo LINQ jest "
       "odroczone (deferred execution). A i b mogą się różnić, bo zmienił się stan źródła. "
       "ToList() materializuje wynik (bufor), a wykryć to można licznikiem w predykacie "
       "albo profilowaniem.")
GOOD = ("Dwa wyliczenia zapytania, ale predykat dla każdego elementu: N+(N+1) wywołań, "
        "bo LINQ odroczone (deferred). A i b różnią się bo zmienił się stan źródła. "
        "ToList() materializuje (bufor). Wykrycie: licznik w lambda albo miniprofiler.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stare_dwa_razy_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3


def test_per_element_przechodzi():
    assert _evaluate(TASK, GOOD)[0] == 1.0
