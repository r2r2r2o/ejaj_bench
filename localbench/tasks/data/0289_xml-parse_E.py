# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-parse
# verifier_kind=exec
# execution_requirement=always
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""xml-parse — Parsowanie XML (Python)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="xml-parse", domain="xml", level=2, lang="pl",
        title="Parsowanie XML (Python)",
        prompt=(
            "Napisz `scifi_titles(xml_text)` zwracające listę tytułów książek z atrybutem genre='scifi' "
            "i rokiem > 1960, w kolejności dokumentu. Użyj `xml.etree.ElementTree`.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=800, kind="code",
        data_files={
            "library.xml": (
                '<library><book id="1" genre="scifi"><title>Dune</title><year>1965</year></book>'
                '<book id="2" genre="fantasy"><title>Hobbit</title><year>1937</year></book>'
                '<book id="3" genre="scifi"><title>Solaris</title><year>1961</year></book>'
                '<book id="4" genre="scifi"><title>Foundation</title><year>1951</year></book></library>'
            )
        },
        test_code="""
def _test():
    xml = open('library.xml').read()
    r = scifi_titles(xml)
    assert r == ['Dune', 'Solaris'], r
    print('PASS')

_test()
""",
        solution="""
import xml.etree.ElementTree as ET

def scifi_titles(xml_text):
    root = ET.fromstring(xml_text)
    out = []
    for book in root.findall('book'):
        if book.get('genre') == 'scifi':
            year = int(book.findtext('year'))
            if year > 1960:
                out.append(book.findtext('title'))
    return out
""",
        expect="""
import xml.etree.ElementTree as ET

def scifi_titles(xml_text):
    root = ET.fromstring(xml_text)
    out = []
    for book in root.findall('book'):
        if book.get('genre') == 'scifi':
            year = int(book.findtext('year'))
            if year > 1960:
                out.append(book.findtext('title'))
    return out
""",
    )
]


def fill() -> None:
    register(_T)
