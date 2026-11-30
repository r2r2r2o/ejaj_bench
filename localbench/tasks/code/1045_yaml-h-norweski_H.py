# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-h-norweski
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
"""yaml-h-norweski — YAML: pułapka `no` i skalarów logicznych (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-h-norweski", domain="yaml", level=4, tags=["edge", "statyczna"],
             title="YAML: pułapka `no` i skalarów logicznych (hard)",
             prompt=(
                 "Plik YAML ma wpis `kraj: NO` (kod Norwegii). Po wczytaniu w Pythonie "
                 "`yaml.safe_load` pole ma wartość `False`, a nie `\"NO\"`.\n"
                 "Wyjaśnij, dlaczego, i podaj dwa sposoby zapisania, żeby zostało napisem."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["boolean", "bool", "logicz", "prawda/fałsz", "prawda/falsz"],
                 ["1.1", "yaml 1.1", "specyfikacj", "starsz"],
                 ["cudzysłów", "cudzyslow", "quote"],
                 # "on" USUNIĘTE: angielski przyimek obecny w niemal każdym
                 # zdaniu („zależy od kontekstu i od wymagań” — 3/8 próbek).
                 # "on" USUNIĘTE w B.2n. "no"/"off"/"yes" USUNIĘTE w B.2q:
                 # to 2-3-literowe tokeny, a dopasowanie nie ma granic wyrazu —
                 # "no" trafiało w „norm**alnie**”, „**no**tacja”, „tech**no**logia”.
                 # Zostaje to, co zadanie NAPRAWDĘ bada: że `NO` jest czytane
                 # jako wartość logiczna, a nie napis.
                 ["wartość false", "wartosc false", "false", "boolean", "logicz", "!!str"],
             ]),
             solution=(
                 'W YAML 1.1 (którego używa m.in. PyYAML) `no`, `yes`, `on`, `off`, `y`, '
                 '`n` są interpretowane jako BOOLEAN — `NO` to `False`. Żeby zachować '
                 'napis: (1) ująć w cudzysłowy — `kraj: "NO"` (albo `\'NO\'`), (2) użyć '
                 'jawnego tagu `!!str NO`. Uwaga: parser zgodny z YAML 1.2 (np. nowszy '
                 'Ruamel) traktuje `NO` jako napis — to źródło niezgodności między '
                 'narzędziami.'
             ),
             expect="YAML 1.1 traktuje NO jako boolean; cudzysłowy albo !!str.")
]


def fill() -> None:
    register(_T)
