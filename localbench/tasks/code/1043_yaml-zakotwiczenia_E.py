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

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_ANCHOR = r'kotwic\w*|zakotwicz\w*|anchor\w*|definiuj\w*|nazw\w*|etykiet\w*'
_ALIAS = r'alias\w*|odwol\w*|referencj\w*|odnos\w*|wstawia\w*|wskazuj\w*|kopi\w*|powtarza\w*|uzywa\w*|wkleja\w*'
_ROLE = re.compile(rf'\b(?:(?P<anchor>{_ANCHOR})|(?P<alias>{_ALIAS}))\b')
_HOST = r'\bhost\b(?:(?!port)[^.;\n,]){0,60}?(?:=|:|\bto\b|\bjest\b|\bbedzie\b|\bwynosi\b|\bwartosc\w*)\s*(?:\w+\s+){0,3}?'
_HOST_LOCAL = re.compile(_HOST + r'localhost\b(?!\s*(?:,\s*)?(?:albo|lub|czy)\b)')
_HOST_WRONG = re.compile(_HOST + r'(?:6432|5432|null|pust\w*|brak\w*|nieokreslon\w*|undefined|~)(?![\w.])')


def _first_role(body: str, marker: str, other: str) -> str | None:
    """Rola, którą odpowiedź przypisuje znacznikowi: pierwsze słowo-rola do końca zdania."""
    roles = set()
    for start in [m.end() for m in re.finditer(re.escape(marker), body)]:
        end = min([i for i in (body.find(other, start), *(body.find(c, start) for c in '.;\n')) if i >= 0],
                  default=len(body))
        match = _ROLE.search(body, start, end)
        if match:
            roles.add('anchor' if match['anchor'] else 'alias')
    return roles.pop() if len(roles) == 1 else None


def _anchors(text: str, _ref: str = '') -> tuple[float, str]:
    """Trzy części po 1/3: `&d` definiuje kotwicę, `*d` jest aliasem, `host` = localhost."""
    body = fold_diacritics(presentation_text(text)).casefold().replace('\\', '').replace('*d', ' *d')
    parts = {'&d': _first_role(body, '&d', '*d') == 'anchor',
             '*d': _first_role(body, '*d', '&d') == 'alias',
             'host': bool(_HOST_LOCAL.search(body)) and not _HOST_WRONG.search(body)}
    return sum(parts.values()) / 3, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())


_T: list[Task] = [
    Task(key="yaml-zakotwiczenia", domain="yaml", kind="text", level=2,
             tags=["statyczna"],
             title="YAML: zakotwiczenia, aliasy i merge key",
             prompt=("W YAML masz `domyslne: &d {host: localhost, port: 5432}` oraz "
                     "`produkcja: {<<: *d, port: 6432}`. Wyjaśnij, co robi `&d`, co robi `*d`, "
                     "i jaka będzie wartość `host` w `produkcja`."),
             max_tokens=320,
             evaluator=_anchors,
             expect="`&d` definiuje zakotwiczenie (nazwany blok), `*d` to alias (referencja do niego). "
                    "`<<` (merge key) wciąga pary z kotwicy, a `port: 6432` nadpisuje odziedziczony. "
                    "`host` w `produkcja` to `localhost`.",
             solution="`&d` tworzy zakotwiczenie o nazwie d, `*d` to alias odwołujący się do niego. "
                      "Klucz `<<` (merge) wciąga pary z mapy-źródła, a jawnie podany `port: 6432` "
                      "nadpisuje wartość z kotwicy. Dlatego host w produkcja to localhost.")
]


def fill() -> None:
    register(_T)
