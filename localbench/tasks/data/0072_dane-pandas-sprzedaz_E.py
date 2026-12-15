# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-pandas-sprzedaz
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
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
        key="dane-pandas-sprzedaz", domain="dane", level=2, lang="pl",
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
    assert out.index.name == 'region', out.index.name
    # karta 207: brakująca para region–produkt ma przychód 0, a nie NaN
    gaps = pd.DataFrame({'data': ['2024-01-01', '2024-01-02', '2024-01-03'],
                         'region': ['East', 'West', 'West'],
                         'produkt': ['plums', 'kiwis', 'kiwis'],
                         'sztuki': [2, 3, 1],
                         'cena_jedn': [4.0, 1.5, 2.0]})
    holes = revenue_by_region(gaps)
    assert holes.shape == (2, 2), holes.shape
    assert holes.loc['East', 'kiwis'] == 0, holes
    assert holes.loc['West', 'plums'] == 0, holes
    assert abs(holes.loc['West', 'kiwis'] - 6.5) < 1e-9, holes
    assert abs(holes.loc['East', 'plums'] - 8.0) < 1e-9, holes
    print('PASS')

_test()
""",
        solution="""
def revenue_by_region(df):
    df = df.copy()
    df['przychod'] = df['sztuki'] * df['cena_jedn']
    return df.pivot_table(index='region', columns='produkt', values='przychod', aggfunc='sum', fill_value=0)
""",
        expect="""
def revenue_by_region(df):
    df = df.copy()
    df['przychod'] = df['sztuki'] * df['cena_jedn']
    return df.pivot_table(index='region', columns='produkt', values='przychod', aggfunc='sum', fill_value=0)
""",
    )
]


def fill() -> None:
    register(_T)
