"""test_1691_row_copy_shares_nested_list_cells — wyodrębnione z tests/test_shard09_f0412_scalar_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'py-pulapka-plytka-kopia'


def test_row_copy_shares_nested_list_cells():
    # dokumentacja luki, która wymusiła zawężenie specyfikacji
    t = get_task(KEY)
    ns: dict = {}
    exec(t.solution or '', ns)
    orig = [[1, [9]], [3, 4]]
    kopia = ns['gleboka'](orig)
    kopia[0][1].append(99)
    assert orig[0][1] == [9, 99]

