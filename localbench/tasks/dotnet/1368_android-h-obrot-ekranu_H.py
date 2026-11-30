# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-h-obrot-ekranu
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
"""android-h-obrot-ekranu — Android: obrót ekranu gubi stan

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-h-obrot-ekranu", domain="android", level=4,
             tags=["edge", "statyczna"],
             title="Android: obrót ekranu gubi stan",
             prompt=(
                 "Po obróceniu telefonu formularz jest pusty, choć użytkownik wpisał dane. "
                 "Wyjaśnij mechanizm i podaj dwa sposoby zachowania stanu."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["odtworz", "odtworzenie", "recreate", "rekreacj", "zniszcz"],
                 ["saveinstancestate", "onsaveinstancestate", "bundle"],
                 ["viewmodel", "view model", "przetrwa", "przetrwanie"],
                 ["configchanges", "konfiguracj", "orientation", "zablokow"],
             ]),
             solution=(
                 "Obrót to zmiana KONFIGURACJI, więc system ZNISZCZA i ODTWARZA Activity — pola "
                 "widoków startują od zera. Sposób pierwszy: zapisać stan w ONSAVEINSTANCESTATE "
                 "(BUNDLE) i odtworzyć w onCreate/onRestoreInstanceState; nadaje się do małych "
                 "danych. Sposób drugi: trzymać dane w VIEWMODEL, który PRZETRWA rekreację, i "
                 "obserwować je w widoku. Obejściem (nie zalecanym) jest CONFIGCHANGES w "
                 "manifeście, które w ogóle blokuje odtworzenie."
             ),
             expect="""Activity jest odtwarzana; Bundle albo ViewModel zachowują stan.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odtworz, odtworzenie, recreate, rekreacj, zniszcz, configchanges, konfiguracj, orientation, zablokow.""")
]


def fill() -> None:
    register(_T)
