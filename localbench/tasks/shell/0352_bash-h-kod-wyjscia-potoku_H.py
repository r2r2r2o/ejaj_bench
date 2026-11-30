# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-h-kod-wyjscia-potoku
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
"""bash-h-kod-wyjscia-potoku — Bash: kod wyjścia potoku (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-h-kod-wyjscia-potoku", domain="bash", level=4, tags=["edge", "statyczna"],
             title="Bash: kod wyjścia potoku (hard)",
             prompt=(
                 "Skrypt sprawdza `if polecenie | grep wzor; then`, ale wynik jest zawsze "
                 "pozytywny. Wyjaśnij, czyj kod wyjścia widzi `if`."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['ostatniego polecenia', 'status ostatniego', 'prawostronn', 'rightmost'],
                 ['pierwszy niezerowy', 'pierwszy blad', 'pierwszy niezerowy status'],
                 ['pipefail', 'set -o pipefail'],
                 ['kod wyjscia', 'exit code', 'status potoku'],
             ]),
             solution=(
                 "W potoku status bierze się z OSTATNIEGO polecenia — tu z `grep`, a nie z tego "
                 "pierwszego. Jeśli chcesz status prawostronnego, ale wykrywać błąd wcześniejszego, "
                 "włącz `set -o pipefail`: wtedy potok zwraca pierwszy niezerowy status. Bez "
                 "`pipefail` `if` widzi tylko kod wyjścia `grep`."
             ),
             expect="Potok zwraca status ostatniego; pipefail daje pierwszy błąd.")
]


def fill() -> None:
    register(_T)
