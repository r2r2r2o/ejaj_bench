# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-u-objętość-tetraedru
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""vec-u-objętość-tetraedru — Wektory: objętość czworościanu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-u-objętość-tetraedru", domain="wektory", level=6, tags=["statyczna"],
             title="Wektory: objętość czworościanu (ultra hard)",
             prompt=(
                 "Jak policzyć objętość czworościanu rozpiętego na trzech wektorach z jednego "
                 "wierzchołka? Wyjaśnij związek z równoległościanem."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["1/6", "jedna szósta", "jednej szóstej", "szóst"],
                 ["1/3", "jedna trzecia", "trzecia"],
                 ["równoległościan", "rownolegloscian", "parallelepiped"],
                 ["iloczyn mieszany", "mieszany", "mieszanego"],
                 ["wyznacznik", "determinant"],
                 ["wartość bezwzględn", "wartosc bezwzgledn", "moduł", "modul"],
             ]),
             solution=(
                 "Objętość czworościanu to 1/6 WARTOŚCI BEZWZGLĘDNEJ ILOCZYNU MIESZANEGO trzech "
                 "wektorów: V = |a·(b×c)| / 6. Skąd: iloczyn mieszany daje objętość "
                 "RÓWNOLEGŁOŚCIANU, a czworościan ma objętość 1/3 graniastosłupa o tej samej "
                 "podstawie, co daje 1/6. Geometrycznie iloczyn mieszany to WYZNACZNIK macierzy "
                 "z wektorów w kolumnach, więc trzeba wziąć MODUŁ, żeby objętość była dodatnia."
             ),
             expect="""V = |a·(b×c)|/6 — szósta część równoległościanu; wyznacznik w module.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 1/3, jedna trzecia, trzecia, iloczyn mieszany, mieszany, mieszanego.""")
]


def fill() -> None:
    register(_T)
