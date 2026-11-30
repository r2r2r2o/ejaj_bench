# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-v-rozklad-danych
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ml-v-rozklad-danych — ML: model działa na danych ze stycznia, a nie z lipca

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-v-rozklad-danych", domain="ml", level=5,
             tags=["statyczna"],
             title="ML: model działa na danych ze stycznia, a nie z lipca",
             prompt=(
                 "Model wdrożony na danych historycznych przestaje działać po kilku miesiącach, "
                 "a dane docierające do niego wyglądają inaczej niż wtedy. Wyjaśnij rodzaje "
                 "takiego zjawiska i jak je monitorować."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["rozkład", "rozklad", "dystrybuant", "zmian", "przesunięc", "przesuniec", "drift"],
                 ["cech", "wejści", "wejsci", "predyktor", "kolumn", "atrybut"],
                 ["związek", "zwiazek", "relacj", "zależnośc", "zaleznosc", "wpływ", "wplyw", "koncept"],
                 ["monitor", "metryk", "porównuj", "porownuj", "statystyk", "okres", "próg", "prog", "alert"],
                 ["etykiet", "opóźnion", "opoznion", "sprzężeni", "sprzezeni", "feedback", "prawdziw"],
             ]),
             solution=(
                 "Wyróżnia się dwa zjawiska. (1) Zmiana ROZKŁADU CECH wejściowych: dane "
                 "wyglądają inaczej niż w czasie uczenia (inne przedziały, nowe kategorie), choć "
                 "ZWIĄZEK między cechami a wynikiem zostaje — model może się mylić, ale da się to "
                 "wykryć bez etykiet, porównując statystyki cech z wzorcem. (2) Zmiana samego "
                 "ZWIĄZKU (konceptu): zmieniło się zachowanie, które model odwzorowywał, więc "
                 "nawet te same dane znaczą co innego — tego nie widać bez ŚWIEŻYCH ETYKIET, "
                 "które zwykle nadchodzą z OPÓŹNIENIEM. Monitorowanie: śledzić rozkłady cech i "
                 "wyników z ustalonym progiem alarmowym, a dla jakości — mierzyć na "
                 "SPRZĘŻONYCH, później dostępnych etykietach i porównywać z wzorcem. Planowo: "
                 "harmonogram przeglądu i ponownego uczenia, nie „wdrożyliśmy i zapomnieliśmy”."
             ),
             expect="Drift cech i zmiana związku (konceptu); monitorować rozkłady, a jakość na opóźnionych etykietach.")
]


def fill() -> None:
    register(_T)
