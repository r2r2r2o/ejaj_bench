# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-u-schema-a-typ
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
"""xml-u-schema-a-typ — XML: walidacja schematem odrzuca poprawny dokument (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_S = r'[^.;!?\n]{0,90}?'
_MISMATCH = r'(?:nie\s+(?:pasuj\w*|zgadza\w*|spelnia\w*|odpowiada\w*|jest\s+zgodn\w*)|niezgodn\w*|rozn\w*|inn\w*|' \
            r'zl\w*\s+(?:format\w*|typ\w*|zapis\w*)|w\s+zlym\s+formacie|zamiast|brak\w*|spoza|niedozwolon\w*)'
# Przyczyny błędu typu w dokumencie, który jest poprawnie zbudowany.
_CAUSES = (
    ('typ wartości', re.compile(
        rf'\b(?:wartos\w*|tekst\w*|zawartos\w*|dat\w*|liczb\w*|lancuch\w*)\b{_S}{_MISMATCH}{_S}'
        rf'(?:\btyp\w*|xs:|xsd:|schemat\w*|definicj\w*|wzorc\w*|pattern|enumeration)'
        rf'|(?:xs|xsd):(?:date|datetime|decimal|integer|int|boolean|double|float|time|enumeration|pattern)\b{_S}'
        rf'(?:{_MISMATCH}|przecink\w*|spacj\w*|bial\w* znak\w*)'
        rf'|\b{_MISMATCH}{_S}(?:wartos\w*|tekst\w*|zawartos\w*)\b{_S}(?:\btyp\w*|xs:|xsd:)'
        rf'|\b(?:typ\w*)\b{_S}(?:wartos\w*|elementu|atrybutu)\b{_S}{_MISMATCH}'
        rf'|\b{_MISMATCH}{_S}\btyp\w*{_S}\b(?:schemat\w*|wymagan\w*|oczekiwan\w*|zadeklarowan\w*)'
        rf'|\b(?:oczekuj\w*|wymaga\w*)\s+(?:typu\s+)?(?:xs:|xsd:)?(?:date|datetime|decimal|integer|int|boolean|double|'
        rf'float|time|liczb\w*|dat\w*)\b{_S},?\s*a\s+(?:w\s+dokumencie\s+)?(?:jest|ma|wartos\w*|format\w*)')),
    ('przestrzeń nazw', re.compile(
        rf'\b(?:przestrzen\w*\s+nazw|namespace\w*|xmlns|targetnamespace|elementformdefault|prefiks\w*)\b{_S}'
        rf'(?:{_MISMATCH}|nie\s+(?:ma|jest\s+zadeklarowan\w*))'
        rf'|\b{_MISMATCH}{_S}\b(?:przestrzen\w*\s+nazw|namespace\w*|xmlns|targetnamespace)\b')),
    ('kolejność', re.compile(
        rf'\b(?:kolejnos\w*|sekwencj\w*|sequence)\b{_S}(?:{_MISMATCH}|wymaga\w*|narzuca\w*)'
        rf'|\b{_MISMATCH}{_S}\b(?:kolejnos\w*|sekwencj\w*|sequence)\b')),
)
_DIAGNOSIS = re.compile(
    rf'\b(?:komunikat\w*|blad\w*|log\w*|wiadomos\w*|raport\w*)\b{_S}\b(?:walidator\w*|walidacj\w*|parser\w*|xerces|lxml|'
    rf'xmllint|xmlschema)'
    rf'|\b(?:walidator\w*|xmllint|xmlschema|xerces|lxml)\b{_S}\b(?:wskaz\w*|poda\w*|pokaz\w*|lini\w*|element\w*|'
    rf'oczekiwan\w*|numer\w*)'
    rf'|\b(?:porown\w*|sprawdz\w*|zajrz\w*|przejrz\w*|odszuk\w*|znajdz\w*)\b{_S}\b(?:schemat\w*|xsd|definicj\w*)'
    rf'|xmllint\s+(?:--\w+\s+)*--schema|\bxmlschema\b{_S}\bvalidat\w*')
# Przyczyna sprzeczna z poleceniem (dokument się parsuje) albo „diagnoza” omijająca walidację.
_WRONG_CAUSE = re.compile(
    r'\b(?:niedomkniet\w*|niezamkniet\w*|brak\w*\s+(?:tagu\s+)?zamykaj\w*|blad\w*\s+skladni\w*|nie\s+jest\s+poprawnie\s+'
    r'zbudowan\w*|nie\s+jest\s+well-formed|blad\w*\s+(?:w\s+)?walidator\w*|blad\s+biblioteki)')
_BYPASS = re.compile(r'\b(?:wylacz\w*|pomin\w*|usun\w*|zignoruj\w*|wyrzuc\w*)\b[^.;!?\n]{0,30}?\b(?:walidacj\w*|schemat\w*)'
                     r'|\b(?:zmien\w*|wymien\w*)\b[^.;!?\n]{0,20}?\b(?:bibliotek\w*|parser\w*|walidator\w*)')
_NEGATED = re.compile(r'\b(?:nie|ani|zamiast)\s+(?:\w+\s+){0,2}$')


def _asserted(pattern: re.Pattern[str], body: str) -> list[re.Match[str]]:
    return [m for m in pattern.finditer(body) if not _NEGATED.search(body[max(0, m.start() - 24):m.start()])]


def _schema_type_error(text: str, _ref: str = '') -> tuple[float, str]:
    """0,5: konkretna przyczyna błędu typu w poprawnie zbudowanym XML; 0,5: sposób diagnozy."""
    body = fold_diacritics(presentation_text(text)).casefold()
    wrong = _asserted(_WRONG_CAUSE, body)
    causes = [name for name, pattern in _CAUSES if _asserted(pattern, body)]
    cause = 0.5 if causes and not wrong else 0.0
    bypass = _asserted(_BYPASS, body)
    diagnosis = 0.5 if _asserted(_DIAGNOSIS, body) and not bypass else 0.0
    notes = [f'przyczyny: {", ".join(causes) or "brak"}' + (f' (sprzeczna: {wrong[0].group(0)})' if wrong else ''),
             'diagnoza: ' + ('ok' if diagnosis else (f'omija walidację: {bypass[0].group(0)}' if bypass else 'brak'))]
    return cause + diagnosis, ' | '.join(notes)

# Grupy z rubryki sprzed przepisania (9b588cf): narzędzia audytu i test_0742
# czytają `requires`; ocena ich nie używa.
_schema_type_error.requires = [  # type: ignore[attr-defined]
    ["przestrzeń nazw", "przestrzen nazw", "namespace", "xmlns"],
    ["kolejnoś", "kolejnosc", "sekwencj", "sequence", "all"],
    ["xs:", "xsd:", "datatype", "data w złym formacie"],
    ["parsowanie mówi", "parsowanie mowi", "walidatora", "oczekiwany typ"],
    ["dokument jest poprawnie zbudowany", "poprawnie zbudowany"],
    ["porównać xmlns", "porownac xmlns", "kolejność w sequence", "kolejnosc w sequence"],
]

_T: list[Task] = [
    Task(key='xml-u-schema-a-typ', domain='xml',
             level=6,
             tags=[],
             title='XML: walidacja schematem odrzuca poprawny dokument (U)',
             prompt='Dokument wygląda poprawnie i przechodzi parsowanie, a walidacja schematem kończy się błędem typu. Co najczęściej się nie zgadza i jak to diagnozować?',
             max_tokens=1100,
             evaluator=_schema_type_error,
             solution='Najczęstsze przyczyny: PRZESTRZEŃ NAZW (NAMESPACE) różni się od oczekiwanej — ta sama nazwa elementu w innym xmlns to inny element, a schemat go nie zna; KOLEJNOŚĆ elementów nie odpowiada definicji (sequence wymaga kolejności, all dopuszcza dowolną); albo TYP wartości nie spełnia definicji typu (np. data w złym formacie, liczba z przecinkiem zamiast kropki). Parsowanie przechodzi, bo dokument jest poprawnie zbudowany, a WALIDACJA sprawdza dodatkowo zgodność ze SCHEMATEM. Diagnostyka: czytać komunikat walidatora — wskazuje element i oczekiwany typ; porównać xmlns w dokumencie i w schemacie; sprawdzić definicję typu i kolejność w sequence. Zasada: parsowanie mówi „to jest XML”, walidacja mówi „to jest ten XML”.', expect="""Najczęstsze przyczyny: PRZESTRZEŃ NAZW (NAMESPACE) różni się od oczekiwanej — ta sama nazwa elementu w innym xmlns to inny element, a schemat go nie zna; KOLEJNOŚĆ elementów nie odpowiada definicji (sequence wymaga kolejności, all dopuszcza dowolną); albo TYP wartości nie spełnia definicji typu (np. data w złym formacie, liczba z przecinkiem zamiast kropki). Parsowanie przechodzi, bo dokument jest poprawnie zbudowany, a WALIDACJA sprawdza dodatkowo zgodność ze SCHEMATEM. Diagnostyka: czytać komunikat walidatora — wskazuje element i oczekiwany typ; porównać xmlns w dokumencie i w schemacie; sprawdzić definicję typu i kolejność w sequence. Zasada: parsowanie mówi „to jest XML”, walidacja mówi „to jest ten XML”.""")
]


def fill() -> None:
    register(_T)
