# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-schema-warunkowy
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
"""json-v-schema-warunkowy — JSON Schema: wymagalność warunkowa

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_LOCAL_SCOPE = re.compile(
    r'\badditionalproperties\b[^.;\n]{0,110}(?:\b(?:lokaln\w*|nie widzi|tylko)\b|\bodrzuc\w*[^.;\n]{0,70}\binne[jy]\b)'
    r'|\bkazda galaz widzi tylko\b', re.I,
)
_REQUIRED = re.compile(r'\brequired\s*:\s*\[([^\]]*)\]')


def _literal_condition_roles(condition: str, consequence: str) -> bool:
    trigger = re.search(r'\bproperties(?:[.\s]+|\s*:\s*\{\s*)(\w+)\s*(?:\.|:\s*\{\s*)const\b', condition)
    if not trigger:
        return True  # opis bez zapisu pól sprawdzają warunki językowe
    tested = _REQUIRED.search(condition)
    needed = _REQUIRED.search(consequence)
    if not tested or not needed:
        return False
    fields = [field.strip() for field in needed[1].split(',')]
    return tested[1].strip() == trigger[1] and any(
        re.fullmatch(r'\w+', field) and field != trigger[1] for field in fields
    )


def _conditional_schema(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(text).lower().replace('`', '').replace('"', '')
    # Deklarację zamknięcia odczytujemy z projektu, nie z omówienia pułapki.
    design, _, pitfall = re.split(r'(\ballof\b)', body, maxsplit=1) if re.search(r'\ballof\b', body) else (body, '', '')
    closed = re.search(r'\b(?:additionalproperties|unevaluatedproperties)\s*:\s*false\b', design)
    wrong = re.search(r'\badditionalproperties\s*:\s*true\b|\bniezaleznie od\b', design)
    if not closed or wrong or not _LOCAL_SCOPE.search(pitfall):
        return 0.0, 'brak zamknięcia obiektu, warunkowości lub opisu lokalnego zakresu w allOf'
    if re.search(r'\banyof\b', design) and re.search(r'\bneg(?:uje|acja)\b|\bnot\b', design):
        ok = re.search(r'\bwymaga\w*\b', design) and re.search(r'\bwartosci\b|\bconst\b', design)
    else:
        pieces = re.split(r'\b(?:if|then)\b', design, maxsplit=2)
        ok = (len(pieces) == 3
              and not re.search(r'\brequired\s*:', pieces[0])
              and re.search(r'\b(?:const|wartosci|rown\w*)\b', pieces[1])
              and re.search(r'\b(?:required|wymaga\w*)\b', pieces[1])
              and not re.search(r'\b(?:bez required|nie wymag\w*)\b', pieces[1])
              and re.search(r'\b(?:required|wymaga\w*)\b', pieces[2])
              and _literal_condition_roles(pieces[1], pieces[2]))
    return (1.0 if ok else 0.0), 'warunek i zamknięcie obiektu' if ok else 'warunek nie wymaga obecności pola sterującego'

_T: list[Task] = [
    Task(key="json-v-schema-warunkowy", domain="json", level=5,
             title="JSON Schema: wymagalność warunkowa",
             prompt=(
                 "Opisz schemat obiektu, w którym jedno pole jest obowiązkowe tylko przy konkretnej "
                 "wartości innego pola, a nieznane pola mają być odrzucane. Brak pola sterującego "
                 "ma być dozwolony i nie może uruchamiać warunkowej wymagalności. Wskaż też "
                 "pułapkę związaną z łączeniem schematów."
             ),
             max_tokens=1150,
             evaluator=_conditional_schema,
             solution=(
                 "W nadrzędnym `properties` zadeklaruj `tryb` i `szczegoly`, bez globalnego `required`, "
                 "i ustaw `additionalProperties: false`. W `if` ustaw `required: [tryb]` oraz "
                 "`properties: {tryb: {const: pelny}}`; w `then` ustaw `required: [szczegoly]`. "
                 "Bez pola `tryb` warunek nie zachodzi. Przy `allOf` lokalne `additionalProperties` "
                 "nie widzi deklaracji innych gałęzi. Zdefiniuj pola w jednym miejscu albo "
                 "zamknij kompozycję zewnętrznym `unevaluatedProperties: false` w nowszym drafcie."
             ),
             expect='Warunek zależny od obecności i wartości pola; zamknięcie obiektu; lokalny zakres w allOf.')
]


def fill() -> None:
    register(_T)
