# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-grep-c
# verifier_kind=consistency
# execution_requirement=always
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
"""linux-grep-c — Linux: liczba pasujących linii

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-grep-c", domain="linux", level=2, lang="pl",
         title="Linux: liczba pasujących linii",
         prompt=("Jak policzyć w `app.log` linie zaczynające się od `ERROR`? Podaj polecenie i wyjaśnij "
                 "znaczenie `^`. Format: blok ```bash."),
         max_tokens=650,
         evaluator=kw([("grep", ["grep -c", "grep --count", "grep -c '^error'", "grep -c \"^error\""]),
                       ("kotwica", ["początek", "poczatek", "początku", "poczatku", "anchor", "kotwic"])]),
         expect="```bash\ngrep -c '^ERROR' app.log   # ^ = początek linii\n```")
]


def fill() -> None:
    register(_T)
