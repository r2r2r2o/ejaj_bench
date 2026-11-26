"""test_0883_eta_odporna_na_pojedyncze_odstajace_zadanie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_eta_odporna_na_pojedyncze_odstajace_zadanie():
    """Jedno wolne zadanie nie może poczwórnie wydłużyć prognozy.

    Wada #33 (zmierzona na rejestrze 1786 zadań): model idealnie zgodny z planem
    (2 s na jednostkę kosztu), po JEDNYM 300-sekundowym zadaniu (zacinający się
    serwer, timeout, kompilacja w tle) podnosił ETA z **140 do 583 minut (×4,2)**.

    Powód: `s_per_unit` liczone było jako `suma_czasów / suma_kosztów` — sumy
    skumulowane nie mają żadnej odporności na wartości odstające. Docstring
    obiecywał wygładzanie „średnią wykładniczą `alpha=0.25`", ale tej średniej
    **w kodzie nie było**.

    Warunki, które muszą być spełnione jednocześnie:
      * pojedyncze odstające NIE rusza prognozy,
      * seria wolniejszych zadań JĄ rusza (inaczej ETA przestałaby być użyteczna).
    """
    from localbench.plan import EtaModel
    from localbench.tasks import get_tasks

    et = EtaModel.build(get_tasks())
    wagi = list(et.remaining)
    assert len(wagi) == 1786

    # 30 zadań dokładnie zgodnych z modelem kosztu
    for i in range(30):
        et.update(wagi[i], 2.0 * wagi[i])
    przed = et.eta_s()
    assert przed is not None

    # JEDNO zadanie 10× wolniejsze niż wynika z modelu
    et.update(wagi[30], 2.0 * wagi[30] * 10 + 250)
    po = et.eta_s()
    assert po / przed < 1.20, (f"jedno odstające zadanie podniosło ETA "
                               f"{przed / 60:.1f} -> {po / 60:.1f} min ({po / przed:.2f}x)")

    # ale seria wolnych zadań MUSI podnieść prognozę
    for i in range(31, 61):
        et.update(wagi[i], 8.0 * wagi[i])
    assert et.eta_s() > przed * 1.5, "ETA nie reaguje na realne spowolnienie modelu"

    # ten sam problem na poziomie „zostało”: koszt spoza planu nie może zjadać
    # cudzego zadania (wcześniej `idx = 0` usuwało pierwszy lepszy koszt)
    et2 = EtaModel.build(get_tasks(keys=["mat-rownanie", "kod-fizzbuzz", "llm-tokenizacja"]))
    n0 = len(et2.remaining)
    et2.update(99.9, 5.0)                 # koszt, którego w planie nie ma
    assert len(et2.remaining) == n0, "koszt spoza planu zjadł cudze zadanie"

