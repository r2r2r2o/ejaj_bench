# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-pointer
# verifier_kind=consistency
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
"""json-h-pointer — JSON Pointer i escapowanie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from urllib.parse import unquote

from localbench.answer_fields import scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_DOCUMENT = {'a/b': 1, 'm~n': 2, 'c': {'d': 3}}
_TARGETS = {'/a~1b', '/m~0n'}
_PATH = r'(?<![\w/.$%-])#?/[\w~/%+-]+'
_NUM = r'[+-]?\d{1,40}(?:[.,]\d{1,40})?(?!\w|[.,]\d|\s*[/+*−-]\s*\d)'
_FORWARD = re.compile(
    rf'(?P<path>{_PATH})[\s"„”]*[),]?\s*(?P<neg>nie\s+)?'
    rf'(?:zwr[oó]ci|zwr[oó]t\w*|zwraca|daje|wskazuje\s+na|ma\s+warto[śs][ćc]|=|:|→|->|⇒|\|)'
    rf'\s*(?P<value_neg>nie\s+)?(?:(?:liczb[ęe]|warto[śs][ćc])\s+)?(?P<value>{_NUM})', re.I
)
_BACKWARD = re.compile(
    rf'(?<![\w.,+-])(?P<value>{_NUM})\s*(?:←|<-|to\s+warto[śs][ćc]\s+pod|'
    rf'znajduje\s+si[ęe]\s+pod|(?:odczytujemy|uzyskamy)\s+(?:za\s+pomoc[ąa]|spod))'
    rf'\s*["„”]?(?P<path>{_PATH})', re.I
)
_ESCAPE = r'(?<![\w/~])~[01](?![\w~/])'
_CHAR = r'(?:\bukosnik\w*\b|\btyld\w*\b|(?<![\w/~])[~/](?![\w~/]))'
_MAP = re.compile(
    rf'(?P<src>{_CHAR}|{_ESCAPE})[ \t]*(?:koduje\s+sie\s+jako|escapuje\s+sie\s+jako|'
    rf'(?:koduje|kodujemy|zapisuje|zapisujemy|oznaczamy|escapuje)\s+(?:sie\s+)?jako|'
    rf'zamieniamy\s+na|podstawiamy\s+za|jako|dla|za|na|(?P<arrow>→|->|⇒|↦)|=|:)'
    rf'\s*(?P<dst>{_CHAR}|{_ESCAPE})'
)
_ORDER = re.compile(rf'\b(?:najpierw|pierwsz\w*\s+jest)\s+[^.;\n]{{0,65}}?({_ESCAPE})'
                    rf'[^.;\n]{{0,65}}?\b(?:potem|nastepnie|pozniej)\b[^.;\n]{{0,45}}?({_ESCAPE})')
_NOTATION = r'\b(?:json\s*path|x\s*path|notacj\w*\s+kropkow\w*|skladni\w*\s+kropkow\w*)\b'
_DISTINCT = re.compile(
    rf'(?:\bnie\s+(?:jest\s+(?:zapytaniem\s+w\s+)?|(?:wolno\s+)?mylic\s+z\s+|'
    rf'(?:uzywa|stosuje)\s+)?|\bbez\s+|\binn\w*\s+(?:notacj\w*|skladni\w*)\s+niz\s+|'
    rf'\bw\s+odroznieniu\s+od\s+){_NOTATION}'
)
_EQUIVALENT = re.compile(
    rf'\bjson\s*pointer\s+(?:i|oraz)\s+{_NOTATION}\s+(?P<neg>nie\s+)?'
    rf'(?:sa|to)\s+(?:dokladnie\s+)?(?:ta\s+sama|tym\s+samym|synonim\w*|identyczn\w*)'
)
_IS_NOTATION = re.compile(rf'\b(?P<neg>nie\s+)?(?:to|jest)\s+(?:po\s+prostu\s+|dokladnie\s+)?{_NOTATION}')


def _resolve(path: str) -> object:
    """RFC 6901 §§4, 6: decode URI fragment first, then ~1 before ~0 per token."""
    if path.startswith('#'):
        path = unquote(path[1:])
    if not path.startswith('/'):
        return None
    node: object = _DOCUMENT
    for token in path[1:].split('/'):
        if not isinstance(node, dict) or re.search(r'~(?![01])', token):
            return None
        node = node.get(token.replace('~1', '/').replace('~0', '~'))
    return node


def _escape_char(token: str) -> str:
    if token.startswith('ukosnik'):
        return '/'
    if token.startswith('tyld'):
        return '~'
    return token


def _eval_pointer(text: str, _ref: str) -> tuple[float, str]:
    body = re.sub(r'`+|\*\*|__', '', text or '')
    hits = set()
    bad_result = False
    for match in [*_FORWARD.finditer(body), *_BACKWARD.finditer(body)]:
        path = match['path']
        expected = _resolve(path)
        correct = isinstance(expected, int) and scalar(match['value']) == expected
        captures = match.groupdict()
        negated = bool(captures.get('neg') or captures.get('value_neg'))
        bad_result |= correct == negated
        if correct and not negated:
            hits.add(unquote(path[1:]) if path.startswith('#') else path)

    prose = fold_diacritics(body.casefold())
    rules = set()
    bad_rule = False
    # Check each asserted mapping, not the mere presence of escape sequences.
    expected_rules = {frozenset(('/', '~1')), frozenset(('~', '~0'))}
    for clause in re.split(r'[.;\n]', prose):
        decode = bool(re.search(r'\b(?:dekod|odkod|rozkod|odczyt)\w*', clause))
        encode = bool(re.search(r'\b(?:kodow|zakod|escap)\w*', clause))
        for mapping in _MAP.finditer(clause):
            src, dst = map(_escape_char, (mapping['src'], mapping['dst']))
            pair = frozenset((src, dst))
            good = pair in expected_rules
            if mapping['arrow'] and decode != encode:
                good &= (src in ('~0', '~1')) == decode
            if re.search(r'\bnie\s*$', clause[:mapping.start()]):
                bad_rule |= good
                continue
            bad_rule |= not good
            if good:
                rules.add(pair)
        # A token-level worked transformation also demonstrates the rule.
        if re.search(r'(?<![\w/~])a/b\s*(?:→|->)\s*a~1b\b', clause):
            rules.add(frozenset(('/', '~1')))
        if re.search(r'(?<![\w/~])m~n\s*(?:→|->)\s*m~0n\b', clause):
            rules.add(frozenset(('~', '~0')))
        for order in _ORDER.finditer(clause):
            if decode != encode:
                bad_rule |= order.groups() != (('~1', '~0') if decode else ('~0', '~1'))

    identities = [*_EQUIVALENT.finditer(prose), *_IS_NOTATION.finditer(prose)]
    distinct = bool(_DISTINCT.search(prose) or any(m['neg'] for m in identities))
    same = any(not m['neg'] for m in identities)
    checks = {'oba wskaźniki i wyniki': _TARGETS <= hits, 'reguły escapowania': rules == expected_rules,
              'różnica notacji': distinct}
    if bad_result or bad_rule or same:
        return min(0.3, 0.3 * sum(checks.values())), 'sprzeczny wynik, escapowanie lub opis notacji'
    count = sum(checks.values())
    return (1.0 if count == 3 else 0.3 * count), ' | '.join(k for k, ok in checks.items() if not ok) or 'ok'

_T: list[Task] = [
    Task(key="json-h-pointer", domain="json", level=4, tags=["edge", "statyczna"],
             title="JSON Pointer i escapowanie",
             prompt=(
                 "Wskaż, co zwróci odwołanie do dokumentu `{\"a/b\": 1, \"m~n\": 2, \"c\": {\"d\": 3}}` "
                 "ścieżką prowadzącą do klucza zawierającego ukośnik, a potem do klucza z tyldą. "
                 "Wyjaśnij regułę zapisu i powiedz, czego NIE wolno pomylić z tą notacją."
             ),
             max_tokens=550,
             evaluator=_eval_pointer,
             solution=(
                 "Klucz zawierający ukośnik zapisujemy z escapowaniem: `a/b` → `a~1b`, więc "
                 "wskaźnik `/a~1b` zwraca 1. Tyldę escapuje się jako `~0` (klucz `m~n` → `m~0n`, "
                 "wskaźnik `/m~0n` zwraca 2). Kolejność ma znaczenie: NAJPIERW zamieniamy `~` na "
                 "`~0`, a potem `/` na `~1`, bo odwrotna kolejność zepsułaby wynik. Tego zapisu "
                 "nie wolno mylić z JSONPath ani XPath — Pointer jest zwykłą ścieżką z ukośnikami, "
                 "bez kropkowej notacji i bez filtrów."
             ),
             expect="""~1 dla ukośnika, ~0 dla tyldy, najpierw ~0 potem ~1; to nie JSONPath.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odwrotna kolejno, najpierw ~1, ~1 przed ~0, kolejność.""")
]


def fill() -> None:
    register(_T)
