# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-pandas-czyszczenie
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
"""dane-pandas-czyszczenie — pandas: czyszczenie danych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="dane-pandas-czyszczenie", domain="dane", level=3, lang="pl",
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
    df = pd.DataFrame({
        'imie': ['Fil', 'Gaj', None, 'Iga', 'Iga'],
        'wiek': ['30,00', '100,0', '41', '22', '22'],
        'miasto': [None, 'Łódź', 'Opole', 'Sopot', 'Sopot'],
    })
    out = clean(df)
    assert out['wiek'].tolist() == [30, 100, 41, 22, 22], out['wiek'].tolist()
    assert out['miasto'].tolist() == ['brak', 'Łódź', 'Opole', 'Sopot', 'Sopot'], out['miasto'].tolist()
    assert out['imie'].isna().tolist() == [False, False, True, False, False], out['imie'].tolist()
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
        expect="""
import pandas as pd

def clean(df):
    df = df.copy()
    df['wiek'] = pd.to_numeric(df['wiek'].astype('string').str.replace(',', '.', regex=False), errors='coerce')
    df = df.dropna(subset=['wiek'])
    df['wiek'] = df['wiek'].astype(int)
    df['miasto'] = df['miasto'].fillna('brak')
    return df.reset_index(drop=True)
""",
    )
]


def fill() -> None:
    register(_T)
