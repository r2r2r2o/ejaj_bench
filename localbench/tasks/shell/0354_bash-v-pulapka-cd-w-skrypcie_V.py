# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-v-pulapka-cd-w-skrypcie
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
"""bash-v-pulapka-cd-w-skrypcie — Bash: skrypt zmienia katalog i niszczy wywołującego (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-v-pulapka-cd-w-skrypcie", domain="bash", level=5, tags=["statyczna"],
             title="Bash: skrypt zmienia katalog i niszczy wywołującego (very hard)",
             prompt=(
                 "Skrypt wywołany jako `source skrypt.sh` psuje sesję: po zakończeniu jesteś "
                 "w innym katalogu, a zmienne środowiskowe są zaśmiecone. Wyjaśnij i napraw."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["source", "kropka", ". skrypt", "wykonywany w bieżącej powłoce", "bieżącej powłoce"],
                 ["podpowłok", "podpowloce", "podshella", "osobny proces", "proces potomny"],
                 ["cd", "katalog", "wróć", "wroc", "pushd", "popd", "subshell"],
                 ["eksport", "export", "zmienne globalne", "zaśmieca", "zasmieca", "przeciek"],
                 ["local", "declare", "ogranicz", "funkcj"],
             ]),
             solution=(
                 "`source` (albo `.`) wykonuje skrypt w BIEŻĄCEJ POWŁOCE, więc każdy `cd`, "
                 "`export` i zmiana ustawień zostaje w sesji — to jest cała różnica wobec "
                 "uruchomienia w PODPOWŁOCE (osobny proces potomny). Poprawka: albo uruchamiać "
                 "skrypt bez `source`, albo w skrypcie zapamiętać katalog i wrócić "
                 "(`pushd`/`popd`), a zmienne trzymać jako `local` w funkcji i nie eksportować "
                 "ich globalnie — inaczej dochodzi do przecieku do środowiska."
             ),
             expect="""source wykonuje w bieżącej powłoce; cd/export zostają. Użyj podpowłoki lub pushd/popd.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: local, declare, ogranicz, funkcj.""")
]


def fill() -> None:
    register(_T)
