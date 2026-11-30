# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-suid
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""linux-suid — Pułapka: bit setuid

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-suid", domain="linux", level=4, lang="pl", tags=["edge"],
         title="Pułapka: bit setuid",
         prompt=("Co robi bit setuid na pliku wykonywalnym i dlaczego bywa niebezpieczny? "
                 "Podaj jeden przykład legalnego zastosowania. Format: trzy zdania."),
         max_tokens=400,
         evaluator=kw([("setuid", ["setuid", "suid", "właściciela", "wlasciciela", "uid właściciela",
                                   "uid wlasciciela"]),
                       ("ryzyko", ["eskalacj", "uprawnie", "root", "niebezpieczn", "podatno", "wykorzyst"]),
                       ("przykład", ["passwd", "sudo", "ping", "mount", "su "])]),
         expect="Program z setuid działa z uprawnieniami właściciela pliku (często roota) — błąd w nim "
                "pozwala na eskalację uprawnień. Przykład: `passwd` (musi pisać do /etc/shadow).")
]


def fill() -> None:
    register(_T)
