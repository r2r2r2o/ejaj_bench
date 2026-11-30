# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-blame-log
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
"""git-blame-log — Git: kto zmienił linię

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-blame-log", domain="git", level=2, lang="pl", title="Git: kto zmienił linię",
         prompt=("W pliku `a.txt` linia 1 została zmieniona. Podaj polecenia, które wskażą autora tej zmiany "
                 "oraz commit, w którym linia powstała, wraz z krótkim hashem i datą. Dwa polecenia w ```bash."),
         max_tokens=550,
         evaluator=kw([("blame", ["git blame"]), ("-l lub -L 1", ["-l", "-l 1", "-l1", "-sl", "-lsl"]),
                       ("log -p/-S", ["git log", "-p", "--oneline", "-s", "-l"]),
                       ("hash+data", ["--date", "-h", "--pretty", "short", "abbrev", "date", "data", "format", "iso",
                                        "git blame", "git log", "%h", "%ad", "-L"])]),
         expect="git blame -L 1,1 a.txt oraz git log -p -L 1,1:a.txt (albo git log -S 'zmieniona treść' --oneline)")
]


def fill() -> None:
    register(_T)
