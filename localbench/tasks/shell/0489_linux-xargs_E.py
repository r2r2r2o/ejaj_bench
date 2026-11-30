# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-xargs
# verifier_kind=consistency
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
"""linux-xargs — Linux: xargs bezpiecznie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-xargs", domain="linux", level=2, lang="pl", title="Linux: xargs bezpiecznie",
         prompt=("Dlaczego `find . -name '*.txt' | xargs rm` i `ls *.log | wc -l` są ryzykowne? "
                 "Podaj bezpieczne zamienniki (dwa polecenia)."),
         max_tokens=550,
         evaluator=kw([("xargs spacje/NUL", ["spacj", "null", "-0", "-null", "cudzysłow", "szczególn", "specjaln"]),
                       ("rm -rf ryzyko", ["pust", "-r", "przypadkow", "ryzyk", "bezpieczn"]),
                       ("find -exec", ["find", "-exec", "-delete", "-print0"]),
                       ("glob/wc", ["wc -c", "grep -c", "awk end", "-maxdepth"])]),
         expect="`ls | wc -l` psuje się przy pustym globie i nazwach ze znakami nowej linii — użyj `find ... -print0 | xargs -0` "
                "albo `find ... -exec rm -- {} +`; liczenie: `find . -maxdepth 1 -name '*.log' -type f -printf x | wc -c`.")
]


def fill() -> None:
    register(_T)
