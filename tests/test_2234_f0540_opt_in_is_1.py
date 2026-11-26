"""test_2234_f0540_opt_in_is_1 — wyodrębnione z tests/test_shard10_f0540_opt_in.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-h-serializacja-typy")


NEG = (
    "O przejściu decyduje kontrakt danych i serializacja: jawne oznaczenie "
    "(atrybut, DataMember, adnotacja, deklaracja) — prywatny członek z opt-in "
    "też się serializuje (prywatn, pole, właściwość). Bez oznaczenia: domyślne "
    "pominięcie (null, pominiety, ignorowan). Sprawdź konfigurację serializatora."
)


def test_f0540_opt_in_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

