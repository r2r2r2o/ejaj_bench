"""test_0662_static_domains_have_wzorzec_and_reject_refusal — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_static_domains_have_wzorzec_and_reject_refusal():
    """Każde zadanie statyczne: wzorzec = 1.0, odmowa = 0.0."""
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    static_doms = ["powershell", "windbg", "winforms", "wpf", "wcf",
                   "azure", "gcp", "grpc", "olap", "hurtownia", "ml", "nuget", "yaml"]
    broken = []
    for d in static_doms:
        for t in get_tasks(domains=[d]):
            # `solution` to WZORZEC odpowiedzi (musi dać 1.0); `expect` to opis
            # dla człowieka („model powinien zauważyć, że...”) — nie jest odpowiedzią.
            # Wcześniej kolejność była odwrotna i zadania z samym `expect` dostawały 0.
            ref = t.solution or t.expect or ""
            score, _ = _evaluate(t, ref)
            refusal = max(_evaluate(t, w)[0] for w in ("Nie wiem.", "Nie potrafię.", ""))
            if score < 0.9 or refusal > 0.34:
                broken.append((t.key, score, refusal))
    assert not broken, broken

