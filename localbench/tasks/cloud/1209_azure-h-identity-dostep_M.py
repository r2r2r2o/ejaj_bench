# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-h-identity-dostep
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
"""azure-h-identity-dostep — Azure: aplikacja widzi magazyn, choć nikt jej nie dawał dostępu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-identity-dostep", domain="azure", level=3,
             tags=["statyczna"],
             title="Azure: aplikacja widzi magazyn, choć nikt jej nie dawał dostępu",
             prompt=(
                 "Funkcja w chmurze czyta dane z magazynu obiektowego, choć nie ma żadnego "
                 "klucza w konfiguracji ani w sekretach. Dostęp działa. Wyjaśnij, skąd bierze "
                 "się uprawnienie i dlaczego ten sam kod przestaje działać w innym miejscu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["tożsamość", "tozsamosc", "managed identity", "tożsamość zarządzan", "identity"],
                 ["przydzielon", "przypisan", "role", "przydział", "assignment"],
                 ["token", "poświadczen", "poswiadczen", "credential", "wystawc", "metadata"],
                 ["środowisk", "srodowisk", "lokaln", "poza chmurą", "poza chmura", "nie działa"],
             ]),
             solution=(
                 "Uprawnienie pochodzi z TOŻSAMOŚCI ZARZĄDZANEJ (managed identity) — platforma "
                 "PRZYPISUJE usłudze tożsamość i wydaje jej TOKEN, a dostęp wynika z PRZYDZIAŁU "
                 "ROLI na zasobie, nie z żadnego klucza w kodzie. Token trafia do procesu przez "
                 "lokalny punkt METADANYCH, więc kod nie ma żadnego sekretu. Poza chmurą, np. na "
                 "stacji roboczej, tego punktu nie ma i tożsamości nikt nie nadał — dlatego ten "
                 "sam kod ŻĄDA POŚWIADCZEŃ z innego ŚRODOWISKA i dostaje odmowę."
             ),
             expect="Tożsamość zarządzana wydaje token przez punkt metadanych; lokalnie nie ma przypisanej roli.")
]


def fill() -> None:
    register(_T)
