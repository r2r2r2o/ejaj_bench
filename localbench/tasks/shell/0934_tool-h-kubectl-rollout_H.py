# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-h-kubectl-rollout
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
"""tool-h-kubectl-rollout — Narzędzia: wdrożenie utknęło

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-h-kubectl-rollout", domain="narzedzia", level=4, tags=["edge", "statyczna"],
             title="Narzędzia: wdrożenie utknęło",
             prompt=(
                 "Po zmianie obrazu nowe pody nie wstają, a stare dalej działają. Opisz kolejność "
                 "diagnostyki i rolę sond."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["describe", "opis zasobu", "zdarzeni"],
                 ["log", "logi"],
                 ["probe", "sond", "readiness", "liveness"],
                 ["imagepull", "pull", "rejestr", "obraz"],
                 ["status", "rollout", "get"],
             ]),
             solution=(
                 "Kolejność: `rollout status` pokazuje, czy wdrożenie utknęło i na którym etapie; "
                 "`describe` poda ZDARZENIA z sekcji eventów (najczęściej błąd ciągnięcia obrazu "
                 "albo nieudane sondy); dopiero potem `log` nowego poda. Najczęstsza przyczyna po "
                 "stronie aplikacji to sonda gotowości — pod żyje, ale nigdy nie jest READY, więc "
                 "wdrożenie wstrzymuje się, a stare repliki zostają. Druga to brak dostępu do "
                 "REJESTRU lub zły tag OBRAZU. Trzecia: limit zasobów, przez który pod nie startuje."
             ),
             expect="""rollout status, describe (events), log; sonda gotowości blokuje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: imagepull, pull, rejestr, obraz.""")
]


def fill() -> None:
    register(_T)
