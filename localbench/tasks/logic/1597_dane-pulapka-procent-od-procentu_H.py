# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-pulapka-procent-od-procentu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""dane-pulapka-procent-od-procentu — Analiza danych: punkt procentowy vs procent

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-pulapka-procent-od-procentu", domain="dane", level=4,
             title="Analiza danych: punkt procentowy vs procent",
             prompt=("Bezrobocie wzrosło z 4% do 5%. Minister mówi: „wzrost o 1%”. Opozycja: "
                     "„wzrost o 25%”. Kto ma rację? Wyjaśnij różnicę i podaj obie liczby poprawnie."),
             max_tokens=450,
             evaluator=must_have([
                 [["punkt procentow", "punktu procentow", "p.p.", "pp."]],
                 [["1 punkt", "o 1 punkt", "jeden punkt"]],
                 [["25", "25%"]],
                 [["wzgledn", "względn", "relatywn", "bezwzgledn", "bezwzględn"]],
             ]),
             expect="Obaj mówią o czym innym i obaj mają rację. Wzrost o 1 PUNKT PROCENTOWY "
                    "(4% → 5%) to wzrost WZGLĘDNY o 25% ((5−4)/4). Minister powinien powiedzieć "
                    "„o 1 punkt procentowy”, opozycja „o 25% więcej bezrobotnych”.",
             solution="Wzrost z 4% do 5% to 1 punkt procentowy (bezwzględnie) i 25% (względnie, "
                      "bo 1/4 = 25%). Minister mówiąc „1%” popełnia błąd jednostek — powinien "
                      "powiedzieć „1 punkt procentowy”. Opozycja podaje wzrost względny, "
                      "który jest poprawny, ale brzmi dramatyczniej.")
]


def fill() -> None:
    register(_T)
