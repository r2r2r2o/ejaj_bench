# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-h-prywatny-punkt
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
"""azure-h-prywatny-punkt — Azure: usługa zarządzana nie jest widoczna z sieci prywatnej

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-prywatny-punkt", domain="azure", level=3,
             tags=["statyczna"],
             title="Azure: usługa zarządzana nie jest widoczna z sieci prywatnej",
             prompt=(
                 "Aplikacja w sieci wirtualnej ma łączyć się z usługą zarządzaną, ale ruch "
                 "wychodzi na adres publiczny i jest blokowany. Wyjaśnij, co trzeba zestawić "
                 "i jak nazwa usługi ma trafiać w nowe miejsce."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["prywatn", "private endpoint", "private link", "punkt końcow", "punkt koncow"],
                 ["podsie", "subnet", "delegow", "wstrzyknięt", "wstrzyknie"],
                 ["strefa", "dns", "zone", "rozstrzyg", "rozwiązan", "rozwiazan"],
                 ["publiczn", "wyłącz", "wylacz", "zablokuj", "firewall", "ogranicz"],
             ]),
             solution=(
                 "Trzeba zestawić PRYWATNY PUNKT KOŃCOWY (private endpoint), który wstawia "
                 "kartę sieciową usługi do wybranej PODSIECI — wtedy ruch idzie po adresie "
                 "prywatnym, a nie publicznym. Nazwa przestaje jednak rozwiązywać się sama: "
                 "trzeba podpiąć PRYWATNĄ STREFĘ DNS, żeby nazwa usługi wskazywała adres "
                 "prywatny. Dopiero potem warto WYŁĄCZYĆ dostęp publiczny, bo inaczej jest "
                 "furtka obok całej konstrukcji. Uwaga na kolejność: bez wpisu DNS aplikacja "
                 "dalej pójdzie na adres publiczny i uzna, że nic nie zmieniono."
             ),
             expect="Private endpoint w podsieci + prywatna strefa DNS; potem wyłączyć dostęp publiczny.")
]


def fill() -> None:
    register(_T)
