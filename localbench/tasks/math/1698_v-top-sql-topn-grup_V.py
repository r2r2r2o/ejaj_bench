# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-sql-topn-grup
# verifier_kind=exec
# execution_requirement=always
# capability_group=bazy_orm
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
"""v-top-sql-topn-grup — SQL: top-2 wynagrodzenia w każdym dziale

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-sql-topn-grup", sql_ordered=True, domain="postgres", level=5,
             title="SQL: top-2 wynagrodzenia w każdym dziale",
             prompt=(
                 "W tabeli `prac(id, dzial, pensja)` wypisz dla KAŻDEGO działu dwa najwyższe "
                 "wynagrodzenia (kolumny: dzial, pensja), sortując po dziale i pensji malejąco. "
                 "Użyj funkcji okienkowej. Odpowiedz w bloku ```sql```."
             ),
             max_tokens=600,
             kind="sql",
             sql_setup=(
                 "CREATE TABLE prac(id INT, dzial TEXT, pensja INT);"
                 "INSERT INTO prac VALUES (1,'IT',9000),(2,'IT',8000),(3,'IT',7000),"
                 "(4,'HR',5000),(5,'HR',4000);"
             ),
             sql_expected=[("HR", 5000.0), ("HR", 4000.0), ("IT", 9000.0), ("IT", 8000.0)],
             sql_require_windows=True,
             # Bez remisów, bo polecenie nie ustala, jak je liczyć.
             sql_fixtures=((
                 "CREATE TABLE prac(id INT, dzial TEXT, pensja INT);"
                 "INSERT INTO prac VALUES (1,'QA',100),(2,'PR',300),(3,'PR',700),(4,'BI',10),"
                 "(5,'PR',500),(6,'BI',40),(7,'BI',20),(8,'BI',30);",
                 [("BI", 40), ("BI", 30), ("PR", 700), ("PR", 500), ("QA", 100)]),),
             tags=["sql"],
             expect="""```sql
SELECT dzial, pensja FROM (
  SELECT dzial, pensja,
         ROW_NUMBER() OVER (PARTITION BY dzial ORDER BY pensja DESC) AS rn
  FROM prac) t
WHERE rn <= 2
ORDER BY dzial, pensja DESC
```""",
             solution="SELECT dzial, pensja FROM (\n"
                      "  SELECT dzial, pensja,\n"
                      "         ROW_NUMBER() OVER (PARTITION BY dzial ORDER BY pensja DESC) AS rn\n"
                      "  FROM prac) t\n"
                      "WHERE rn <= 2\n"
                      "ORDER BY dzial, pensja DESC")
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
