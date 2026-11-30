# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-sql-mediana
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
"""u-top-sql-mediana — SQL: mediana bez funkcji okienkowych (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-sql-mediana", sql_forbid_windows=True, domain="postgres", level=6,
             title="SQL: mediana bez funkcji okienkowych (ekstremalne)",
             prompt=(
                 "W tabeli `pomiar(id INT, wartosc INT)` policz medianę kolumny `wartosc` "
                 "JEDNYM zapytaniem SELECT, bez funkcji okienkowych i bez `PERCENTILE_*`. "
                 "Zwróć jedną wartość. Odpowiedz w bloku ```sql```."
             ),
             max_tokens=800,
             kind="sql",
             sql_setup=(
                 "CREATE TABLE pomiar(id INT, wartosc INT);"
                 "INSERT INTO pomiar VALUES (1,10),(2,20),(3,30),(4,40),(5,100);"
             ),
             sql_expected=[(30.0,)],
             tags=["sql"],
             expect="""```sql
SELECT AVG(wartosc) FROM (SELECT wartosc FROM pomiar ORDER BY wartosc LIMIT 2 - (SELECT COUNT(*) FROM pomiar) % 2 OFFSET ((SELECT COUNT(*) FROM pomiar) - 1) / 2)
```""",
             solution="SELECT AVG(wartosc) FROM (SELECT wartosc FROM pomiar ORDER BY wartosc "
                      "LIMIT 2 - (SELECT COUNT(*) FROM pomiar) % 2 "
                      "OFFSET ((SELECT COUNT(*) FROM pomiar) - 1) / 2)")
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
