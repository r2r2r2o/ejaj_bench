# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-v-kolejka-duplikaty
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""azure-v-kolejka-duplikaty — Azure: komunikat z kolejki przetworzony dwa razy

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-v-kolejka-duplikaty", domain="azure", level=5,
             tags=["statyczna"],
             title="Azure: komunikat z kolejki przetworzony dwa razy",
             prompt=(
                 "Konsument odbiera komunikat z kolejki i wykonuje operację, ale ta sama "
                 "operacja zostaje wykonana dwukrotnie. Wyjaśnij, dlaczego gwarancja dostawy "
                 "na tym nie kończy problemu, i jak uczynić przetwarzanie bezpiecznym."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["co najmniej raz", "at-least-once", "przynajmniej raz", "dokładnie raz", "dokladnie raz"],
                 ["potwierdzen", "ack", "usunięc", "usuniec", "widocznośc", "widocznosc", "lease", "dzierżaw"],
                 ["ponown", "po timeoucie", "konsument padł", "padl", "restart", "przerw"],
                 ["idempotentn", "idempotencj", "klucz", "deduplikacj", "dwa razy ten sam"],
             ]),
             solution=(
                 "Kolejka daje dostawę CO NAJMNIEJ RAZ (at-least-once), nie DOKŁADNIE RAZ. "
                 "Duplikat powstaje, gdy konsument wykonał pracę, ale PADŁ (lub przekroczył "
                 "okno WIDOCZNOŚCI/lease) przed POTWIERDZENIEM i USUNIĘCIEM komunikatu — "
                 "wtedy komunikat wraca i jest przetwarzany PONOWNIE. Gwarancji nie da się "
                 "naprawić po stronie kolejki; trzeba uczynić operację IDEMPOTENTNĄ: klucz "
                 "DEDUPLIKACJI (identyfikator komunikatu) zapisywany razem z efektem, "
                 "warunkowy zapis „wstaw jeśli nie istnieje”, a dla efektów zewnętrznych — "
                 "klucz idempotentności przekazywany do usługi docelowej."
             ),
             expect="""At-least-once: brak potwierdzenia po awarii; idempotencja i klucz deduplikacji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ponown, po timeoucie, konsument padł, padl, restart, przerw.""")
]


def fill() -> None:
    register(_T)
