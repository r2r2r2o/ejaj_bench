# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-zakotwiczenia
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1280,"typ":"string","wynik_pole":"wynik"}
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
"""yaml-zakotwiczenia — YAML: zakotwiczenia, aliasy i merge key

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-zakotwiczenia", domain="yaml", kind="text", level=2,
             tags=["statyczna"],
             title="YAML: zakotwiczenia, aliasy i merge key",
             prompt=("W YAML masz `domyslne: &d {host: localhost, port: 5432}` oraz "
                     "`produkcja: {<<: *d, port: 6432}`. Wyjaśnij, co robi `&d`, co robi `*d`, "
                     "i jaka będzie wartość `host` w `produkcja`."),
             max_tokens=320,
             evaluator=must_have([
                 ['zakotwiczenie', 'kotwic', 'anchor', 'definicj'],
                 ['alias', 'odwołanie', 'odwolanie', 'referencj'],
                 ['nadpisuje', 'nadpis', 'przykrywa', 'priorytet ma'],
                 ['localhost', 'wartość z kotwicy', 'zostaje z kotwicy'],
             ]),
             expect="`&d` definiuje zakotwiczenie (nazwany blok), `*d` to alias (referencja do niego). "
                    "`<<` (merge key) wciąga pary z kotwicy, a `port: 6432` nadpisuje odziedziczony. "
                    "`host` w `produkcja` to `localhost`.",
             solution="`&d` tworzy zakotwiczenie o nazwie d, `*d` to alias odwołujący się do niego. "
                      "Klucz `<<` (merge) wciąga pary z mapy-źródła, a jawnie podany `port: 6432` "
                      "nadpisuje wartość z kotwicy. Dlatego host w produkcja to localhost.")
]


def fill() -> None:
    register(_T)
