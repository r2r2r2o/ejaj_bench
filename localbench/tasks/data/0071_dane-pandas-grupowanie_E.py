"""dane-pandas-grupowanie — pandas: sprzedaż per miasto

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

CSV = """id,miasto,kategoria,sprzedaz,rabat
1,Warszawa,elektronika,1200,10
2,Kraków,elektronika,800,0
3,Warszawa,ksiazki,150,5
4,Gdańsk,elektronika,2400,15
5,Kraków,ksiazki,300,0
6,Warszawa,elektronika,950,10
7,Gdańsk,ksiazki,120,5
8,Kraków,odziez,500,20
9,Warszawa,odziez,700,0
10,Gdańsk,elektronika,1800,15
"""

_T: list[Task] = [
    Task(
        key="dane-pandas-grupowanie", domain="dane", difficulty=2, lang="pl",
        title="pandas: sprzedaż per miasto",
        prompt=(
            "Masz plik `sales.csv` z kolumnami: id, miasto, kategoria, sprzedaz, rabat.\n"
            "Napisz funkcję `sales_by_city(df)` zwracającą DataFrame z kolumnami `miasto` i `total` "
            "(suma sprzedaży), posortowaną malejąco po `total`, reset indeksu.\n"
            "Kod jest uruchamiany na prawdziwym pliku — zwróć tylko kod w bloku ```python."
        ),
        max_tokens=900, kind="code",
        data_files={"sales.csv": CSV},
        test_code="""
import pandas as pd

def _test():
    df = pd.read_csv('sales.csv')
    out = sales_by_city(df)
    assert list(out.columns) == ['miasto', 'total'], list(out.columns)
    assert len(out) == 3, out
    assert out['miasto'].tolist() == ['Gdańsk', 'Warszawa', 'Kraków'], out['miasto'].tolist()
    assert out['total'].tolist() == [4320, 3000, 1600], out['total'].tolist()
    print('PASS')

_test()
""",
        solution="""
def sales_by_city(df):
    out = df.groupby('miasto', as_index=False)['sprzedaz'].sum()
    out = out.rename(columns={'sprzedaz': 'total'}).sort_values('total', ascending=False)
    return out.reset_index(drop=True)
""",
        expect="Gdańsk 4320, Warszawa 3000, Kraków 1600",
    )
]


def fill() -> None:
    register(_T)
