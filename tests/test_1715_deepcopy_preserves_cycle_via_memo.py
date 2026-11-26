"""test_1715_deepcopy_preserves_cycle_via_memo — wyodrębnione z tests/test_shard09_f0419_deepcopy_memo.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy

def test_deepcopy_preserves_cycle_via_memo():
    cyc = [1, 2]
    cyc.append(cyc)
    cp = copy.deepcopy(cyc)
    assert cp is not cyc and cp[2] is cp and cp[:2] == [1, 2]

