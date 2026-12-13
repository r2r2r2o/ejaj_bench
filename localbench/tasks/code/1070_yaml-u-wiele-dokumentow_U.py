# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-u-wiele-dokumentow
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""yaml-u-wiele-dokumentow — YAML: kilka dokumentów w jednym pliku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_C = r'[^.;\n]{0,60}?'
_HANDLE = re.compile(
    r'\b(?:safe_load_all|load_all|full_load_all|unsafe_load_all|loadall|parsealldocuments|parse_all|eval-all)\b'
    r'|\byq\s+(?:ea|eval-all)\b'
    rf'|\b(?:wczyt\w*|czyt\w*|parsuj\w*|iteruj\w*|przetwarz\w*|przejd\w*|przechodz\w*|odczyt\w*|zbier\w*|ladu\w*|'
    rf'zaladu\w*|obsluz\w*|load\w*|read\w*|iterat\w*){_C}\b(?:wszystk\w*|kazd\w*|kolejn\w*|all|every|each)\s+'
    rf'(?:\w+\s+)?(?:dokument\w*|documents?)'
    rf'|\bw\s+petli\b{_C}\bdokument\w*|\bdokument\w*{_C}\bw\s+petli\b')
_WRONG_HANDLE = re.compile(
    r'\bsafe_load\b(?!_)[^.;\n]{0,30}?\bw\s+petli|\bw\s+petli\b[^.;\n]{0,30}?\bsafe_load\b(?!_)'
    r'|\b(?:usun\w*|wytnij|skasuj\w*|wyrzuc\w*)\b[^.;\n]{0,30}?(?:separator\w*|---|mysln\w*)'
    r'|\b(?:polacz\w*|scal\w*|sklej\w*)\b[^.;\n]{0,40}?\bjeden\s+dokument'
    r'|---[^.;\n]{0,20}?\b(?:to|jest|oznacza)\s+komentarz')
_CAVEATS = (
    ('dokumenty są niezależne', re.compile(
        rf'\b(?:kazdy|osobn\w*|niezalezn\w*|odrebn\w*)\b{_C}\bdokument\w*|\bdokument\w*{_C}\b(?:niezalezn\w*|osobn\w*|'
        rf'odrebn\w*|osobno)\b|\b(?:kotwic\w*|alias\w*|anchor\w*)\b{_C}\bnie\s+(?:\w+\s+){{0,2}}(?:przechodz\w*|'
        rf'dziala\w*|obowiazuj\w*|siega\w*|sa\s+wspoln\w*|dziel\w*|wspoldziel\w*)')),
    ('generator do skonsumowania', re.compile(r'\bgenerator\w*|\bleniw\w*|\blazy\b|\blist\(')),
    ('puste dokumenty', re.compile(r'\bpust\w*\s+dokument\w*|\bdokument\w*\s+pust\w*|\bnone\b')),
    ('obsługa przez narzędzie', re.compile(
        rf'\b(?:narzedz\w*|parser\w*|bibliotek\w*|aplikacj\w*|program\w*)\b{_C}\b(?:obsluguj\w*|wspier\w*|opcj\w*|'
        rf'flag\w*|tryb\w*|ustawieni\w*|niekonsekwentn\w*)|\b(?:kubernetes|kubectl|k8s|manifest\w*|helm)\b')),
    ('kontrola liczby dokumentów', re.compile(rf'\b(?:policz\w*|liczb\w*)\b{_C}\b(?:separator\w*|dokument\w*|obiekt\w*)')),
    ('kolejność dokumentów', re.compile(r'\bkolejnos\w*\s+(?:\w+\s+)?dokument\w*')),
    ('walidacja każdego dokumentu', re.compile(rf'\bwalid\w*\b{_C}\b(?:osobn\w*|kazd\w*)')),
    ('bezpieczny loader', re.compile(r'\bbezpieczn\w*\s+(?:\w+\s+)?(?:loader\w*|wczytywan\w*|ladowan\w*)|'
                                     r'\b(?:nie\s+uzywaj|unikaj)\s+(?:\w+\s+)?(?:yaml\.)?load_all')),
)
_WRONG_CAVEAT = re.compile(
    r'\b(?:kotwic\w*|alias\w*|anchor\w*)\b[^.;\n]{0,80}?\b(?:sa\s+)?(?:dostepn\w*|widoczn\w*|dziala\w*|obowiazuj\w*)\b'
    r'[^.;\n]{0,40}?\b(?:wszystkich|kolejnych|innych|nastepnych)')
_NEGATED = re.compile(r'\b(?:nie|zamiast|ani)\s+(?:\w+\s+){0,2}$')


def _asserted(pattern: re.Pattern[str], body: str) -> list[re.Match[str]]:
    return [m for m in pattern.finditer(body) if not _NEGATED.search(body[max(0, m.start() - 20):m.start()])]


def _multi_documents(text: str, _ref: str = '') -> tuple[float, str]:
    """0,5: wczytanie wszystkich dokumentów strumienia; 0,5: co najmniej jedna trafna uwaga konfiguracyjna."""
    body = fold_diacritics(presentation_text(text)).casefold()
    wrong = _asserted(_WRONG_HANDLE, body)
    handle = 0.5 if _asserted(_HANDLE, body) and not wrong else 0.0
    caveats = [name for name, pattern in _CAVEATS if pattern.search(body)]
    wrong_caveat = _asserted(_WRONG_CAVEAT, body)
    caveat = 0.5 if caveats and not wrong_caveat and not wrong else 0.0
    return handle + caveat, (('obsługa: ok' if handle else (f'obsługa błędna: {wrong[0].group(0)}' if wrong
                                                            else 'obsługa: brak')) +
                             ' | uwagi: ' + (', '.join(caveats) or 'brak') +
                             (f' (błędna: {wrong_caveat[0].group(0)})' if wrong_caveat else ''))

_T: list[Task] = [
    Task(key='yaml-u-wiele-dokumentow', domain='yaml',
             level=6,
             tags=[],
             title='YAML: kilka dokumentów w jednym pliku (U)',
             prompt='Plik zawiera kilka dokumentów rozdzielonych linią trzech myślników, a narzędzie wczytuje tylko pierwszy. Jak to obsłużyć poprawnie i o czym pamiętać przy konfiguracji?',
             max_tokens=1100,
             evaluator=_multi_documents,
             solution='Trzy myślniki to separator DOKUMENTÓW — plik jest strumieniem wielu dokumentów, a standardowy odczyt jednym wywołaniem zwraca TYLKO pierwszy. Trzeba czytać w PĘTLI i zbierać WSZYSTKIE dokumenty, albo użyć funkcji, która robi to od razu. W KONFIGURACJI i manifestach (np. Kubernetes) to standard: jeden plik, wiele obiektów. Uwagi: komentarz na początku i karcz wielu dokumentów wpływa na to, gdzie postawić separator; a narzędzia bywają niekonsekwentne, więc warto sprawdzić, czy obsługują wszystkie dokumenty. Diagnostyka: policzyć separatory w pliku i porównać z liczbą wczytanych obiektów.', expect="""Trzy myślniki to separator DOKUMENTÓW — plik jest strumieniem wielu dokumentów, a standardowy odczyt jednym wywołaniem zwraca TYLKO pierwszy. Trzeba czytać w PĘTLI i zbierać WSZYSTKIE dokumenty, albo użyć funkcji, która robi to od razu. W KONFIGURACJI i manifestach (np. Kubernetes) to standard: jeden plik, wiele obiektów. Uwagi: komentarz na początku i karcz wielu dokumentów wpływa na to, gdzie postawić separator; a narzędzia bywają niekonsekwentne, więc warto sprawdzić, czy obsługują wszystkie dokumenty. Diagnostyka: policzyć separatory w pliku i porównać z liczbą wczytanych obiektów.""")
]


def fill() -> None:
    register(_T)
