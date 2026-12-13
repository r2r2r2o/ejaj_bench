"""test_2000_teza_wszystkie_traca_nie_przechodzi — wyodrębnione z tests/test_shard10_f0484_safe_range.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-duze-liczby")


def test_teza_wszystkie_traca_nie_przechodzi():
    odp = ("To nie jest błąd serializacji: specyfikacja JSON nie rozróżnia liczb, a JS trzyma je "
           "jako double IEEE 754, gdzie wszystkie całkowite powyżej 2^53 tracą precyzję i się "
           "zaokrąglają. Rozwiązanie: identyfikatory jako string w cudzysłowach (ciąg znaków), "
           "konwersja na BigInt dopiero potem.")
    # Karta 79 core-v1: skala trzech części; fałszywa teza zeruje część „przyczyna”.
    assert _evaluate(TASK, odp)[0] < 1

