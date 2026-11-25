"""Regresja F0541: TCP jest routowalny — intranet-only to KONFIGURACJA.

Nie mylić z potokiem nazwanym; ekspozycja zawsze za zgodą.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-v-binding-dobor")
NEG = (
    "Zasięg to decyzja wdrożeniowa: transport (binding, protokół, kanał, "
    "tcp/http) + sieć (siec, port, zapora, firewall, adres, dostęp). TCP jest "
    "routowalny; intranet-only to konfiguracja, nie protokół — nie mylić "
    "z potokiem nazwanym. Naprawa: autoryzowany przegląd, zewnętrznie wspierany "
    "protokół za zgodą, bezpieczeństwo (szyfrowanie, uwierzytelnienie, tls, "
    "certyfikat), klient zgodny — ewentualnie proxy/brama/pośrednik."
)


def test_f0541_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0541_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0


def test_f0541_deployment_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0541_solution_says_routowalny():
    assert "ROUTOWALNY" in (TASK.solution or "").upper()
