"""postgres-h-indeks-nieuzywany — PostgreSQL: indeks jest, a zapytanie i tak skanuje tabelę (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-h-indeks-nieuzywany", domain="postgres", difficulty=3,
             tags=["edge"],
             title="PostgreSQL: indeks jest, a zapytanie i tak skanuje tabelę (H)",
             prompt=(
                 "Kolumna ma indeks B-tree, ale `EXPLAIN ANALYZE` pokazuje Seq Scan. Wyjaśnij "
                 "najczęstsze powody, dla których planner go nie używa — także te, w których "
                 "zapytanie wygląda poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["funkcj", "opakowan", "wyrażen", "wyrazen", "cast", "rzutowan", "nie zachowuje"],
                 ["selektywn", "selectivity", "statystyk", "analyze", "mało wierszy", "malo wierszy"],
                 ["typ", "varchar", "text", "int", "bigint", "niezgodn", "niezgodnos"],
                 ["like", "ilike", "collation", "locale", "wzorca", "wzor"],
                 ["koszt", "opłacal", "oplacal", "seq scan tańsz", "tańsz", "tansz", "planner"],
             ]),
             solution=(
                 "Przy niskiej SELEKTYWNOŚCI lub małej tabeli koszt Seq Scan może być "
                 "niższy niż dostęp przez indeks; nieaktualne STATYSTYKI mogą pogarszać "
                 "szacunki. FUNKCJA na kolumnie, np. lower(kol), może wymagać indeksu "
                 "wyrażeniowego; niezgodny operator, operator class lub TYP też może "
                 "uniemożliwić dopasowanie. Nie każde rzutowanie szkodzi: varchar i text "
                 "są binarnie zgodne i samo kol::text nie wyklucza zwykłego indeksu na varchar. "
                 "LIKE z początkowym wildcardem albo niezgodne COLLATION też mogą mieć "
                 "znaczenie. Sprawdź EXPLAIN ANALYZE, selektywność, statystyki i rzeczywisty "
                 "operator; kwalifikowalność indeksu nie oznacza, że planista uzna go za tańszy."
             ),
             expect="Funkcja/wyrażenie na kolumnie, niezgodne typy, niska selektywność, "
                    "nieaktualne statystyki, LIKE z wiodącym wildcardem.")
]


def fill() -> None:
    register(_T)
