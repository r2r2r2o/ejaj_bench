# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-v-procenty-nie-suma
# verifier_kind=rubric_judge
# execution_requirement=none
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""dane-v-procenty-nie-suma — Dane: procenty, które nie sumują się do stu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='dane-v-procenty-nie-suma', domain='dane',
             level=5,
             tags=[],
             title='Dane: procenty, które nie sumują się do stu (V)',
             prompt='Raport pokazuje udziały czterech kanałów sprzedaży, a po zaokrągleniu do liczb całkowitych suma wychodzi 99% albo 101%. Czy to błąd raportu, i jak to poprawnie rozwiązać?',
             max_tokens=950,
             evaluator=must_have([
                 ['zaokrągl', 'zaokragl', 'round', 'zaokrąglenie', 'zaokraglenie'],
                 ['nie jest błęd', 'nie jest bled', 'nie błąd', 'nie blad', 'poprawne', 'oczekiwan'],
                 ['największ', 'reszt', 'korekt', 'dolibr', 'resztę', 'reszte'],
                 ['100', 'stu procent', 'do stu', 'setk'],
             ]),
             solution="To NIE JEST BŁĄD raportu, tylko skutek ZAOKRĄGLANIA: każde z czterech udziałów zaokrągla się niezależnie, a suma zaokrągleń nie musi równać się 100. Poprawne rozwiązanie to korekta resztą (metoda największych reszt, Hare'a-Niemeyera): zaokrąglij w dół, policz, ile  brakuje do 100, i rozdziel brakujące jednostki tym kanałom, którym zaokrąglenie zabrało NAJWIĘKSZĄ resztę. Wtedy suma wynosi dokładnie sto procent, a żaden udział nie różni się od prawdziwego o więcej niż jednostkę. Warto też oznaczyć w raporcie, że wartości są zaokrąglone, i nie liczyć procentów z już zaokrąglonych liczb, bo błąd się kumuluje.",
             expect="""To NIE JEST BŁĄD raportu, tylko skutek ZAOKRĄGLANIA: każde z czterech udziałów zaokrągla się niezależnie, a suma zaokrągleń nie musi równać się 100.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie jest błęd, nie jest bled, nie błąd, nie blad, poprawne, oczekiwan, największ, reszt, korekt, dolibr, resztę, reszte.""")
]


def fill() -> None:
    register(_T)
