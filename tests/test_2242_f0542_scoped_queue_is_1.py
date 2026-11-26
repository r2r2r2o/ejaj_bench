"""test_2242_f0542_scoped_queue_is_1 — wyodrębnione z tests/test_shard10_f0542_scoped_queue.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-v-kolejka-niezawodna")


NEG = (
    "Niezawodność zależy od mechanizmu: trwałe kolejkowanie (kolejka, "
    "przechowywan, bufor) z ponownym (ponown) dostarczeniem i potwierdzeniem "
    "(potwierdzen, ack, gwarancja), wygaśnięcie i dead-letter; duplikaty "
    "(powtórzen, dwa razy) wymagają idempotentności po kluczu. Potwierdzenie "
    "kolejki to nie dowód przetwarzania biznesowego. Koszt: narzut, opóźnienie, "
    "złożoność, wydajność."
)


def test_f0542_scoped_queue_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

