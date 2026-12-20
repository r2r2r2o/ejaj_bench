# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-u-mieszany-model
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
"""xml-u-mieszany-model — XML: model mieszany i jego modelowanie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET

from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_NS = 'http://www.w3.org/2001/XMLSchema'
_XS = f'{{{_NS}}}'
_FENCE = re.compile(r'^[ \t]*```([\w-]*)[ \t]*\n(.*?)^[ \t]*```[ \t]*$', re.M | re.S)
_INLINE_PARAGRAPH = re.compile(r'<(p|akapit|para|paragraph)(?![\w:-])[^<>]*>.*?</\1\s*>', re.S)
_INLINE_MODEL = re.compile(
    r'\b(?:przeplat\w*|mieszaj\w*|otacz\w*)\b[^.;\n]{0,80}\btekst\w*\b[^.;\n]{0,80}\b(?:element\w*|znacznik\w*|<b>)'
    r'|\btekst\w*\b[^.;\n]{0,60}\bprzeplat\w*\b[^.;\n]{0,60}\b(?:element\w*|znacznik\w*)'
)
_ANNOTATED_TYPE = re.compile(r"""\bmixed\s*=\s*['"](?:true|1)['"]""")
_TERMINALS = re.compile(r'(?<!\w)b\b[^.;\n]{0,45}\bi\b')
_CHOICE = re.compile(r'\b(?:choice|wybor\w*)\b')
_REPEAT = re.compile(r'\b(?:powtarz\w*|wielokrotn\w*|unbounded)\b')
_PROCESS = re.compile(
    r'\b(?:czytaj\w*|przetwarz\w*|zachow\w*|odtwarza\w*|obchodz\w*|iteruj\w*)\b'
    r'[^.;\n]{0,95}\b(?:kolejnosc\w*|porzadk\w* dokumentu)\b'
    r'|\b(?:kolejnosc\w*|porzadk\w* dokumentu)\b[^.;\n]{0,65}\b(?:zachow\w*|ma znaczenie)\b'
    r'|\b(?:parser\w*|dom|zdarzeni\w*|childnodes)\b[^.;\n]{0,65}'
    r'\b(?:naprzemien\w*|przeplat\w*)\b'
)
_IGNORE_ORDER = re.compile(r'\b(?:ignorow\w*|pomin\w*)\s+(?:mozna\s+)?kolejnosc\b|\bkolejnosc nie ma znaczenia\b')
_REFERENCE = """W XML akapit ma tekst przeplatany elementami:

```xml
<p>To <b>ważne</b> i <i>nowe</i> zdanie.</p>
```

W XSD tekst dopuszcza `mixed="true"`, a powtarzalny wybór dotyczy elementów:

```xml
<xs:complexType mixed="true">
  <xs:choice minOccurs="0" maxOccurs="unbounded">
    <xs:element name="b" type="xs:string"/>
    <xs:element name="i" type="xs:string"/>
  </xs:choice>
</xs:complexType>
```

Czytaj tekst i elementy w kolejności dokumentu, także tekst po znaczniku zamykającym.
Zachowuj znaczące spacje; sam `text()` nie odtwarza elementów ani ich położenia."""


def _literal_fragment(source: str) -> ET.Element | None:
    if len(source) > 8000 or re.search(r'<!\s*(?:DOCTYPE|ENTITY)\b', source, re.I):
        return None
    source = re.sub(r'\A\s*<\?xml\s+[^?]*\?>', '', source, count=1)
    try:
        return ET.fromstring(f'<fragment xmlns:xs="{_NS}" xmlns:xsd="{_NS}">{source}</fragment>')
    except ET.ParseError:
        return None


def _repeating_inline_elements(particle: ET.Element, repeated: bool = False) -> bool:
    maximum = particle.get('maxOccurs', '1')
    repeated = repeated or maximum == 'unbounded' or (maximum.isdecimal() and len(maximum) <= 8 and int(maximum) > 1)
    if repeated and particle.tag == _XS + 'choice':
        names = {node.get('name', node.get('ref', '')).split(':')[-1] for node in particle
                 if node.tag == _XS + 'element'}
        if {'b', 'i'} <= names:
            return True
    return any(_repeating_inline_elements(child, repeated) for child in particle
               if child.tag in {_XS + 'choice', _XS + 'sequence'})


def _mixed_content(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    text = text.replace('\r\n', '\n')
    prose = _FENCE.sub('', text)
    body = fold_diacritics(prose.replace('`', '')).casefold()
    samples = [source for language, source in _FENCE.findall(text) if language.lower() in {'', 'xml', 'xsd'}]
    samples.extend(match[0] for match in _INLINE_PARAGRAPH.finditer(prose))
    schema_facts = []
    xml_model = False
    for source in samples:
        fragment = _literal_fragment(source)
        if fragment is None:
            continue
        types = list(fragment.iter(_XS + 'complexType'))
        if types:
            schema_facts.append((
                any(node.get('mixed') in {'true', '1'} for node in types),
                any(_repeating_inline_elements(node) for node in types),
            ))
        else:
            xml_model |= any(
                any(child.tag.rsplit('}', 1)[-1] in {'b', 'i'} for child in node)
                and (bool((node.text or '').strip()) or any((child.tail or '').strip() for child in node))
                for node in fragment.iter() if node is not fragment
            )
    xml_model = bool(xml_model or (_INLINE_MODEL.search(body) and _TERMINALS.search(body)))
    if schema_facts:
        mixed = all(fact[0] for fact in schema_facts)
        children = all(fact[1] for fact in schema_facts)
    else:
        mixed = bool(_ANNOTATED_TYPE.search(body))
        children = bool(_TERMINALS.search(body) and _CHOICE.search(body) and _REPEAT.search(body))
    processing = bool(_PROCESS.search(body) and not _IGNORE_ORDER.search(body))
    return (xml_model + mixed + children + processing) / 4, (
        f'model XML: {xml_model}; mixed: {mixed}; elementy XSD: {children}; kolejność węzłów: {processing}'
    )

# Grupy z rubryki sprzed przepisania (d4f61dc): narzędzia audytu i test_0742
# czytają `requires`; ocena ich nie używa.
_mixed_content.requires = [  # type: ignore[attr-defined]
    ["mixed", "mixed=\"true\"", "mieszan", "model mieszany", "mixed"],
    ["tekst i element", "tekstu i element", "przeplatan", "przeplata", "interlinia"],
    ["text()", "węzły tekst", "wezly tekst", "in-order", "kolejno", "kolejność tekstu"],
    ["sequence", "choice", "xs:choice", "wybór", "wybor", "naprzemien"],
    ["normaliz", "whitespace", "białe znaki", "biale znaki", "spacj"],
    ["nie można", "nie mozna", "utrudnion", "utrudnia", "komplikacj", "trudn"],
]

_T: list[Task] = [
    Task(key="xml-u-mieszany-model", domain="xml", level=6, tags=["statyczna"],
             title="XML: model mieszany i jego modelowanie (ultra hard)",
             prompt=(
                 "Potrzebujesz oznaczyć fragmenty tekstu (np. `<b>`, `<i>`) w akapitach. Jak "
                 "modelować to w XML i XSD, i co to robi z przetwarzaniem?"
             ),
             max_tokens=2000,
              evaluator=_mixed_content, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
