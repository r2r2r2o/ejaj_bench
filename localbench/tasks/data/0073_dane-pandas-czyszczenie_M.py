"""dane-pandas-czyszczenie — pandas: czyszczenie danych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="dane-pandas-czyszczenie", domain="dane", difficulty=3, lang="pl",
        title="pandas: czyszczenie danych",
        prompt=(
            "Plik `messy.csv` ma kolumny `imie`, `wiek`, `miasto`. Wiek bywa pusty lub jako tekst z przecinkiem (np. 30,0); przyjmij, że niepuste poprawne wartości są całkowite. "
            "Napisz `clean(df)` zwracające DataFrame bez wierszy z brakującym wiekiem, z kolumną `wiek` jako int, "
            "a braki w `miasto` uzupełnione napisem `'brak'`.\n"
            "Zwróć tylko kod w bloku ```python."
        ),
        max_tokens=900, kind="code",
        data_files={
            "messy.csv": "imie,wiek,miasto\nAla,\"30,0\",Warszawa\nBob,,Kraków\nCyd,25,\nDee,nieznany,Gdańsk\nEve,40,Gdańsk\n"
        },
        test_code="""
import pandas as pd

def _test():
    df = pd.read_csv('messy.csv')
    out = clean(df)
    assert list(out['imie']) == ['Ala', 'Cyd', 'Eve'], out
    assert str(out['wiek'].dtype).startswith('int'), out['wiek'].dtype
    assert out['wiek'].tolist() == [30, 25, 40], out['wiek'].tolist()
    assert out['miasto'].tolist() == ['Warszawa', 'brak', 'Gdańsk'], out['miasto'].tolist()
    print('PASS')

_test()
""",
        solution="""
import pandas as pd

def clean(df):
    df = df.copy()
    df['wiek'] = pd.to_numeric(df['wiek'].astype('string').str.replace(',', '.', regex=False), errors='coerce')
    df = df.dropna(subset=['wiek'])
    df['wiek'] = df['wiek'].astype(int)
    df['miasto'] = df['miasto'].fillna('brak')
    return df.reset_index(drop=True)
""",
        expect="3 wiersze, wiek int, miasto bez NaN",
    )
]


def fill() -> None:
    register(_T)
