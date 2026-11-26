"""test_0918_pokrycie_liczy_sie_wzgledem_wybranych_zadan — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_pokrycie_liczy_sie_wzgledem_wybranych_zadan():
    """Wada #72: 30 z 100 ocenionych raportowało pokrycie 90,91%.

    Wybrano 100 zadań, model odpowiedział na 30, potem padły 3 odpowiedzi i
    pętla się przerwała. `expected_tasks` liczyło się jako „ocenione + błędy”,
    czyli 33 — a 67 zadań, których NIGDY NIE WYSŁANO, znikało z rachunku.
    Bramka pokrycia w raporcie ma próg 90%, więc taki przebieg przechodził
    jako pełnowartościowy.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench import quality
    from localbench.tasks import get_tasks

    klucze = [t.key for t in get_tasks()][:100]

    class Settings:
        temperature = 0.2
        seed = 1
        answer_chars = 600
        max_tokens_cap = 2400
        continue_on_errors = False

    class Model:
        served_model_name = "m"

    class Klient:
        n = 0

        def chat(self, *a, **kw):
            Klient.n += 1
            if Klient.n > 30:
                raise quality.LLMError("serwer padl")

            class R:
                text = "odpowiedz"
                out_tokens = 1
                prompt_tokens = 1
                decode_tps = 1.0
                ttft_s = 0.1
                wall_s = 0.1
                finish_reason = "stop"
                usage = {}
                reasoning = ""
            return R()

    out = quality.run_quality(Klient(), Model(), Settings(), keys=klucze,
                              concurrency=1, progress=False, shuffle=False)
    assert out["planned_tasks"] == 100, out["planned_tasks"]
    assert out["expected_tasks"] == 100, out["expected_tasks"]
    assert out["answered_tasks"] == 30, out["answered_tasks"]
    assert out["coverage_pct"] == 30.0, out["coverage_pct"]
    assert out["not_sent_tasks"] == 67, out["not_sent_tasks"]

