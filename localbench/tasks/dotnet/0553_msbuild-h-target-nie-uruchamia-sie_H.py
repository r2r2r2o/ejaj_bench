# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-h-target-nie-uruchamia-sie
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
"""msbuild-h-target-nie-uruchamia-sie — MSBuild: nowy cel nigdy nie zostaje wywołany

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-h-target-nie-uruchamia-sie", domain="msbuild", level=4,
             tags=["edge", "statyczna"],
             title="MSBuild: nowy cel nigdy nie zostaje wywołany",
             prompt=(
                 "Dodano cel z zadaniem kopiowania, ale podczas budowania nic się nie dzieje i "
                 "nie ma błędu. Wyjaśnij, jak system wie, co i kiedy uruchomić, i jak wpiąć "
                 "nowy krok."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["punkt", "hook", "beforetargets", "aftertargets", "zależnośc", "zaleznosc", "wpięt", "wpiet"],
                 ["cel główn", "cel glown", "domyśln", "domysln", "build", "default", "kolejnośc", "kolejnosc"],
                 ["warunek", "condition", "wykonuje się", "wykonuje sie", "pomij", "pomijan", "wejście", "wejscie", "wyjście"],
                 ["wywoł", "wywol", "lista", "zadanie", "depends", "uruchom"],
             ]),
             solution=(
                 "Cele nie uruchamiają się same — wykonuje się CEL GŁÓWNY (zwykle budowanie), a "
                 "on pociąga zależności. Nowy cel trzeba WPIĄĆ w istniejący łańcuch: przez "
                 "zależność (depends) albo przez PUNKTY zaczepienia przed/po wskazanym celu "
                 "(beforetargets/aftertargets). Drugi powód ciszy: WARUNEK celu albo "
                 "porównanie WEJŚĆ i WYJŚĆ mówi, że nic nie trzeba robić (przyrostowość), więc "
                 "zadanie jest POMIJANE bez błędu. Diagnostyka: wypisać kolejność wykonywanych "
                 "celów w dzienniku i sprawdzić, czy twój cel w ogóle jest WYWOŁANY. Trzecia "
                 "przyczyna: cel istnieje w pliku, który nie jest importowany."
             ),
             expect="Cele uruchamia cel główny; wpiąć przez depends/beforetargets, sprawdzić warunek i przyrostowość.")
]


def fill() -> None:
    register(_T)
