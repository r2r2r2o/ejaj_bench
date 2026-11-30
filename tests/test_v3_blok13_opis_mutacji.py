"""Regresje ograniczeń generowanych kontroli; bez wywołań evaluatorów."""
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec
from localbench.v3.verifiers import DefaultMutationSuite


def test_kontrola_moze_zachowac_nieobecna_w_pytaniu_poprawna_liczbe():
    spec = TaskSpec.from_task(get_task("dane-statystyka"))
    control, source = DefaultMutationSuite().negative_control(spec)
    assert source == "mutacja:podmiana-tokenu-odpowiedzi"
    assert "2.83" not in spec.prompt and "2.83" in spec.verifier_expected
    assert "2.83" in control
    assert "może zachować poprawne wartości" in DefaultMutationSuite.negative_control.__doc__


def test_kontrola_obca_nie_gwarantuje_zadanego_formatu():
    spec = TaskSpec.from_task(get_task("mat-kombinatoryka"))
    control, source = DefaultMutationSuite().negative_control(spec)
    assert "Podaj tylko liczbę" in spec.prompt
    assert source == "mutation-suite:obca" and not control.isdecimal()
    assert "nie gwarantuje formatu" in DefaultMutationSuite.negative_control.__doc__
