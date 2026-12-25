# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-h-klucz-liczbowy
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
"""yaml-h-klucz-liczbowy — YAML: klucze, które nie są stringami (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-h-klucz-liczbowy", domain="yaml", level=4, tags=["edge", "statyczna"],
             title="YAML: klucze, które nie są stringami (hard)",
             prompt=(
                 "W YAML jest `on: [deploy]` i `1.0: wartosc`. Potem w kodzie `config['on']` rzuca "
                 "błąd. Wyjaśnij, co się dzieje."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["true", "boolean", "bool", "logicz"],
                 ["klucz", "klucze", "map"],
                 ["1", "float", "liczba", "number", "1.0"],
                 ["cudzysłow", "cudzyslow", "quote", "string"],
             ]),
             solution=(
                 "YAML 1.1 parsuje `on` jako BOOLEAN `true` (podobnie `yes`, `off`), więc klucz w "
                 "mapie to `True`, a nie `\"on\"`. Analogicznie `1.0` staje się kluczem LICZBOWY "
                 "(float 1.0), nie stringiem. W Pythonie `True == 1.0`, więc PyYAML zleje oba klucze w jeden: "
                 "`{True: 'wartosc'}`. "
                 "Rozwiązanie: cytować klucze (`\"on\":`, `\"1.0\":`), żeby wymusić STRING."
             ),
             expect="""on → True (bool), 1.0 → float; trzeba cytować klucze.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: cudzysłow, cudzyslow, quote, string.""")
]


def fill() -> None:
    register(_T)
