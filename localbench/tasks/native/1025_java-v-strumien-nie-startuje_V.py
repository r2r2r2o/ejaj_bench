# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-v-strumien-nie-startuje
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""java-v-strumien-nie-startuje — Java: strumień nic nie robi, dopóki nie poprosi się o wynik

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-v-strumien-nie-startuje", domain="java", level=5,
             title="Java: strumień nic nie robi, dopóki nie poprosi się o wynik",
             prompt=(
                 "Kod buduje potok operacji na kolekcji i nic się nie dzieje; po dodaniu jednej "
                 "linii wszystko rusza, ale wynik jest policzony dwa razy. Wyjaśnij mechanizm "
                 "i jak go używać świadomie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["leniw", "laz", "lazy", "odroczon", "nie wykonuje", "dopiero po"],
                 ["końcow", "koncow", "terminal", "zakończ", "zakoncz", "collect", "reduce", "foreach"],
                 ["jednorazow", "nie można użyć ponownie", "nie mozna uzyc ponownie", "zużyt", "zuzy"],
                 ["pośredni", "posredni", "intermediate", "chain", "łańcuch", "lancuch"],
             ]),
             solution=(
                 "Operacje POŚREDNIE (filtr, mapowanie, sortowanie) są LENIWE — tylko opisują "
                 "potok i nie ruszają danych. Praca zaczyna się dopiero przy operacji KOŃCOWEJ "
                 "(collect, reduce, forEach), która pobiera elementy. Dlatego sam potok nic nie "
                 "robi, a dodanie wypisania uruchamia całość. Drugi objaw wynika z tego samego: "
                 "strumień jest JEDNORAZOWY — po zużyciu nie wolno go użyć ponownie, więc "
                 "dwukrotne wywołanie operacji końcowej wymaga zbudowania potoku od nowa, inaczej "
                 "jest wyjątek. Przy powtarzalnych potrzebach lepiej zwrócić funkcję budującą "
                 "strumień niż sam strumień."
             ),
             expect="Operacje pośrednie są leniwe, startuje operacja końcowa; strumień jednorazowy.")
]


def fill() -> None:
    register(_T)
