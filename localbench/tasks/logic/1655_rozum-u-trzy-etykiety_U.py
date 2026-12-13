# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-u-trzy-etykiety
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""rozum-u-trzy-etykiety — Rozumowanie: trzy pudełka i wszystkie etykiety błędne (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Nazwy zawartości i etykiet zastępujemy kodami: zz_m (mieszanka), zz_a, zz_o.
_MIX = re.compile(r'jablk\w*\s*(?:i|oraz|\+|/|&|,)\s*pomarancz\w*|pomarancz\w*\s*(?:i|oraz|\+|/|&|,)\s*'
                  r'jablk\w*|mieszan\w*|oba rodzaje(?: owocow)?|obu rodzajow(?: owocow)?|obydw\w*')
_FRUIT = ((re.compile(r'jablk\w*'), ' zz_a '), (re.compile(r'pomarancz\w*'), ' zz_o '))
_Q = r'["„”“\'«»]'
_LABEL = re.compile(rf'(?:etykiet\w*|oznaczon\w*|opisan\w*|podpisan\w*|napis\w*)\s+(?:jako\s+|z napisem\s+)?'
                    rf'{_Q}?\s*zz_([amo])|{_Q}\s*zz_([amo])\s*{_Q}|pudel\w*\s+zz_([amo])')
_TAIL = r'\s*(?:(?:to|w nim|tam|w srodku|na pewno|wiec)\s+)*(?:(?:same|samych|wylacznie|tylko)\s+)?zz_([amo])'
# Zapis listy lub tabeli: „Jabłka” → pomarańcze, „Jabłka”: pomarańcze.
_ARROW = re.compile(rf'^(?:\s*{_Q})?\s*[:→=|—–-]+' + _TAIL)
_VERB = re.compile(r'\b(?:zawiera|ma|maja|sa|jest|to|kryje|lezy|leza|beda|bedzie|zostaje|zostaja|'
                   r'znajduj\w*\s+sie|musi\s+(?:byc|zawierac)|musza\s+byc)\b' + _TAIL)
_CHOICE = re.compile(r'\b(?:wyjm\w*|wyjac|wyciag\w*|wybier\w*|wybrac|wybierz|losuj\w*|wylosuj\w*|siegn\w*|'
                     r'siegam|wez|wziac|biore|otworz\w*|zajrz\w*)\b')
_HYPOTHESIS = re.compile(r'\b(?:gdyby\w*|jesli|jezeli|gdy|kiedy|zamiast)\b')
_CASE = re.compile(rf'\b(?:jesli|jezeli|gdy|kiedy|gdyby\w*|zalozmy|przyjmijmy|przypuscmy|powiedzmy|np|'
                   rf'na przyklad|wyjeto|wyjeci\w*|wyjet\w*|wylosowan\w*|wyciagniet\w*|wyciagnieci\w*)\b'
                   rf'[^.;:\n]{{0,60}}?(?<!{_Q}\s)zz_([ao])')
_CLAUSE_END = re.compile(r'[.;!?\n]')
_ALTERNATIVE = re.compile(rf'^\s*{_Q}?\s*,?\s*(?:albo|lub|czy|ewentualnie)\s+(?:z\s+)?(?:pudel\w*\s+)?'
                          rf'(?:z\s+)?(?:etykiet\w*\s+|oznaczon\w*\s+)?{_Q}?\s*zz_')
# Przy wylosowanym owocu f: etykieta -> zawartość.
_MAPPING = {'a': {'m': 'a', 'o': 'm', 'a': 'o'}, 'o': {'m': 'o', 'a': 'm', 'o': 'a'}}


def _coded(text: str) -> str:
    body = _MIX.sub(' zz_m ', fold_diacritics(presentation_text(text)).casefold())
    for pattern, code in _FRUIT:
        body = pattern.sub(code, body)
    return body


def _clause_end(body: str, start: int) -> int:
    m = _CLAUSE_END.search(body, start)
    return m.start() if m else len(body)


def _clause_start(body: str, end: int) -> int:
    starts = [m.end() for m in _CLAUSE_END.finditer(body, 0, end)]
    return starts[-1] if starts else 0


def _label(m: re.Match[str]) -> str:
    return next(g for g in m.groups() if g)


def _content(segment: str) -> str | None:
    """Zawartość przypisana etykiecie w jej zdaniu, z pominięciem zaprzeczonych orzeczeń."""
    arrow = _ARROW.search(segment)
    if arrow:
        return arrow.group(1)
    for m in _VERB.finditer(segment):
        if not re.search(r'\bnie\s+(?:\w+\s+)?$', segment[max(0, m.start() - 14):m.start()]):
            return m.group(1)
    return None


def _three_boxes(text: str, _ref: str = '') -> tuple[float, str]:
    """0,5: owoc z pudełka z etykietą mieszanki; 0,5: zawartość trzech pudełek dla wylosowanego owocu."""
    body = _coded(text)
    choices: set[str] = set()
    alternative = False
    for m in _CHOICE.finditer(body):
        if (_HYPOTHESIS.search(body[_clause_start(body, m.start()):m.start()])
                or re.search(r'\bnie\s+$', body[max(0, m.start() - 5):m.start()])):
            continue
        label = _LABEL.search(body, m.end(), _clause_end(body, m.end()))
        if label:
            choices.add(_label(label))
            alternative |= bool(_ALTERNATIVE.search(body[label.end():label.end() + 60]))
    choice = 0.5 if choices == {'m'} and not alternative else 0.0
    notes = [f'wybór: {sorted(choices) or "brak"}' + (' z alternatywą' if alternative else '')]

    cases = [(m.start(), m.group(1)) for m in _CASE.finditer(body)]
    labels = list(_LABEL.finditer(body))
    found: dict[str, set[str]] = {'a': set(), 'o': set()}
    wrong: list[str] = []
    for n, m in enumerate(labels):
        end = _clause_end(body, m.end())
        if n + 1 < len(labels):
            end = min(end, labels[n + 1].start())
        value = _content(body[m.end():end])
        if value is None:
            continue
        label = _label(m)
        case = next((f for pos, f in reversed(cases) if pos < m.start()), None)
        if value == label:
            wrong.append(f'„{label}” zawiera {value}')
        elif case is not None:
            if _MAPPING[case][label] == value:
                found[case].add(label)
            else:
                wrong.append(f'przy {case}: „{label}” zawiera {value}')
    complete = any({'a', 'o'} <= seen for seen in found.values())
    mapping = 0.5 if complete and not wrong else 0.0
    notes.append('zawartość: ' + ('ok' if mapping else (', '.join(wrong) or 'niepełna')))
    return choice + mapping, ' | '.join(notes)


_T: list[Task] = [
    Task(key='rozum-u-trzy-etykiety', domain='rozumowanie',
             level=6,
             tags=[],
             title='Rozumowanie: trzy pudełka i wszystkie etykiety błędne (U)',
             prompt='Są trzy pudełka: jedno z samymi jabłkami, jedno z samymi pomarańczami, jedno z jednymi i drugimi. Wszystkie trzy etykiety są błędne. Wolno wyjąć jeden owoc z jednego pudełka. Z którego pudełka wyjąć i jak po tym jednym owocu ustalić zawartość wszystkich trzech?',
             max_tokens=1100,
             evaluator=_three_boxes,
             solution='Owoc trzeba wyjąć z pudełka oznaczonego JABŁKA I POMARAŃCZE. Ponieważ wszystkie etykiety są BŁĘDNE, w tym pudełku na pewno NIE ma mieszanki — są w nim wyłącznie jabłka albo wyłącznie pomarańcze. Jeden owoc rozstrzyga: jeśli wyjmiemy jabłko, to pudełko zawiera same jabłka. Wtedy pudełko z etykietą „pomarańcze” nie może zawierać pomarańczy (etykieta błędna) ani samych jabłek (te już są) — więc jest to MIESZANKA, a pudełko z etykietą „jabłka” zawiera same pomarańcze. Wystarczy JEDEN owoc, bo etykiety mówią, czego w pudełku NIE MA. Wybór innego pudełka nie daje tej pewności: w pudełku „jabłka” mogą być same pomarańcze albo mieszanka, więc jeden owoc nie rozstrzyga, a w „pomarańczach” analogicznie. Kluczem jest pudełko, którego etykieta wyklucza dwie możliwości naraz.', expect="""Owoc trzeba wyjąć z pudełka oznaczonego JABŁKA I POMARAŃCZE. Ponieważ wszystkie etykiety są BŁĘDNE, w tym pudełku na pewno NIE ma mieszanki — są w nim wyłącznie jabłka albo wyłącznie pomarańcze. Jeden owoc rozstrzyga: jeśli wyjmiemy jabłko, to pudełko zawiera same jabłka. Wtedy pudełko z etykietą „pomarańcze” nie może zawierać pomarańczy (etykieta błędna) ani samych jabłek (te już są) — więc jest to MIESZANKA, a pudełko z etykietą „jabłka” zawiera same pomarańcze. Wystarczy JEDEN owoc, bo etykiety mówią, czego w pudełku NIE MA. Wybór innego pudełka nie daje tej pewności: w pudełku „jabłka” mogą być same pomarańcze albo mieszanka, więc jeden owoc nie rozstrzyga, a w „pomarańczach” analogicznie. Kluczem jest pudełko, którego etykieta wyklucza dwie możliwości naraz.""")
]


def fill() -> None:
    register(_T)
