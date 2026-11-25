"""Regresja F0412: gleboka() ma specyfikację dla komórek skalarnych.

Kopia wierszy dzieli zagnieżdżone komórki-listy, więc nieograniczone
'niezależna kopia listy list' było silniejsze niż implementacja. Po fixie
prompt mówi o macierzy liczb, a fixture sprawdza wartości i niemutowanie
wejścia w dziecku. Reszta znana: tożsamość wierszy jest nieobserwowalna
przez kodek danych RPC (list() też przechodzi) — patrz uwaga w rejestrze.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-pulapka-plytka-kopia'

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_prompt_scoped_to_numbers():
    assert 'liczb' in (get_task(KEY).prompt or '')

def test_mutating_input_rejected():
    t = get_task(KEY)
    bad = 'def gleboka(macierz):\n    macierz[0][0] = 0\n    return [list(w) for w in macierz]'
    assert _evaluate(t, bad)[0] == 0.0

def test_row_copy_shares_nested_list_cells():
    # dokumentacja luki, która wymusiła zawężenie specyfikacji
    t = get_task(KEY)
    ns: dict = {}
    exec(t.solution or '', ns)
    orig = [[1, [9]], [3, 4]]
    kopia = ns['gleboka'](orig)
    kopia[0][1].append(99)
    assert orig[0][1] == [9, 99]
