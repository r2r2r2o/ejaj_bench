"""test_0787_sufit_max_tokens_nie_obcina_zadan — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
from localbench.tasks import TASKS
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sufit_max_tokens_nie_obcina_zadan():
    """`max_tokens_cap` musi być >= najwyższego `max_tokens` w rejestrze.

    Regresja z przebiegu 20261111-214702: cap wynosił 1024, a 286 zadań miało
    wyższy limit (mediana 1150) — `min(base, cap)` po cichu obcinał je do 1024,
    więc odpowiedzi urywały się w połowie uzasadnienia. W raporcie wyglądało to
    jak „model nie umiał”, a to był sufit konfiguracji.
    """
    from localbench.config import Settings
    from localbench.tasks import TASKS

    najwyzszy = max(t.max_tokens for t in TASKS)
    assert Settings().max_tokens_cap >= najwyzszy, (
        f"cap={Settings().max_tokens_cap} obcina zadania z limitem {najwyzszy}")

