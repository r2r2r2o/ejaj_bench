# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-h-replikacja-a-odczyt-po-przelaczeniu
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
"""azure-h-replikacja-a-odczyt-po-przelaczeniu — Azure: odzyskiwanie danych po awarii regionu (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-replikacja-a-odczyt-po-przelaczeniu", domain="azure",
             level=4, tags=["edge", "statyczna"],
             title="Azure: odzyskiwanie danych po awarii regionu (H)",
             prompt=("Aplikacja używa dysku zarządzanego Azure i konta Storage GRS. "
                     "Po awarii regionu przełączono ruch do innego regionu, lecz brakuje części plików. "
                     "Wyjaśnij osobno ograniczenia obu zasobów i wskaż plan odtworzenia."),
             max_tokens=950,
             evaluator=must_have([
                 ["lrs", "zrs"], ["asynchroniczn", "async", "opóźnien", "opoznien", "lag"],
                 ["failover", "przełączen", "przelaczen"],
                 ["kopia", "kopii", "backup", "site recovery", "snapshot"], ["rpo", "utrac", "brak ostatnich"]
             ]),
             solution=("Dyski zarządzane mają redundancję LRS lub ZRS, a nie tryb GRS; "
                       "odtworzenie w innym regionie wymaga osobnej usługi, np. Site Recovery "
                       "lub kopii zapasowej. Konto Storage GRS replikuje między regionami "
                       "asynchronicznie: failover może utracić ostatnie zapisy (RPO). "
                       "Replikacja nie zastępuje backupu; przetestuj odtworzenie i RPO/RTO."),
             expect="Managed disks: LRS/ZRS, nie GRS; odtworzenie przez kopię lub Site Recovery. "
                    "Storage GRS: asynchroniczne, failover i możliwa utrata danych (RPO); test backupu.")
]


def fill() -> None:
    register(_T)
