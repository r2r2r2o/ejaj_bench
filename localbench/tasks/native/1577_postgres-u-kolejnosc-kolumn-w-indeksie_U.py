"""postgres-u-kolejnosc-kolumn-w-indeksie — PostgreSQL: indeks jest, a zajętość tabeli rośnie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="postgres-u-kolejnosc-kolumn-w-indeksie", domain="postgres",
             difficulty=5,
             title="PostgreSQL: indeks jest, a zajętość tabeli rośnie (U)",
             prompt=(
                 "Tabela ma indeks złożony na (status, data_utworzenia). Zapytanie filtruje po "
                 "samej `data_utworzenia` z zakresem i nie używa indeksu; pełny skan trwa coraz "
                 "dłużej, bo tabela rośnie. Zespół chce dodać drugi, identyczny indeks, tylko z "
                 "odwróconą kolejnością kolumn. Oceń ten pomysł i podaj lepsze rozwiązanie."
             ),
             max_tokens=1050,
             evaluator=reject_specific_claim(must_have([
                 ["pierwsz", "lewa", "lewy", "prefiks"],
                 ["może filtrować", "moze filtrowac", "może korzystać", "moze korzystac", "możliw", "mozliw", "pełn", "peln", "skip scan"],
                 ["drzew", "b-tree", "btree", "posortowan"],
                 ["dwa indeks", "dwóch indeks", "drog", "koszt zapisu", "koszty zapisu", "kosztem zapisu"],
                 ["częściow", "czesciow", "jeden indeks", "przeprojekt", "kolejnoś", "explain"],
             ]), [r"nie moze skorzystac z indeksu", r"indeks dziala tylko po lewym prefiksie"]),
             solution=(
                 "B-tree jest uporządkowane najpierw po pierwszej kolumnie. Lewy prefiks "
                 "wpływa na wydajność, nie na samą możliwość użycia: indeks (status, data_utworzenia) "
                 "może filtrować po samej dacie, ale może wymagać pełnego skanu indeksu, "
                 "a planista może wybrać skan tabeli. W PostgreSQL 18 możliwy jest skip scan, "
                 "jeśli jest opłacalny. Drugi indeks zwiększa koszty zapisu i zajmuje miejsce; "
                 "warto rozważyć jeden indeks na dacie lub zmianę kolejności kolumn zależnie "
                 "od pozostałych zapytań. Sprawdź selektywność, statystyki i EXPLAIN."
             ),
             expect="Lewy prefiks wpływa na efektywność B-tree, nie na samą możliwość użycia; dobór indeksu sprawdzić przez EXPLAIN.")
]


def fill() -> None:
    register(_T)
