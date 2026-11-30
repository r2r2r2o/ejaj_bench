# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-duplikaty-kluczy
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
"""json-h-duplikaty-kluczy — JSON: zduplikowany klucz w obiekcie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import json

_T: list[Task] = [
    Task(key="json-h-duplikaty-kluczy", domain="json", level=4, tags=["edge", "statyczna"],
             title="JSON: zduplikowany klucz w obiekcie",
             prompt=(
                 "Dokument zawiera w jednym obiekcie dwa razy to samo pole, z różnymi wartościami. "
                 "Powiedz, jak zachowa się typowy parser i dlaczego nie wolno na tym polegać."
             ),
             max_tokens=500,
             # F0480: punkt za zachowanie typowego parsera i caveat, nie za
             # wymienienie konkretnych API (prompt o nie nie prosi).
             evaluator=must_have([
                 ["wygrywa ostatni", "ostatni wygrywa", "ostatnia warto"],
                 ["parser", "bibliotek", "implementacj", "json.loads", "json.parse"],
                 ["nie jest gwarantowan", "niezdefiniowan", "specyfikacja milczy",
                  "różne implementacje", "interoperacyjn"],
                 ["wykryw", "odrzuc", "nie wolno produkować", "nie wolno produkowac",
                  "nie produkować", "nie produkowac"],
             ]),
             solution=(
                 "Większość parserów (`json.loads` po stronie serwera, `JSON.parse` w przeglądarce) "
                 "zatrzyma tylko jedną wartość — zwykle wygrywa ostatni duplikat, wcześniejszy jest "
                 "cicho odrzucany. Kolejność nie jest gwarantowana przez standard, więc inne "
                 "biblioteki mogą zostawić pierwszy, a różne implementacje dają różne wyniki. To "
                 "zabójca interoperacyjności: duplikatów nie wolno produkować, a przy odbiorze "
                 "trzeba je wykrywać i odrzucać dokument."
             ),
             expect="""Wygrywa ostatni w większości parserów, ale standard tego nie gwarantuje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie jest gwarantowan, niezdefiniowan, specyfikacja milczy, różne implementacje, interoperacyjn, wykryw, odrzuc, nie wolno produkować, nie wolno produkowac, nie produkować, nie produkowac.""")
]


def fill() -> None:
    register(_T)
