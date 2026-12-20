# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-h-cdata-vs-escape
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
"""xml-h-cdata-vs-escape — XML: CDATA a encje (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_LT = r'(?:&lt;|&#0*60;|&#x0*3c;)'
_AMP = r'(?:&amp;|&#0*38;|&#x0*26;)'
_CDATA = re.compile(
    r'<!\[cdata\[[\s\S]*?\]\]>'
    r'|\b(?:wstaw\w*|umiesc\w*|otocz\w*|opakuj\w*|uzyj|uzyc)\b[^.;\n]{0,80}\bcdata\b'
    r'|\bcdata\b[^.;\n]{0,55}\b(?:pozwala|mozna|wstaw\w*)\b[^.;\n]{0,45}\b(?:bez|surow\w*)\b'
)
_WRONG_MAPPING = re.compile(rf'<\s*(?:na|jako|→|=)\s*{_AMP}|(?<!\w)&\s*(?:na|jako|→|=)\s*{_LT}')
_RAW = re.compile(
    r'\bcdata\b[^.;\n]{0,70}\b(?:doslown\w*|literaln\w*|surow\w*|nie (?:interpretuje|rozwija|parsuje))\b'
    r'|\b(?:doslown\w*|literaln\w*|surow\w*)\b[^.;\n]{0,45}\bcdata\b'
)
_EXPANDED = re.compile(
    r'\b(?:parser\w*|referencj\w*|encji\w*|encj\w*)\b[^.;\n]{0,80}'
    r'\b(?<!nie )(?:rozwij\w*|dekod\w*|odkod\w*|zamienia\w*|zastepuje|interpretuje)\b'
    r'|\bparser\w*\b[^.;\n]{0,70}\b(?:encj\w*|referencj\w*)\b[^.;\n]{0,65}'
    r'\b(?:zwrac\w*|oddaj\w*)\b[^.;\n]{0,45}\b(?:zamian\w*|zdekodowan\w*|oryginaln\w*)\b'
)
_WRONG_XML = re.compile(r'\bcdata\b[^.;\n]{0,55}\bjako (?:wezl\w*|tag\w*|znacznik\w*)\b')
_SECOND_DECODE = re.compile(
    r'\b(?:po odczycie|po parsowaniu|po wczytaniu)\b[^.;\n]{0,30}'
    r'\b(?<!nie )(?:trzeba|nalezy|musisz)\b[^.;\n]{0,48}\b(?:odkodow\w*|zdekodow\w*)\b'
)
_REFERENCE = (
    'Wstaw fragment w treści elementu w sekcji `<![CDATA[<b>A & B</b>]]>`, bez uciekania `<` i `&`. '
    'Albo zamień `<` na `&lt;`, a `&` na `&amp;` (np. `&lt;b>A &amp; B&lt;/b>`). '
    'W CDATA zapis pozostaje dosłowny; w zwykłym tekście parser rozwija referencje znakowe. '
    'Obie metody dają tekst, bez tworzenia węzłów HTML. `]]>` kończy CDATA; tę sekwencję można rozdzielić '
    'między sekcje albo zapisać z `&gt;` poza CDATA.'
)


def _cdata_and_escaping(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    outside_cdata = re.sub(r'<!\[cdata\[[\s\S]*?\]\]>', '', body)
    cdata = bool(_CDATA.search(body))
    escaped = bool(re.search(_LT, outside_cdata) and re.search(_AMP, outside_cdata)
                   and not _WRONG_MAPPING.search(outside_cdata))
    parser = bool(_RAW.search(body) and _EXPANDED.search(outside_cdata)
                  and not (_WRONG_XML.search(body) or _SECOND_DECODE.search(body)))
    return (cdata + escaped + parser) / 3, f'CDATA: {cdata}; obie referencje: {escaped}; parser: {parser}'

# Grupy z rubryki sprzed przepisania (d4f61dc): narzędzia audytu i test_0742
# czytają `requires`; ocena ich nie używa.
_cdata_and_escaping.requires = [  # type: ignore[attr-defined]
    ["cdata", "blok cdata"],
    ["&lt;", "&amp;", "encj", "entity"],
    ["literalny", "dosłown", "surow"],
    ["]]>", "nie zagnieżdż", "nie mozna zagniezdzic", "kończy blok", "konczy blok"],
]

_T: list[Task] = [
    Task(key="xml-h-cdata-vs-escape", domain="xml", level=4, tags=["edge", "statyczna"],
             title="XML: CDATA a encje (hard)",
             prompt=(
                 "Masz wstawić do XML fragment HTML z tagami (z `<` i `&` w treści). Opisz dwie "
                 "dostępne techniki i różnicę w zachowaniu parsera."
             ),
             max_tokens=900,
              evaluator=_cdata_and_escaping, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
