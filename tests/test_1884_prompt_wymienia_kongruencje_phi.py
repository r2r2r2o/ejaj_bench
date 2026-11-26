"""test_1884_prompt_wymienia_kongruencje_phi — wyodrębnione z tests/test_shard10_f0461_congruence_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("crypto-rsa-pulapka-phi")


def test_prompt_wymienia_kongruencje_phi():
    assert "φ" in (TASK.prompt or "")

