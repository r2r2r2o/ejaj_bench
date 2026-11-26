"""test_2048_bez_relay_czesciowo — wyodrębnione z tests/test_shard10_f0493_outbox_no_alternatives.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-u-outbox")


def test_bez_relay_czesciowo():
    # Konwencja F0439: proporcjonalnie — 4/5 to 0.8.
    odp = "Outbox: zapis atomowy w transakcji, dostarczanie at-least-once z duplikatami i lag."
    assert _evaluate(TASK, odp)[0] == 0.8

