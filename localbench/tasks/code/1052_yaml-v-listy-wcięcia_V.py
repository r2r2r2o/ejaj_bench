# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-v-listy-wcięcia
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
"""yaml-v-listy-wcięcia — YAML: lista w mapie i mapa w liście (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from textwrap import dedent

import yaml

from localbench.tasks import Task, register
from localbench.tasks._internal.deployment_review import _UniqueLoader
from localbench.util import fold_diacritics


def _nested_lists(fragment: str) -> bool:
    try:
        # Mały przykład danych, bez redefinicji map przez aliasy.
        if len(fragment) > 4000 or any(isinstance(token, (yaml.tokens.AliasToken, yaml.tokens.TagToken))
                                        for token in yaml.scan(fragment)):
            return False
        data = yaml.load(dedent(fragment), Loader=_UniqueLoader)
    except (yaml.YAMLError, RecursionError, ValueError, TypeError):
        return False
    lists = [v for v in data.values() if isinstance(v, list)] if isinstance(data, dict) else [data]
    return any(isinstance(objects, list) and bool(objects)
               and all(isinstance(obj, dict) and any(isinstance(v, list) for v in obj.values())
                       for obj in objects) for objects in lists)


_FENCED_BLOCK = re.compile(r'^[ \t]*```([-\w]*)[ \t]*\n(.*?)^[ \t]*```[ \t]*$', re.M | re.S)


def _yaml_lists(text: str, _ref: str = '') -> tuple[float, str]:
    text = text.replace('\r\n', '\n')
    blocks = _FENCED_BLOCK.findall(text)
    examples = [block for language, block in blocks if language.casefold() in {'', 'yaml', 'yml', 'json'}]
    prose = fold_diacritics(_FENCED_BLOCK.sub('', text)).lower()
    if examples and not all(_nested_lists(example) for example in examples):
        return 0.0, 'przykład nie jest listą obiektów z listą w każdym obiekcie'
    if re.search(r'\b(?:wylacznie tabulatorami|wciecia nie wplywaja|nie spacj\w*)\b', prose):
        return 0.0, 'sprzeczna reguła wcięć'
    spaces = re.search(r'\bspacj\w*\b', prose)
    aligned = re.search(r'\b(?:wyrown\w*|tej samej kolumnie|to samo wciecie|tym samym poziomie)\b', prose)
    nesting = re.search(r'\b(?:glebiej|zagniezdz\w*|dodatkowe wciecie|pod\b[^.\n]{0,40}\bklucz\w*)', prose)
    syntax = re.search(r'\bmyslnik\w*\b', prose) and re.search(r'\b(?:klucz\w*|map\w*)\b', prose)
    structure = bool(examples or (syntax and nesting))
    block_layout = any(language.casefold() in {'', 'yaml', 'yml'}
                       and re.search(r'(?m)^\s*-\s+', block) for language, block in blocks)
    indentation = bool(spaces and aligned and (nesting or block_layout))
    return (int(structure) + int(indentation)) / 2, (
        f'struktura listy obiektów={structure}, reguły wcięcia={indentation}'
    )

_T: list[Task] = [
    Task(key="yaml-v-listy-wcięcia", domain="yaml", level=5, tags=["statyczna"],
             title="YAML: lista w mapie i mapa w liście (very hard)",
             prompt=(
                 "Konfiguracja ma listę obiektów, z których każdy ma własną listę. Plik się "
                 "wczytuje, ale struktura jest inna niż oczekiwano. Jak czytać i pisać takie "
                 "zagnieżdżenia, żeby nie było pomyłek?"
             ),
             max_tokens=1050,
             evaluator=_yaml_lists,
             solution=(
                 "Reguła: MYŚLNIK otwiera element listy, a DWUKROPEK — klucz mapy. Elementy tej "
                 "samej listy muszą zaczynać się w TEJ SAMEJ KOLUMNIE (to samo WCIĘCIE). Klucz "
                 "zagnieżdżonej listy piszemy na tym samym poziomie co inne klucze obiektu, a jej "
                 "elementy wchodzą o dodatkowe WCIĘCIE. Wcięcie robią wyłącznie SPACJE — tabulator "
                 "jest błędem składni."
             ),
             expect="""Myślnik = element listy, dwukropek = klucz; równa kolumna, tylko spacje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ten sam poziom, tej samej kolumnie, równo, rowno, wyrównan.""")
]


def fill() -> None:
    register(_T)
