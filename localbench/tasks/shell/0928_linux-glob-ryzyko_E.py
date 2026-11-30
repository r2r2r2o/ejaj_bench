# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-glob-ryzyko
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""linux-glob-ryzyko — Pułapka: glob i rm

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-glob-ryzyko", domain="linux", level=2, lang="pl", tags=["edge"],
         title="Pułapka: glob i rm",
         prompt=("Dlaczego `rm *.log` bywa niebezpieczne, gdy katalog jest dokładnie określony przez "
                 "zmienną (np. `rm $DIR/*.log`)? Podaj bezpieczniejszy wariant. Format: dwa zdania + polecenie."),
         max_tokens=400,
         evaluator=kw([("pusta zmienna", ["pust", "nieustawion", "brak zmiennej", "set -u", "${dir:?",
                                          "cudzysłow", "cudzyslow", "glob"]),
                       ("bezpieczniej", ["find", "-delete", "-maxdepth", "nullglob", "test -d", "&& "])]),
         expect="Bez cudzysłowów i przy pustej zmiennej `$DIR` glob rozwinie się w katalog bieżący "
                "(albo w ścieżkę główną). Bezpieczniej: `${DIR:?brak}` w cudzysłowach albo "
                "`find \"$DIR\" -maxdepth 1 -type f -name '*.log' -delete`.")
]


def fill() -> None:
    register(_T)
