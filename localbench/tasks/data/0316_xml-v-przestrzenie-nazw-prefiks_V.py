# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-v-przestrzenie-nazw-prefiks
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""xml-v-przestrzenie-nazw-prefiks — XML: prefiks a URI przestrzeni nazw (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-v-przestrzenie-nazw-prefiks", domain="xml", level=5, tags=["statyczna"],
             title="XML: prefiks a URI przestrzeni nazw (very hard)",
             prompt=(
                 "Ten sam dokument raz parsuje się poprawnie, raz nie — zależy, czy query używa "
                 "prefiksu `ns:` czy nie. Wyjaśnij rolę prefiksu i URI."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['alias', 'skrót', 'skrot'],
                 ['uri', 'namespace uri', 'identyfikator przestrzeni'],
                 ['równoważn', 'rownowazn', 'to samo znaczenie', 'ten sam uri'],
                 ['xmlns', 'deklaracj', 'zadeklarow'],
                 ['mapować prefiks', 'mapowac prefiks', 'mapowanie prefiksu', 'prefiks w zapytaniu'],
             ]),
             solution=(
                 "W przestrzeniach nazw znaczenie ma URI, nie PREFIKS. Prefiks to tylko ALIAS "
                 "zadeklarowany przez `xmlns:ns=\"...\"`; ten sam URI pod innym prefiksem jest "
                 "RÓWNOWAŻNY. Dlatego zapytanie z prefiksem działa tylko wtedy, gdy prefiks jest "
                 "zadeklarowany w kontekście zapytania — a dokument może używać dowolnego prefiksu "
                 "albo domyślnego `xmlns`. Najbezpieczniej mapować prefiks w zapytaniu na URI."
             ),
             expect="""Znaczenie ma URI, prefiks to alias; brak deklaracji = brak dopasowania.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: równoważn, rownowazn, to samo znaczenie, ten sam uri, mapować prefiks, mapowac prefiks, mapowanie prefiksu, prefiks w zapytaniu.""")
]


def fill() -> None:
    register(_T)
