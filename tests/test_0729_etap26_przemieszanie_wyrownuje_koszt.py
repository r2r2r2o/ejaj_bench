"""test_0729_etap26_przemieszanie_wyrownuje_koszt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap26_przemieszanie_wyrownuje_koszt():
    """Po przemieszaniu koszt w każdym oknie przebiegu ma być podobny."""
    from localbench.plan import interleave, spread_score, task_cost
    from localbench.tasks import all_tasks

    ts = all_tasks()
    plan = interleave(ts, seed=42)

    # ta sama liczba zadań, ten sam zbiór — nic nie zginęło po drodze
    assert len(plan) == len(ts)
    assert [t.key for t in sorted(plan, key=lambda x: x.key)] == \
           [t.key for t in sorted(ts, key=lambda x: x.key)]

    # nierówność kosztu w oknach MUSI spaść
    przed, po = spread_score(ts), spread_score(plan)
    assert po < przed, f"przemieszanie nie wyrównało kosztu: {przed:.2f} → {po:.2f}"

    # Okna (fragmenty po 1/10 przebiegu) mają mieć zbliżony koszt.
    # UWAGA: 716/71 = 10 pełnych okien + resztka 6 zadań — resztkę pomijamy,
    # bo z definicji jest krótsza (inaczej test mierzy długość okna, nie równość).
    wagi = [task_cost(t) for t in plan]
    okno = max(1, len(wagi) // 10)
    sumy = [sum(wagi[i:i + okno]) for i in range(0, len(wagi) - okno + 1, okno)]
    assert len(sumy) >= 5, f"za mało okien do porównania: {len(sumy)}"
    rozrzut = (max(sumy) - min(sumy)) / min(sumy)
    # w rejestrze było 125%; cel: poniżej 25% (zmierzone 6%)
    assert rozrzut < 0.25, f"okna wciąż nierówne: {min(sumy):.1f}..{max(sumy):.1f} ({rozrzut:.0%})"

