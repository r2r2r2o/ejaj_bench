"""test_0734_etap26_wyrownane_fale_przy_jobs — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap26_wyrownane_fale_przy_jobs():
    """Przy `--jobs N` N zadań idzie NARAZ — ich SUMA musi być podobna.

    W rejestrze fale wahały się 962-1843% (tanie zadania z jednej dziedziny
    obok siebie, blok C/C++ na końcu). Plan ma to zmniejszyć dla N >= 4;
    przy N=2 dwa zadania z natury różnią się kosztem 0,5-9,7, więc tam
    poprawa jest mniejsza i nie stawiamy twardego progu.
    """
    from localbench.plan import interleave, task_cost
    from localbench.tasks import all_tasks

    def rozrzut_fal(lista, N):
        fal = len(lista) // N
        sumy = [sum(task_cost(lista[i * N + j]) for j in range(N)) for i in range(fal)]
        return (max(sumy) - min(sumy)) / min(sumy)

    rejestr = all_tasks()
    plan = interleave(rejestr, seed=42)

    for N in (4, 8):
        przed = rozrzut_fal(rejestr, N)
        po = rozrzut_fal(plan, N)
        assert po < przed / 2, f"--jobs {N}: brak poprawy ({przed:.0%} → {po:.0%})"
        assert po < 5.0, f"--jobs {N}: fale wciąż bardzo nierówne ({po:.0%})"

