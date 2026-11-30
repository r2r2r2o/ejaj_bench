# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-v-nazwane-grupy-zamiana
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rx-v-nazwane-grupy-zamiana — Regex: podmiana z nazwanymi grupami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-v-nazwane-grupy-zamiana", domain="regex", level=5,
             title="Regex: podmiana z nazwanymi grupami",
             prompt=(
                 "Trzeba zamienić kolejność dwóch fragmentów w każdym dopasowaniu, zachowując resztę "
                 "tekstu. Opisz mechanizm i różnice między językami."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["nazwan", "named", "imienn"],
                 ["odwołani", "backreference", "\\1", "$1"],
                 ["funkcj", "callback", "lambda", "closure"],
                 ["escapowan", "znaki specjaln", "dolar", "backslash"],
                 ["wszystkie", "globaln", "g ", "każde dopasowanie"],
             ]),
             solution=(
                 "Wzorzec obejmuje oba fragmenty, a w zamianie odwołujesz się do GRUP w odwrotnej "
                 "kolejności — numerami (`\\1`, `$1`) albo NAZWAMI, jeśli grupy są nazwane "
                 "(czytelniejsze i odporne na przestawienie). Wiele języków pozwala podać FUNKCJĘ "
                 "zamiast napisu, co daje pełną kontrolę nad wynikiem. Uwaga na różnice: część "
                 "dialektów używa `\\1`, a inne `$1`; znak dolara w tekście wynikowym bywa znakiem "
                 "specjalnym i wymaga ESCAPOWANIA. Jeśli podmiana ma objąć WSZYSTKIE dopasowania, "
                 "trzeba to włączyć jawnie — domyślnie często robi się tylko pierwsze."
             ),
             expect="""Nazwane grupy + odwołania; escapowanie $ i backslash; flaga globalna.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: funkcj, callback, lambda, closure.""")
]


def fill() -> None:
    register(_T)
