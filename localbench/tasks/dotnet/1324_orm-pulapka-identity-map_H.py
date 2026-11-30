# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-pulapka-identity-map
# verifier_kind=rubric_judge
# execution_requirement=none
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""orm-pulapka-identity-map — ORM: pułapka Identity Map i cache

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-pulapka-identity-map", domain="orm", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="ORM: pułapka Identity Map i cache",
             prompt=("Dwa zapytania w tej samej sesji ORM zwracają dokładnie ten sam obiekt "
                     "w pamięci dla tego samego rekordu. Wyjaśnij nazwę i zasadę działania wzorca, "
                     "który za to odpowiada, dlaczego dane „nie chcą się odświeżyć”, oraz jak to "
                     "obejść punktowo (bez wyłączania całego bufora)."),
             max_tokens=1000,
             evaluator=must_have([
                 [["identity map", "mapa tozsamosci", "tozsamosci", "tożsamości"]],
                 [["cache", "kesz", "pierwszego poziomu", "first level"]],
                 [["ten sam", "ta sama instancj", "tej samej instancj", "wspoldziel"]],
                 [["refresh", "expire", "nowa sesja", "cleare", "evict", "wyczysc"]],
             ]),
             expect="""Identity Map trzyma w kontekście sesji jeden obiekt na dany klucz — drugie zapytanie zwraca tę samą instancję z cache pierwszego poziomu, więc zmiany z bazy nie są widoczne. Obejście: `Refresh`/`Reload` encji, nowa sesja/kontekst, `Clear`/`Expire` cache albo projekcja wartości, gdy chcesz świeże dane.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ten sam, ta sama instancj, tej samej instancj, wspoldziel.""",
             solution="Identity Map gwarantuje jedną instancję na id w danym kontekście; ponowne "
                      "zapytanie trafia w cache pierwszego poziomu i zwraca ten sam obiekt bez "
                      "odświeżenia. Obejście: Refresh/Reload encji, nowy kontekst, wyczyszczenie "
                      "cache encji albo projekcja wartości.")
]


def fill() -> None:
    register(_T)
