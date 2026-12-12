# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-jcs-kanoniczny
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
"""json-v-jcs-kanoniczny — Kanoniczna postać JSON i sumy kontrolne

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_NEAR = r'[^.;!?\n]{0,65}?'
_HASH = r'(?:skrot\w*|hash\w*|sum\w* kontroln\w*)'
_BYTES = r'(?:bajt\w*|bytes?|byte[- ]level)'
_CAUSE = re.compile(
    rf'\b{_HASH}\b{_NEAR}\b(?:zalez\w* od|(?:ob)?licz\w* (?:na|z|od)|'
    rf'computed (?:over|from)|depend\w* on|over)\b{_NEAR}\b{_BYTES}\b'
    rf'|\b(?:rozne|inne|different)\s+(?:{_BYTES}|serializacj\w*|serializations?)\b{_NEAR}'
    rf'\b(?:rozne|inne|different)\b{_NEAR}\b{_HASH}\b'
)
_SORT = rf'(?:sort\w*|posort\w*|order\w*|(?:ustal\w*|uzgodn\w*){_NEAR}\bkolejnosc|deterministyczn\w* kolejnosc)'
_KEY = r'(?:klucz\w*|keys?|pol|pola|pole|nazw\w* wlasciwosci|property names?)'
_KEYS = re.compile(
    rf'\b(?:{_SORT}\b{_NEAR}\b{_KEY}|{_KEY}\b{_NEAR}\b(?:sorted|posortowan\w*|sortowan\w*))\b'
)
_ARRAYS = re.compile(r'\b(?:sort\w*|posort\w*|reorder\w*)\s+(?:(?:the|elementy|elements? of)\s+)?(?:tablic\w*|arrays?)\b')
_CODE_POINTS = re.compile(r'\b(?:po|wedlug|by)\s+(?:punkt\w* kodow\w*|(?:unicode )?code points?)\b')

_SPACES = r'(?:spacj\w*|bial\w* znak\w*|whitespace|spaces?|indentation|wciec\w*)'
_MINIFY = re.compile(
    rf'\b(?:(?:z)?minif\w*|usun\w*{_NEAR}\b{_SPACES}|'
    rf'(?:remove|omit|wyelimin\w*|bez|no)\s+(?:(?:zbedn\w*|unnecessary|insignificant)\s+)?{_SPACES})\b'
)
_IN_STRING = re.compile(
    rf'\b(?:usun\w*|remove|omit)\s+{_NEAR}\b{_SPACES}\b{_NEAR}'
    r'\b(?:wewnatrz|w srodku|inside|within)\s+(?:the\s+)?(?:napis\w*|string\w*)\b'
)

_STANDARD = r'(?:jednolit\w*|ujednolic\w*|jedn\w* postac\w*|normaliz\w*|kanonicz\w*|canonical\w*|consistent|uniform|standardi[sz]\w*)'
_NUMBER = r'(?:liczb\w*|numeric\w*|numbers?)'
_NUMBERS = re.compile(rf'\b(?:{_STANDARD}\b{_NEAR}\b{_NUMBER}|{_NUMBER}\b{_NEAR}\b{_STANDARD})\b')
_JCS_NUMBER_EXAMPLE = re.compile(r'\b(?:reprezentacj\w* liczb\w*|numeric representation):?\s*[^;\n]{0,40}\b1\.0\b')
_STRINGS = re.compile(
    rf'\b(?:utf[- ]?8|(?:ustal\w*|jednolit\w*|fixed|canonical|consistent){_NEAR}(?:escap\w*|escape\w*)|'
    rf'(?:zachow\w*|preserv\w*){_NEAR}(?:napis\w*|string\w*)|'
    rf'(?:napis\w*|string\w*){_NEAR}(?:zachowan\w*|preserved)|(?:bez|no|without) normalizacji)\b'
)
_NFC = re.compile(
    rf'\b(?:normaliz\w*|wymaga|stosuj\w*|requir\w*|appl\w*)\b{_NEAR}\bnfc\b'
    rf'|\bnfc\s+(?:jest czescia|is required)\b'
)
_UTF16_OUTPUT = re.compile(r'\b(?:koduj\w*|zakoduj\w*|encode\w*|kodowanie|encoding)\b[^.;!?\n]{0,25}\butf[- ]?16\b')
_REJECT = re.compile(r'\b(?:nie|not|never|bez|without)\s+(?:["“„\']\s*)?$')


def _asserts(pattern: re.Pattern, body: str) -> bool:
    return any(not _REJECT.search(body[max(0, match.start() - 24):match.start()])
               for match in pattern.finditer(body))


def _jcs(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    jcs = bool(re.search(r'\b(?:jcs|rfc 8785)\b', body))
    nfc = jcs and _asserts(_NFC, body)
    checks = {
        'bajty': _asserts(_CAUSE, body),
        'kolejność': _asserts(_KEYS, body) and not (
            nfc or _asserts(_ARRAYS, body) or (jcs and _asserts(_CODE_POINTS, body))
        ),
        'odstępy': _asserts(_MINIFY, body) and not _asserts(_IN_STRING, body),
        'liczby': _asserts(_NUMBERS, body) or (jcs and bool(_JCS_NUMBER_EXAMPLE.search(body))),
        'napisy i kodowanie': _asserts(_STRINGS, body) and not (nfc or (jcs and _asserts(_UTF16_OUTPUT, body))),
    }
    return sum(checks.values()) / len(checks), ' | '.join(
        f"{label}={'ok' if valid else 'NIE'}" for label, valid in checks.items()
    )

_T: list[Task] = [
    Task(key="json-v-jcs-kanoniczny", domain="json", level=5,
             title="Kanoniczna postać JSON i sumy kontrolne",
             prompt=(
                 "Dwie usługi liczą skrót tego samego dokumentu i wychodzą im różne wyniki. "
                 "Wyjaśnij przyczyny i podaj zasady, które trzeba narzucić przed liczeniem."
             ),
             max_tokens=1150,
              evaluator=_jcs,
             solution=(
                 "Skrót zależy od bajtów, a te różnią się na cztery sposoby. Po pierwsze kolejność "
                 "kluczy — trzeba narzucić sortowanie: JCS sortuje surowe nazwy właściwości po "
                 "jednostkach kodu UTF-16 (code units), nie po punktach kodowych ani po "
                 "zmodyfikowanych formach. Po drugie spacje i białe znaki — dokument musi być "
                 "zminifikowany. Po trzecie reprezentacja liczby: 1, 1.0 i 1e0 to ten sam obiekt, "
                 "a różne bajty. Po czwarte unicode i escapowanie — czy znak idzie surowy, czy "
                 "jako sekwencja u; JCS nie stosuje normalizacji NFC, stringi są ZACHOWANE, więc "
                 "dwa kanonicznie równoważne stringi to różne wejścia skrótu. Wszystko to "
                 "normuje kanoniczna postać z RFC 8785 (JCS) albo własna, spisana reguła."
             ),
             expect="Sortowanie kluczy, minifikacja, normalizacja liczb i unicode; RFC 8785.")
]


def fill() -> None:
    register(_T)
