# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-h-norweski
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
"""yaml-h-norweski — YAML: pułapka `no` i skalarów logicznych (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.util import fold_diacritics


def _norway_scalar(text: str, _ref: str = '') -> tuple[float, str]:
    body = text or ''
    prose = re.sub(r'[ \t]+', ' ', fold_diacritics(body.casefold()))
    version = r'\byaml\s+1\.2\b'
    clauses = re.split(r'(?<!\d)\.|\.(?!\d)|[;!?\n]|,\s*(?=(?:a|ale|natomiast|podczas gdy)\s)', prose)
    resolution = ' '.join(re.split(version, clause, maxsplit=1)[0] for clause in clauses)
    resolver = re.search(r'\b(?:yaml\s+1\.1|resolver\w*|niejawn\w*|automatyczn\w*|niecytowan\w*)', resolution)
    boolean = re.search(r'\b(?:false|falsz\w*|bool(?:ean)?|logiczn\w*)\b', resolution)
    # A comparison with 1.2 is not a false claim unless it asserts the bool conversion.
    wrong_version = any(re.search(
        version + r'[^,;]{0,80}?(?<!nie )\b(?:wymaga|interpretuje|traktuje|rozpoznaje)\b'
        r'[^,;]{0,55}\bno\b[`"”\']?\s+jako\s+(?:wartosc\s+logiczna\s+)?(?:false|falsz|bool(?:ean)?)\b',
        clause,
    ) for clause in clauses)
    # Inspect literal scalar syntax without loading arbitrary YAML documents.
    tag = r'(?:!!str|!<tag:yaml\.org,2002:str>)'
    quoted = [re.search(r'\bkraj[ \t]*:[ \t]*' + v + r'(?=$|[\s`,.;)])', body)
              for v in (r'"NO"', r"'NO'")]
    tagged = re.search(rf'(?<!\S|\w)(?:{tag})[ \t]+NO(?=$|[\s`,.;)])', body.replace('`', ' '))
    two = sum(m is not None for m in [*quoted, tagged]) >= 2
    correct = bool(resolver and boolean and not wrong_version and two)
    return float(correct), 'wymagane rozpoznanie boolowskie i dwa zapisy zachowujące napis NO'

_T: list[Task] = [
    Task(key="yaml-h-norweski", domain="yaml", level=4, tags=["edge", "statyczna"],
             title="YAML: pułapka `no` i skalarów logicznych (hard)",
             prompt=(
                 "Plik YAML ma wpis `kraj: NO` (kod Norwegii). Po wczytaniu w Pythonie "
                 "`yaml.safe_load` pole ma wartość `False`, a nie `\"NO\"`.\n"
                 "Wyjaśnij, dlaczego, i podaj dwa sposoby zapisania, żeby zostało napisem."
             ),
             max_tokens=550,
             evaluator=_norway_scalar,
             solution=(
                 'W YAML 1.1 (którego używa m.in. PyYAML) `no`, `yes`, `on`, `off`, `y`, '
                 '`n` są interpretowane jako BOOLEAN — `NO` to `False`. Żeby zachować '
                 'napis: (1) ująć w cudzysłowy — `kraj: "NO"` (albo `\'NO\'`), (2) użyć '
                 'jawnego tagu `!!str NO`. Uwaga: parser zgodny z YAML 1.2 (np. nowszy '
                 'Ruamel) traktuje `NO` jako napis — to źródło niezgodności między '
                 'narzędziami.'
             ),
             expect="YAML 1.1 traktuje NO jako boolean; cudzysłowy albo !!str.")
]


def fill() -> None:
    register(_T)
