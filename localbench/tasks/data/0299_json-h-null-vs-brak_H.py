# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-null-vs-brak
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
"""json-h-null-vs-brak — JSON: null a brak klucza (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_PRESENT = r'\b(?:ma klucz|klucz(?:\s+\w+){0,3}\s+(?:jest obecny|istnieje)|zawiera a|jawna wartosc|klucz obecny|wartosc null)\b'
_ABSENT = r'\{\}|\b(?:nie ma klucza|nie istnieje|brak klucza|nieobecn\w*|tylko pierwszy|pusty obiekt)\b'
_CLEAR = r'\b(?:czysc\w*|wyczysc\w*|usu(?:wa\w*|n\w*)|wylacz\w*)\b'
_KEEP = r'\b(?:pozostaw\w*|zostawia\w*|zachow\w*|nie zmien\w*|domysln\w*)\b'


def _null_vs_missing(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(text).lower().replace('`', '').replace('"', '')
    parts = re.split(r'(?:^|(?<=[\s.;]))[abc]\)[ \t]*', body)
    a, b, c = parts[1:] if len(parts) == 4 else (body, body, body)
    semantic = (re.search(_PRESENT, a) and re.search(_ABSENT, a)
                and re.search(r'\b(?:null|none|pust\w* wartosc\w*)\b', a)
                and not re.search(r'\b(?:semantycznie to samo|identyczn\w+ znaczenie)\b', a))
    get_none = (re.search(r'\b(?:oba|obu|obydwu|obydwa)\b', b) and re.search(r'\bnone\b', b)
                and not re.search(r'\b(?:rzuca|zglasza)\s+(?:wyjatek\s+)?keyerror\b'
                                  r'|\bnone\s+(?:albo|lub|badz)\b', b))
    # Każde działanie musi należeć do właściwego stanu, nie do sąsiedniej frazy.
    states = re.split(r'\b(null|brak(?:\s+(?:klucza|pola|a))?|pominiecie(?:\s+a)?)\b', c)
    actions = [(tag == 'null', re.split(r'[.;\n]', tail, maxsplit=1)[0])
               for tag, tail in zip(states[1::2], states[2::2], strict=True)]
    clear = any(is_null and re.search(_CLEAR, tail) for is_null, tail in actions)
    keep = any(not is_null and re.search(_KEEP, tail) for is_null, tail in actions)
    wrong = any(re.search(_KEEP if is_null else _CLEAR, tail) for is_null, tail in actions)
    if semantic and get_none and clear and keep and not wrong:
        return 1.0, 'różne stany, wspólny wynik get i poprawny skutek praktyczny'
    return 0.5 if semantic or get_none else 0.0, 'brakuje poprawnego rozróżnienia, wyniku get lub przykładu'

_T: list[Task] = [
    Task(key="json-h-null-vs-brak", domain="json", level=4, tags=["edge", "statyczna"],
             title="JSON: null a brak klucza (hard)",
             prompt=(
                 "Oba obiekty: `{\"a\": null}` i `{}`.\n"
                 "a) Czym się różnią semantycznie?\n"
                 "b) Co zwróci `obj.get(\"a\")` w Pythonie w obu przypadkach?\n"
                 "c) Kiedy różnica ma znaczenie praktyczne?"
             ),
             max_tokens=550,
             evaluator=_null_vs_missing,
             solution=(
                 'a) `{"a": null}` ma klucz `a` o wartości null (jawna informacja „brak '
                 'wartości”); `{}` nie ma klucza wcale (informacja nieobecna).\n'
                 'b) `obj.get("a")` zwraca `None` w OBU przypadkach — dlatego łatwo '
                 'pomylić te sytuacje.\n'
                 'c) Różnica ma znaczenie przy aktualizacjach typu merge/patch: `null` '
                 'może znaczyć „wyczyść pole”, a brak klucza „nie zmieniaj”. W JSON '
                 'Merge Patch (RFC 7386) `null` USUWA pole.'
             ),
             expect="""Klucz istnieje vs nie; get() daje None w obu; znaczenie przy patch/merge.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: brak, nieobecn, usun.""")
]


def fill() -> None:
    register(_T)
