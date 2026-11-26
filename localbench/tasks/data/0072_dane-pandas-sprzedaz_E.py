"""dane-pandas-sprzedaz — pandas: przychód i pivot

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

SALES_CSV = """data,region,produkt,sztuki,cena_jedn
2024-01-05,North,apples,10,2.5
2024-01-06,South,apples,4,2.5
2024-01-07,North,pears,7,3.0
2024-02-01,South,pears,3,3.0
2024-02-11,North,apples,6,2.8
2024-03-02,South,apples,9,2.8
"""

_T: list[Task] = [
    Task(
        key="dane-pandas-sprzedaz", domain="dane", difficulty=2, lang="pl",
        title="pandas: przychód i pivot",
        prompt=(
            "Plik `sales.csv` ma kolumny: data, region, produkt, sztuki, cena_jedn.\n"
            "Napisz `revenue_by_region(df)` zwracające DataFrame: indeks `region`, kolumny = produkty, "
            "wartości = suma przychodu (sztuki * cena_jedn), brakujące wypełnij 0.\n"
            "Zwróć tylko kod w bloku ```python."
        ),
        max_tokens=1000, kind="code",
        data_files={"sales.csv": SALES_CSV},
        test_code="""
import pandas as pd

def _test():
    df = pd.read_csv('sales.csv')
    out = revenue_by_region(df)
    assert out.shape == (2, 2), out.shape
    assert abs(out.loc['North', 'apples'] - (10*2.5 + 6*2.8)) < 1e-9, out
    assert abs(out.loc['South', 'pears'] - 9.0) < 1e-9, out
    assert abs(out.loc['South', 'apples'] - (4*2.5 + 9*2.8)) < 1e-9, out
    assert out.loc['North', 'pears'] == 7 * 3.0
    print('PASS')

_test()
""",
        solution="""
def revenue_by_region(df):
    df = df.copy()
    df['przychod'] = df['sztuki'] * df['cena_jedn']
    return df.pivot_table(index='region', columns='produkt', values='przychod', aggfunc='sum', fill_value=0)
""",
        expect="North apples 41.8, South apples 35.2",
    )
]


def fill() -> None:
    register(_T)
