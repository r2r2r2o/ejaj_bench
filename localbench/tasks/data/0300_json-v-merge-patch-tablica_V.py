# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-merge-patch-tablica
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""json-v-merge-patch-tablica — JSON: merge patch a tablice (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import json
import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_INPUTS = ({"lista": [1, 2], "x": 1}, {"lista": [3], "x": None})
_PART = re.compile(r'(?m)^[ \t>#*-]*\(?([a-d])\s*[).:]')


def _parts(body: str) -> dict[str, str] | None:
    marks = list(_PART.finditer(body))
    if len({m[1] for m in marks}) < 2:
        return None
    parts: dict[str, str] = {}
    for i, mark in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        parts[mark[1]] = parts.get(mark[1], '') + ' ' + body[mark.end():end]
    return parts


def _result_ok(text: str) -> bool:
    found = []
    for match in re.finditer(r'\{[^{}]*\}', text):
        try:
            value = json.loads(match[0])
        except ValueError:
            continue
        if value in _INPUTS or re.search(r'(?:\bnie|zamiast|a nie)\W{0,4}$', text[max(0, match.start() - 12):match.start()]):
            continue
        found.append(value)
    return bool(found) and all(value == {"lista": [3]} for value in found)


def _null_ok(text: str) -> bool:
    removes = re.search(r'(?<!nie )\b(?:usuwa\w*|usunie|usuniec\w*|usunieci\w*|znika\w*|kasuje|wyrzuca|delet\w*|remov\w*)', text)
    keeps = re.search(r'ustawia\w*[^.;\n]{0,25}\bnull|przypisuje\w*[^.;\n]{0,15}\bnull|zostaje[^.;\n]{0,15}\bnull|\bnie usuwa', text)
    return bool(removes) and not keeps


def _arrays_ok(text: str, labelled: bool) -> bool:
    lead = text.strip()
    if labelled and re.match(r'tak\b', lead):
        return False
    merged = any(not re.search(r'\b(?:nie|nigdy|zamiast)\b', text[max(0, m.start() - 20):m.start()])
                 for m in re.finditer(r'\bscal\w*\s+(?:sie\s+)?element', text))
    replaced = re.search(r'zastep\w*|nadpis\w*|w calosci|calkowic\w*|replac\w*|podmien\w*', text)
    return not merged and bool((labelled and re.match(r'nie\b', lead)) or replaced)


def _operations_ok(text: str) -> bool:
    text = re.sub(r'\w* opart\w* na listach operacji', ' ', text)  # echo pytania d)
    same = re.search(r'nie ma (?:zadnej )?roznic|ten sam format|to samo\b|identyczn', text)
    ops = re.search(r'operac\w*|\b(?:add|remove|replace|move|copy)\b', text)
    return bool(ops) and not same


def _merge_patch(text: str, _ref: str = '') -> tuple[float, str]:
    """Cztery niezależne pytania a)–d), po 0,25.

    a) dokument {"lista": [3]} (bez x); b) null usuwa klucz; c) tablice nie są scalane,
    tylko zastępowane; d) format z listą operacji (JSON Patch) opisuje operacje.
    Przy odpowiedzi bez oznaczeń a)–d) każde twierdzenie szukamy w całym tekście.
    """
    body = fold_diacritics(presentation_text(text)).casefold()
    parts = _parts(body)
    get = (lambda key: parts.get(key, '')) if parts else (lambda key: body)
    checks = {
        'a) {"lista": [3]}': _result_ok(get('a')),
        'b) null usuwa klucz': _null_ok(get('b')),
        'c) tablice zastępowane': _arrays_ok(get('c'), parts is not None),
        'd) lista operacji': _operations_ok(get('d')),
    }
    return sum(checks.values()) / 4, ' | '.join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


_T: list[Task] = [
    Task(key="json-v-merge-patch-tablica", domain="json", level=5, tags=["statyczna"],
             title="JSON: merge patch a tablice (very hard)",
             prompt=(
                 "Merge Patch (RFC 7386): `{\"lista\": [1, 2], \"x\": 1}` + "
                 "`{\"lista\": [3], \"x\": null}`.\n"
                 "a) Jaki dokument powstanie?\n"
                 "b) Jaki efekt daje wartość null w tym formacie?\n"
                 "c) Czy tablice są scalane element po elemencie?\n"
                 "d) Czym różni się ten format od formatu opartego na listach operacji?"
             ),
             max_tokens=650,
             evaluator=_merge_patch,
             solution=(
                 'a) Wynik: `{"lista": [3]}` — `lista` zostaje ZASTĄPIONA przez [3], '
                 'a `x` znika.\n'
                 'b) `x: null` w merge patch USUWA klucz (null znaczy „usuń”, nie '
                 '„ustaw na null”).\n'
                 'c) NIE — tablice są zastępowane w całości, nigdy scalane element po '
                 'elemencie.\n'
                 'd) JSON Patch (RFC 6902) to lista OPERACJI (add/replace/remove/test) — ZAMIANA '
                 'na wskaźnikach JSON Pointer; merge patch to dokument opisujący stan — '
                 'prostszy, ale mniej precyzyjny.'
             ),
             expect="""{"lista":[3]}; null usuwa x; tablice zastępowane; JSON Patch = operacje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zamian, zamiast, całkowit, w całości, w calosci.""")
]


def fill() -> None:
    register(_T)
