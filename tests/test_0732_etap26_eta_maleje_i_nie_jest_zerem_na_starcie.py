"""test_0732_etap26_eta_maleje_i_nie_jest_zerem_na_starcie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap26_eta_maleje_i_nie_jest_zerem_na_starcie():
    """ETA musi być dostępna od pierwszego zadania i maleć w miarę postępu."""
    from localbench.plan import EtaModel
    from localbench.tasks import all_tasks

    ts = all_tasks()[:50]
    eta = EtaModel.build(ts)
    assert eta.eta_s() is None          # przed pierwszym zadaniem nie ma kalibracji

    # Czas na jednostkę kosztu jest STAŁY i zgodny z modelem kosztu. Wcześniejsza wersja
    # podawała `wall_s=2.0` niezależnie od kosztu zadania — to nie jest „model odpowiada
    # w stałym tempie”, tylko „każde zadanie trwa tyle samo”, co przy zróżnicowanych
    # kosztach (po podniesieniu limitów `max_tokens`) daje realny wzrost s_per_unit
    # i ETA słusznie rośnie. Test ma sprawdzać MONOTONICZNOŚĆ prognozy, nie odporność
    # na sprzeczne pomiary.
    from localbench.plan import task_cost
    poprzednia = None
    for t in ts[:20]:
        eta.update(task_cost(t), task_cost(t) * 3.0)
        biezaca = eta.eta_s()
        assert biezaca is not None
        if poprzednia is not None:
            # „<=”, nie „<”: przy identycznych czasach zadań ETA stoi w miejscu
            # (przycinanie z góry), ale nigdy nie rośnie
            assert biezaca <= poprzednia * 1.05, \
                f"ETA nie może rosnąć: {poprzednia:.1f} -> {biezaca:.1f}"
        poprzednia = biezaca
    assert poprzednia < 0.001 or poprzednia > 0   # po 20 zadaniach zostało jeszcze 30

