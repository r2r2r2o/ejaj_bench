# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-u-merge-wielopoziomowy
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""yaml-u-merge-wielopoziomowy — YAML: merge key w kilku poziomach (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from textwrap import dedent

import yaml
from yaml.nodes import MappingNode, ScalarNode, SequenceNode

from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_FENCE = re.compile(r'^[ \t]*```([\w-]*)[ \t]*\n(.*?)^[ \t]*```[ \t]*$', re.M | re.S)
_BARE_YAML = re.compile(r'^(?:[\w.-]+:[^\n]*\n(?:[ \t]+[^\n]*\n|\n)*)+', re.M)
_MERGE_KEY = re.compile(r"""(?:^|[\s{,])(?:<<|'<<'|"<<")\s*:""", re.M)
_MERGE = 'tag:yaml.org,2002:merge'
_LOCAL = r'(?:jawn\w*|lokaln\w*|wlasn\w*|explicit\w*|zapis\w* bezposrednio)'
_INHERITED = r'(?:odziedzicz\w*|dziedziczon\w*|alias\w*|merge|inherited\w*)'
_WIN = r'(?:wygryw\w*|nadpis\w*|ma (?:priorytet|pierwszenstwo)|override\w*|takes precedence)'
_NEAR = r'[^.;\n]{0,70}?'
_PRECEDENCE = re.compile(
    rf'\b{_LOCAL}\b{_NEAR}\b(?<!nie ){_WIN}\b'
    rf'|\b{_INHERITED}\b{_NEAR}\bnie (?:zastepuje|nadpisuje)\b{_NEAR}\b{_LOCAL}\b'
    rf'|\b{_WIN}\b[ \t]+(?:klucz |wartosc )?{_LOCAL}\b'
)
_REVERSED = re.compile(
    rf'\b{_INHERITED}\b{_NEAR}\b(?<!nie ){_WIN}\b{_NEAR}\b{_LOCAL}\b'
    rf'|\b{_LOCAL}\b{_NEAR}\bnie\s+{_WIN}\b'
)


def _merge_steps(fragment: str) -> int:
    if len(fragment) > 4000:
        return 0
    try:
        root = yaml.compose(dedent(fragment), Loader=yaml.SafeLoader)
    except (yaml.YAMLError, RecursionError, ValueError):
        return 0
    if not isinstance(root, MappingNode):
        return 0

    # Compose keeps the identity of an aliased node and does not expand merges.
    # Check siblings as profiles; a nested container such as `profiles` is allowed.
    children: dict[MappingNode, set[MappingNode]] = {}
    merges: dict[MappingNode, set[MappingNode]] = {}
    pending = [root]
    while pending:
        mapping = pending.pop()
        if mapping in children:
            continue
        keys = set()
        children[mapping] = set()
        merges[mapping] = set()
        for key, value in mapping.value:
            if not isinstance(key, ScalarNode) or (key.tag, key.value) in keys:
                return 0
            keys.add((key.tag, key.value))
            if key.tag == _MERGE:
                parents = value.value if isinstance(value, SequenceNode) else [value]
                if not all(isinstance(parent, MappingNode) and parent is not mapping for parent in parents):
                    return 0
                merges[mapping].update(parents)
                pending.extend(parents)
            elif isinstance(value, MappingNode):
                children[mapping].add(value)
                pending.append(value)

    steps = 0
    for siblings in children.values():
        for profile in siblings:
            for parent in merges[profile] & siblings:
                grandparents = (merges[parent] & siblings) - {profile}
                if grandparents:
                    return 2
                steps = 1
    return steps


def _yaml_merge(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    text = text.replace('\r\n', '\n')
    examples = [block for language, block in _FENCE.findall(text) if language.lower() in {'', 'yaml', 'yml'}]
    prose = _FENCE.sub('', text)
    if not examples:
        examples = _BARE_YAML.findall(prose + '\n')
        prose = _BARE_YAML.sub('', prose + '\n')
    body = fold_diacritics(prose.replace('`', '')).casefold()
    steps = min((_merge_steps(example) for example in examples if _MERGE_KEY.search(example)), default=0)
    precedence = bool(_PRECEDENCE.search(body) and not _REVERSED.search(body))
    return steps / 4 + precedence / 2, f'etapy dziedziczenia: {steps}; pierwszeństwo jawnego klucza: {precedence}'

# Wzorzec jest zarazem `solution` (test_0745) i `expect`.
_REFERENCE = """```yaml
baza: &baza
  port: 80
  timeout: 10
srodowisko: &srodowisko
  <<: *baza
  timeout: 20
produkcja:
  <<: *srodowisko
  port: 443
```
W każdej mapie jawny klucz wygrywa z odziedziczonym: produkcja dostaje port 443 i timeout 20."""

_T: list[Task] = [
    Task(key="yaml-u-merge-wielopoziomowy", domain="yaml", level=6, tags=["statyczna"],
             title="YAML: merge key w kilku poziomach (ultra hard)",
             prompt=(
                 "Masz trzy definicje: bazową, środowiskową i produkcyjną, gdzie każda dziedziczy "
                 "z poprzedniej. Zaprojektuj to w YAML i omów, co wygrywa przy konflikcie."
             ),
             max_tokens=1250,
              evaluator=_yaml_merge,
              solution=_REFERENCE,
              expect=_REFERENCE,
              )
]


def fill() -> None:
    register(_T)
