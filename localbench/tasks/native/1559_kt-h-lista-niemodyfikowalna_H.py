# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-h-lista-niemodyfikowalna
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
"""kt-h-lista-niemodyfikowalna — Kotlin: lista tylko do odczytu zmienia zawartość

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-h-lista-niemodyfikowalna", domain="kotlin", level=4,
             tags=["edge"],
             title="Kotlin: lista tylko do odczytu zmienia zawartość",
             prompt=(
                 "Funkcja zwraca kolekcję deklarowaną jako nieedytowalna, a wołający dodaje do "
                 "niej element i to działa. Wyjaśnij różnicę i jak zabezpieczyć zwracaną "
                 "kolekcję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["widok", "tylko do odczytu", "read only", "interfejs", "brak metod", "zestaw metod"],
                 ["rzutowan", "rzutowanie", "rzutowac", "cast", "rzut"],
                 ["kopia", "kopi", "toList", "nowa kolekcja", "nowa lista", "niezmienn", "niemutowaln"],
                 ["referencj", "ta sama instancja", "wskazuje", "ten sam obiekt", "ta sama lista"],
             ]),
             solution=(
                 "Deklaracja tylko do ODCZYTU to WIDOK na kolekcję — ogranicza ZESTAW METOD "
                 "widocznych przez interfejs, ale nie zmienia obiektu pod spodem. Kto ma "
                 "REFERENCJĘ do oryginału (albo zrobi RZUTOWANIE na typ edytowalny), ten "
                 "dodaje elementy, a zwrócony WIDOK je pokaże — to wciąż TA SAMA INSTANCJA. "
                 "Zabezpieczenie: zwracać KOPIĘ (toList) albo kolekcję NIEZMIENNĄ, która nie ma "
                 "edytowalnego odpowiednika. Uwaga: kopiowanie chroni przed mutacją, ale nie "
                 "przed mutacją obiektów w środku — te też muszą być niezmienne."
             ),
             expect="Widok ogranicza metody, nie obiekt; rzutowanie albo referencja omija. Zwracać kopię.")
]


def fill() -> None:
    register(_T)
