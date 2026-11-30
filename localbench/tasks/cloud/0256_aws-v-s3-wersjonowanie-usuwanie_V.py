# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-v-s3-wersjonowanie-usuwanie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""aws-v-s3-wersjonowanie-usuwanie — AWS: usunięte obiekty wciąż kosztują (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-v-s3-wersjonowanie-usuwanie", domain="aws", level=5, tags=["statyczna"],
             title="AWS: usunięte obiekty wciąż kosztują (very hard)",
             prompt=(
                 "Po „wyczyszczeniu” kubełka S3 rachunek się nie zmniejszył. Wyjaśnij, co się "
                 "stało i jak faktycznie usunąć dane."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersjonowanie", "wersj", "versioning"],
                 ["marker", "delete marker", "znacznik usunięcia", "znacznik usuniecia"],
                 ["poprzednie wersje", "starsze wersje", "wszystkie wersje", "historyczn"],
                 ["lifecycle", "cykl życia", "cykl zycia", "reguła", "regula"],
                 ["koszt", "place", "płacisz", "placi", "nadal"],
             ]),
             solution=(
                 "Kubełek ma włączone WERSJONOWANIE, więc „usunięcie” obiektu dopisało tylko "
                 "DELETE MARKER, a POPRZEDNIE WERSJE nadal leżą i są rozliczane. Trzeba usunąć "
                 "wszystkie wersje (i znaczniki) albo skonfigurować regułę LIFECYCLE, która "
                 "wyczyści stare wersje po N dniach. Dopiero wtedy KOSZT spadnie."
             ),
             expect="""Delete marker + stare wersje nadal płatne; usunąć wersje lub lifecycle.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: poprzednie wersje, starsze wersje, wszystkie wersje, historyczn.""")
]


def fill() -> None:
    register(_T)
