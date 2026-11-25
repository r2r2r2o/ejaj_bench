"""Regresja F0538: wybór bindingu po protokole/kliencie, nie po rankingu.

Bez superlatywu „najszybszy”; netTcp szybki przy zgodnych klientach .NET.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-bindingi")
NEG = (
    "basicHttpBinding: interoperacyjność (SOAP 1.1, WS-I), konfigurowalne "
    "bezpieczeństwo; wsHttpBinding: WS-* z niezawodnością i bezpieczeństwem "
    "(SOAP 1.2); netTcpBinding: binarny TCP do sieci wewnętrznej (intranet), "
    "szybki przy zgodnych klientach .NET. Wybór po protokole i kliencie, "
    "nie po rankingu."
)


def test_f0538_ref_is_1():
    assert _evaluate(TASK, TASK.expect or "")[0] == 1.0


def test_f0538_prompt_capped():
    # Prompt wymienia 3 nazwy (3/7), ale zero cech: < 2/3.
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0538_defensive_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0538_names_required():
    assert _evaluate(TASK, "Są trzy bindingi http i tcp do wyboru.")[0] <= 0.5
