"""Analiza danych: pandas, SQL, statystyka praktyczna. Kod jest realnie uruchamiany."""
from __future__ import annotations

from . import Task, matches, number_is, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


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

SALES_CSV = """data,region,produkt,sztuki,cena_jedn
2024-01-05,North,apples,10,2.5
2024-01-06,South,apples,4,2.5
2024-01-07,North,pears,7,3.0
2024-02-01,South,pears,3,3.0
2024-02-11,North,apples,6,2.8
2024-03-02,South,apples,9,2.8
"""

_T += [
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
    ),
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
    ),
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
    ),
    Task(
        key="dane-sql-join", sql_ordered=True, domain="dane", difficulty=2, lang="pl",
        title="SQL: JOIN i agregacja",
        prompt=(
            "Baza SQLite ma tabele:\n"
            "`klienci(id, imie, miasto)` oraz `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz JEDNO zapytanie zwracające `imie` i `suma` (suma kwot zamówień) dla klientów, "
            "którzy mają co najmniej 2 zamówienia. Posortuj malejąco po `suma`.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=500, kind="sql",
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL, data TEXT);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'),(2,'Bob','Kraków'),(3,'Cyd','Gdańsk');
INSERT INTO zamowienia VALUES
 (1,1,100,'2024-01-01'),(2,1,250,'2024-02-01'),(3,2,50,'2024-01-05'),
 (4,1,30,'2024-03-01'),(5,2,70,'2024-04-01'),(6,3,500,'2024-05-01');
""",
        sql_expected=[("Ala", 380.0), ("Bob", 120.0)],
        solution="SELECT k.imie, SUM(z.kwota) AS suma\nFROM klienci k JOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.id, k.imie HAVING COUNT(*) >= 2\nORDER BY suma DESC;",
        expect="Ala 380, Bob 120",
    ),
    Task(
        key="dane-sql-grupowanie", domain="dane", difficulty=2, lang="pl",
        title="SQL: GROUP BY z filtrem HAVING",
        prompt=(
            "Tabele: `klienci(id, imie, miasto)` i `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz zapytanie zwracające `miasto` i `liczba_zamowien` (liczba zamówień w mieście) "
            "tylko dla miast z więcej niż 2 zamówieniami. Posortuj po `liczba_zamowien` malejąco.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=500, kind="sql",
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL, data TEXT);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'),(2,'Bob','Kraków'),(3,'Cyd','Gdańsk');
INSERT INTO zamowienia VALUES
 (1,1,100,'2024-01-01'),(2,1,250,'2024-02-01'),(3,2,50,'2024-01-05'),
 (4,1,30,'2024-03-01'),(5,2,70,'2024-04-01'),(6,3,500,'2024-05-01');
""",
        sql_expected=[("Warszawa", 3)],
        solution="SELECT k.miasto, COUNT(*) AS liczba_zamowien\nFROM klienci k JOIN zamowienia z ON z.klient_id = k.id\nGROUP BY k.miasto HAVING COUNT(*) > 2\nORDER BY liczba_zamowien DESC;",
        expect="Warszawa 3",
    ),
    Task(
        key="dane-sql-cte", domain="dane", difficulty=3, lang="pl",
        title="SQL: CTE + okno",
        prompt=(
            "Tabele: `klienci(id, imie, miasto)` i `zamowienia(id, klient_id, kwota, data)`.\n"
            "Napisz zapytanie zwracające `imie`, `data` i `kwota` NAJWIĘKSZEGO zamówienia każdego klienta.\n"
            "Zwróć tylko SQL w bloku ```sql."
        ),
        max_tokens=600, kind="sql",
        sql_setup="""
CREATE TABLE klienci (id INTEGER PRIMARY KEY, imie TEXT, miasto TEXT);
CREATE TABLE zamowienia (id INTEGER PRIMARY KEY, klient_id INTEGER, kwota REAL, data TEXT);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'),(2,'Bob','Kraków'),(3,'Cyd','Gdańsk');
INSERT INTO zamowienia VALUES
 (1,1,100,'2024-01-01'),(2,1,250,'2024-02-01'),(3,2,50,'2024-01-05'),
 (4,1,30,'2024-03-01'),(5,2,70,'2024-04-01'),(6,3,500,'2024-05-01');
""",
        sql_expected=[("Ala", "2024-02-01", 250.0), ("Bob", "2024-04-01", 70.0), ("Cyd", "2024-05-01", 500.0)],
        solution="WITH ranked AS (\n  SELECT z.klient_id, z.data, z.kwota,\n         ROW_NUMBER() OVER (PARTITION BY z.klient_id ORDER BY z.kwota DESC) AS rn\n  FROM zamowienia z\n)\nSELECT k.imie, r.data, r.kwota FROM ranked r JOIN klienci k ON k.id = r.klient_id WHERE r.rn = 1;",
        expect="Ala 250, Bob 70, Cyd 500",
    ),
    Task(
        key="dane-statystyka", domain="dane", difficulty=3, lang="pl",
        title="Statystyka: odchylenie i interpretacja",
        prompt=(
            "Dwa zespoły mają czasy realizacji (w dniach):\n"
            "A: 5, 5, 5, 5, 5\nB: 1, 3, 5, 7, 9\n"
            "(1) Podaj odchylenie standardowe (populacyjne) dla B z dokładnością do 2 miejsc.\n"
            "(2) Termin wynosi 5 dni; przekroczenie oznacza czas większy niż 5 dni. "
            "Który zespół częściej przekroczył ten termin w podanych danych i dlaczego (jedno zdanie)?\n"
            "Format: pierwsza linia `Odchylenie: X.XX`, potem uzasadnienie."
        ),
        max_tokens=400,
        # prompt: „podaj odchylenie … potem uzasadnienie” — sama liczba nie wystarcza
        evaluator=lambda text, _r="": _eval_sd_risk(text),
        expect="Odchylenie: 2.83\nZespół B przekroczył termin w 2 z 5 przypadków, a A w żadnym.",
    ),
    Task(
        key="dane-interpretacja", domain="dane", difficulty=3, lang="pl",
        title="Interpretacja wyników A/B",
        prompt=(
            "Test A/B: grupa A (n=1000) konwersja 10%, grupa B (n=1000) konwersja 11%. p-value = 0.15, przyjmij poziom istotności 0,05.\n"
            "Czy można stwierdzić, że B jest lepsze? Odpowiedz jednym zdaniem i podaj praktyczny wniosek.\n"
            "Musisz użyć słów: `istotność` oraz `większa próba` albo `brak podstaw`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_ab(text),
        expect=("Nie ma podstaw do uznania B za lepsze, bo różnica nie osiąga progu istotności statystycznej "
                "(p = 0,15 > 0,05); praktyczny wniosek: potrzeba większa próba, aby wykryć tak mały efekt."),
    ),
]



def _eval_sd_risk(text: str) -> tuple[float, str]:
    import re
    lines = (text or '').strip().splitlines()
    if lines and lines[0].strip().startswith('```'):
        lines = lines[1:]
        if lines and lines[-1].strip() == '```':
            lines = lines[:-1]
    first = lines[0] if lines else ''
    number = bool(re.fullmatch(r'\s*odchylenie\s*:\s*2[.,]8[12345]\s*', first, re.I))
    reasoning = ' '.join(lines[1:]).lower()
    team_b = bool(re.search(r'\b(?:zesp[oó]ł\s+)?b\b', reasoning))
    reason = any(x in reasoning for x in ('2 z 5', 'dwa z pięciu', 'dwa z pieciu', '2/5', '40%', '7 i 9', '7 oraz 9', 'dwóch przypad', 'dwoch przypad'))
    score = 0.5 * number + 0.5 * (team_b and reason)
    return score, f"odchylenie={number}, zespół B i uzasadnienie={team_b and reason}"

def _eval_ab(text: str) -> tuple[float, str]:
    import re
    body = (text or "").lower().replace('`', '')
    mentions_p = "istotn" in body
    correct_stance = bool(re.search(r"(?:brak|nie ma) podstaw (?:do|by|aby)|nie można stwierdzić|nie mozna stwierdzic|nie osiąga progu|nie osiagnal|nie została wykazana", body))
    next_step = any(x in body for x in ("potrzeba większa prób", "większej prób", "wiecej danych", "więcej danych", "więcej obserwacji", "wiecej obserwacji", "zebrać więcej", "zebrac wiecej", "dłuższ"))
    score = (0.2 * mentions_p + 0.4 * correct_stance + 0.4 * next_step)
    return score, f"istotność={mentions_p}, poprawny wniosek={correct_stance}, dalszy krok={next_step}"
