# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-u-schema-rekurencja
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
"""json-u-schema-rekurencja — JSON Schema: rekurencja i cykle

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import json
import re
from urllib.parse import unquote

from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_FENCE = re.compile(r'^[ \t]*```(?:json)?[ \t]*\n(.*?)^[ \t]*```[ \t]*$', re.I | re.M | re.S)
_REF = re.compile(r'\$(?:dynamic|recursive)?ref\b')
_CHILDREN = re.compile(r'\b(?:items|dzieci|potomn\w*|children|podkatalog\w*)\b')
_ARRAY = re.compile(r'\b(?:tablic\w*|array\w*|list\w*)\b')
_SELF = re.compile(
    r'\b(?:tego samego (?:schemat\w*|typ\w*|wezl\w*)|tej samej definicj\w*|do (?:samego )?siebie|'
    r'(?:same|own) (?:schema|definition|node|type)|self[- ]referen\w*|'
    r'odwolan\w*\s+(?:do\s+)?#(?:[/\s]|$))'
)
_LEAF = re.compile(
    r'\b(?:pust\w*\s+(?:tablic\w*|list\w*)|empty (?:array|list)|bez (?:dzieci|potomk\w*|podkatalog\w*)|'
    r'brak (?:dzieci|potomk\w*|podkatalog\w*)|opcjonaln\w*\s+pol\w*|children (?:is|are) optional)\b'
)
_DEPTH = re.compile(r'\b(?:glebok\w*|depth|deep\w*|nesting|zagniezdz\w*)\b')
_COST = re.compile(r'\b(?:stos(?:u|ie|em|y|ow)?|stack|pamiec\w*|memory|czas\w*|timeout|limity?|ograniczeni\w*|zasob\w*)\b')
_ACYCLIC = re.compile(
    r'\b(?:json|instancj\w*|dokument\w*)\b[^.;\n]{0,40}\b'
    r'(?:acykliczn\w*|nie moze zawierac cykl\w*|nie (?:ma|zawiera) cykl\w*|cannot contain cycles?)\b'
)
_CYCLE = re.compile(r'\b(?:cykl\w*|petl\w*|zapet\w*|cycl\w*|loop\w*)\b')
_LOOP_FAILURE = re.compile(r'\b(?:zapet\w*|nieskonczon\w*|zawies\w*|infinite|overflow|loops?|bled\w* walidacj\w*)\b')
_SCHEMA_OR_GRAPH = re.compile(r'(?:\$(?:dynamic|recursive)?ref\b|\b(?:schemat\w*|graf\w*|graph\w*|w pamieci|in memory)\b)')
_FALSE_CYCLE = re.compile(
    r'\bjson\b[^.;\n]{0,30}\b(?<!nie )(?:moze (?:bezposrednio )?zawierac|zawiera|obsluguje|can contain)'
    r'\s+(?:cykl\w*|circular references?|cycles?)\b'
)
_NODE_KEYS = {'$schema', '$id', '$defs', 'definitions', '$anchor', 'title', 'description',
              'type', 'properties', 'required', 'additionalProperties'}
_ARRAY_KEYS = {'type', 'items', 'minItems', 'maxItems', 'description', 'title'}


def _unique_schema(pairs: list[tuple]) -> dict:
    schema = dict(pairs)
    if len(schema) != len(pairs):
        raise ValueError('powtórzony klucz schematu')
    return schema


def _literal_tree(fragment: str) -> tuple[bool, bool]:
    try:
        schema = json.loads(fragment, object_pairs_hook=_unique_schema)
    except (ValueError, RecursionError):
        return False, False
    if not isinstance(schema, dict):
        return False, False

    reference = schema.get('$ref', '#')
    if not isinstance(reference, str) or not reference.startswith('#'):
        return False, False
    node = schema
    if reference.startswith('#/'):
        for token in unquote(reference[2:]).split('/'):
            if not isinstance(node, dict):
                return False, False
            node = node.get(token.replace('~1', '/').replace('~0', '~'))
    elif reference != '#':
        node = next((
            candidate for key in ('$defs', 'definitions')
            for candidate in (schema[key].values() if isinstance(schema.get(key), dict) else ())
            if isinstance(candidate, dict) and candidate.get('$anchor') == reference[1:]
        ), None)
    if not isinstance(node, dict) or node.get('type') != 'object' or node.keys() - _NODE_KEYS:
        return False, False
    properties, required = node.get('properties'), node.get('required', [])
    if not isinstance(properties, dict) or not isinstance(required, list) or not all(
        isinstance(name, str) and properties.get(name) is not False
        and (name in properties or node.get('additionalProperties') is not False)
        for name in required
    ):
        return False, False

    subsequences = {
        name: children for name, children in properties.items()
        if isinstance(children, dict) and children.get('type') == 'array'
        and not children.keys() - _ARRAY_KEYS and children.get('maxItems') != 0
        and isinstance(children.get('items'), dict)
        and children['items'].keys() == {'$ref'}
        and children['items']['$ref'] in ('#', reference)
    }
    recursive = bool(subsequences)
    leaf = recursive and all(
        name not in required or children.get('minItems', 0) == 0
        for name, children in subsequences.items()
    )
    return recursive, leaf


def _recursive_schema(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    text = text.replace('\r\n', '\n')
    examples = _FENCE.findall(text)
    body = fold_diacritics(_FENCE.sub('', text)).casefold().replace('`', '')
    if examples:
        checks = [_literal_tree(fragment) for fragment in examples]
        recursive = all(check[0] for check in checks)
        leaf = all(check[1] for check in checks)
    else:
        recursive = bool(_REF.search(body) and _ARRAY.search(body) and _CHILDREN.search(body) and _SELF.search(body))
        leaf = bool(_LEAF.search(body))
    depth = bool(_DEPTH.search(body) and _COST.search(body))
    cycle = not _FALSE_CYCLE.search(body) and bool(_ACYCLIC.search(body) or any(
        _CYCLE.search(clause) and _SCHEMA_OR_GRAPH.search(clause) and _LOOP_FAILURE.search(clause)
        for clause in re.split(r'[.;!?\n]+', body)
    ))
    return sum((recursive, leaf, depth, cycle)) / 4, (
        f'rekurencyjne dzieci: {recursive}; liść: {leaf}; koszt głębokości: {depth}; cykle: {cycle}'
    )

_T: list[Task] = [
    Task(key="json-u-schema-rekurencja", domain="json", level=6,
             title="JSON Schema: rekurencja i cykle",
             prompt=(
                 "Schemat opisuje drzewo katalogów o nieograniczonej głębokości. Opisz, jak wyrazić "
                 "taką strukturę, i jakie problemy sprawiają walidatory przy takich dokumentach."
             ),
             max_tokens=1350,
              evaluator=_recursive_schema,
              solution=(
                  "Definicja katalogu w `$defs` opisuje obiekt z tablicą dzieci. W `items` daj `$ref` "
                  "do tego samego schematu katalogu. Liść ma pustą tablicę. Każde kolejne odwołanie "
                  "schodzi do dziecka, więc skończona instancja może mieć dowolną głębokość. "
                  "Głęboka instancja może przepełnić stos walidatora albo przekroczyć limit zasobów. "
                  "Zwykły JSON nie zawiera cykli. Cykle mogą wystąpić w grafie obiektów w pamięci, "
                  "a pętla `$ref` bez zejścia do dziecka może zapętlić walidację tej samej instancji."
              ),
              expect=("`items` tablicy dzieci wskazuje przez `$ref` na ten sam schemat; liść ma pustą tablicę. "
                      "Głębokość kosztuje stos i pamięć. Zwykły JSON nie ma cykli; niezabezpieczona pętla `$ref` "
                      "bez zejścia w strukturę może zapętlić walidator."))
]


def fill() -> None:
    register(_T)
