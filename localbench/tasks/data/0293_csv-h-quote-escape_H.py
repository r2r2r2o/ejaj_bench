# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-h-quote-escape
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""csv-h-quote-escape — CSV: podwójny cudzysłów w polu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
import unicodedata

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_RECORD = '"Mówi ""cześć"" i wychodzi"'
_CANDIDATE = re.compile(r'"\s*M[óo]wi\b[^\n]*?wychodzi\b"*')
_REJECTED = re.compile(r'(?:\bzle|\bblednie|\bbledny|\bniepoprawn\w*|\bzamiast|\bnie tak|\bnie\s*:|❌|✗)[^.\n]*$')
_RESTATED = re.compile(r'\b(?:wartos\w*|tekst\w*|zawartos\w*)\b[^.\n]*$')
_QUOTE = r'cudzyslow\w*'
_MARK = r'(?:cudzyslow\w*|znak\w*\s+"|")'
_FIELD = r'(?:pol(?:e|a|u)|wartos\w*|calos\w*|tekst\w*)\b'
_WRAP = re.compile(
    r'\b' + _FIELD + r'[^.\n]{0,50}?\b(?:ujm|ujac|ujet|otacz|otoc|obejm|obj|zamyk|zamkn|umieszcz|umiesc'
    r'|bierz|wez|opatr)\w*\s+(?:\w+\s+){0,2}?(?:w\s+)?' + _MARK
    + r'|\b' + _FIELD + r'[^.\n]{0,50}?\b(?:zapisuj|zapisz|wstaw|podaj)\w*\s+(?:\w+\s+){0,2}?w\s+' + _QUOTE
    + r'|\b(?:ujm|ujac|otacz|otoc|obejm|obj|zamyk|zamkn)\w*\s+(?:\w+\s+){0,2}?' + _FIELD + r'[^.\n]{0,20}?' + _MARK
    + r'|' + _QUOTE + r'\s+(?:\w+\s+){0,2}?(?:otacza|obejmuj|ujmuj|zamykaj)\w*\s+(?:\w+\s+){0,1}?' + _FIELD
    + r'|\b' + _FIELD + r'[^.\n]{0,30}?\b(?:musi byc|jest|trzeba)\s+(?:\w+\s+){0,1}?(?:cytowan\w*|w\s+' + _QUOTE + ')'
    r'|\bcytuj\w*\s+(?:\w+\s+){0,1}?' + _FIELD
)
_DOUBLE = re.compile(
    r'\b(?:podwaj|podwoj|podwoic|zdubl|dubluj|dwukrotn)\w*'
    r'|\b(?:zapisuj|zapisz|zastep|zastap|zamien|reprezent|koduj|wpisuj)\w*[^.\n]{0,40}?'
    r'\b(?:jako|przez|na)\s+(?:dwa\s+' + _QUOTE + r'|"")'
    r'|(?<!")"\s*(?:→|->|=>|⇒)\s*""'
)
_DROP = r'(?:usuwamy|usun|usunac|usuniemy|pomijamy|pomin|pominac|wycinamy|wytnij)\b'
_WRONG_RULE = re.compile(
    r'(?<!jesli )(?<!jezeli )(?<!gdy )(?<!kiedy )\bnie\s+(?:\w+\s+){0,1}?(?:podwaj|podwoj|dubluj)\w*'
    r'|\bnie\s+(?:trzeba|musisz|nalezy|potrzeba)\s+(?:\w+\s+){0,1}?(?:otacz|obejm|ujm|cytow|podwaj|podwoj)\w*'
    r'|\b' + _DROP + r'\s+(?:\w+\s+){0,2}?' + _QUOTE
    + r'|' + _QUOTE + r'\s+(?:\w+\s+){0,3}?' + _DROP
    + r'|(?<!nie )\b(?:poprzedz|escapuj|uzyj|uzywa|stosuj)\w*\s+(?:\w+\s+){0,3}?(?:backslash\w*|ukosnik\w*|\\\\)'
    r'|\b(?:zamien|zastap|zastep)\w*\s+(?:\w+\s+){0,2}?(?:na\s+)?apostrof\w*'
)


def _csv_quote_eval(text: str, _r: str = "") -> tuple[float, str]:
    raw = unicodedata.normalize('NFC', presentation_text(text or ''))
    accepted, other = [], []
    for match in _CANDIDATE.finditer(raw):
        prefix = fold_diacritics(raw[:match.start()]).casefold()
        if _REJECTED.search(prefix):
            continue
        (accepted if match[0] == _RECORD else other).append(match[0])
        if match[0] != _RECORD and _RESTATED.search(prefix):
            other.pop()
    record = bool(accepted) and not other
    body = re.sub(r'\s+', ' ', fold_diacritics(raw).casefold())
    rule = bool(_WRAP.search(body) and _DOUBLE.search(body) and not _WRONG_RULE.search(body))
    return (record + rule) / 2, f'dokładny zapis pola: {record}; reguła cytowania i podwojenia: {rule}'


# Grupy z rubryki sprzed przepisania (30e4d89): narzędzia audytu i test_0742
# czytają `requires`; ocena ich nie używa.
_csv_quote_eval.requires = [  # type: ignore[attr-defined]
    ['""', 'podwojny cudzysłów', 'podwoic cudzysłów'],
    ['cudzysłow', 'cudzyslow'],
    ['podwojenie', 'podwoić', 'podwoic', 'dwa cudzysłowy', 'dwa cudzyslowy', 'zdublowan'],
    ['rfc 4180', 'rfc4180', 'standard', 'konwencj'],
]


_T: list[Task] = [
    Task(key="csv-h-quote-escape", domain="csv", level=4, tags=["edge", "statyczna"],
             title="CSV: podwójny cudzysłów w polu (hard)",
             prompt=(
                 "Chcesz zapisać w CSV jedno pole o wartości: "
                 "`Mówi \"cześć\" i wychodzi`. Jak MA WYGLĄDAĆ ten fragment pliku? "
                 "Podaj dokładny zapis i wyjaśnij regułę."
             ),
             max_tokens=450,
             evaluator=_csv_quote_eval,
             solution=(
                 'Pole zapisujemy w cudzysłowach, a każdy cudzysłów w środku podwajamy: '
                 '"Mówi ""cześć"" i wychodzi". Reguła pochodzi z RFC 4180: cudzysłów '
                 'wewnątrz pola cytowanego jest reprezentowany przez dwa cudzysłowy.'
             ),
             expect='Pole: "Mówi ""cześć"" i wychodzi" — obejmij pole cudzysłowami i podwoj każdy cudzysłów w środku (RFC 4180).')
]


def fill() -> None:
    register(_T)
