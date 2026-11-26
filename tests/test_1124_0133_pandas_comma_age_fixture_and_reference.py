"""test_1124_0133_pandas_comma_age_fixture_and_reference — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0133_pandas_comma_age_fixture_and_reference():
    import pandas as pd
    from io import StringIO
    task = get_task('dane-pandas-czyszczenie')
    ns = {}
    exec(task.solution, ns)
    out = ns['clean'](pd.read_csv(StringIO(task.data_files['messy.csv'])))
    assert out['imie'].tolist() == ['Ala', 'Cyd', 'Eve']
    assert out['wiek'].tolist() == [30, 25, 40]
    old = pd.to_numeric(pd.read_csv(StringIO(task.data_files['messy.csv']))['wiek'], errors='coerce')
    assert pd.isna(old.iloc[0])

