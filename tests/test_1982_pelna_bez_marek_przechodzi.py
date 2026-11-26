"""test_1982_pelna_bez_marek_przechodzi — wyodrębnione z tests/test_shard10_f0480_no_parser_brands.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-h-duplikaty-kluczy")


def test_pelna_bez_marek_przechodzi():
    odp = ("Typowy parser zatrzyma tylko jedną wartość — zwykle wygrywa ostatni duplikat. "
           "To nie jest gwarantowane przez specyfikację: różne implementacje dają różne wyniki, "
           "co zabija interoperacyjność. Duplikatów nie wolno produkować, a przy odbiorze "
           "trzeba je wykrywać i odrzucać dokument.")
    assert _evaluate(TASK, odp)[0] == 1.0

