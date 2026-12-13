# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-v-xpath-atrybut-tekst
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
"""xml-v-xpath-atrybut-tekst — XML: //a/@b vs //a/text() (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_ATTR_PATH = re.compile(r'@id\b|\bpierwsz\w*')
_TEXT_PATH = re.compile(r'\btext\(\)|\bdrug\w*')
_ATTRIBUTE = re.compile(r'\batrybut\w*|\battribute\w*')
_ELEMENT_ID = re.compile(r'\b(?:element\w*|wezel\s+elementu|tag\w*)\s+[„"<]?id\b')
_DIRECT = re.compile(r'\bbezposredni\w*|\bwlasn\w*\s+(?:wezl|dzieci|tekst)\w*|\bdzieci\w*\s+tekstow\w*|'
                     r'\bdzieck\w*\s+tekstow\w*|\bchild\w*|\bnie\s+(?:obejmuje|zawiera|uwzglednia|zwraca|bierze)'
                     r'[^.;]{0,40}(?:potom|podelement|zagniezdz|pod-element)\w*|\bbez\s+(?:tekstu\s+)?(?:z\s+)?'
                     r'(?:element\w*\s+)?(?:potom|podelement|zagniezdz|pod-element)\w*')
_DESCENDANTS = re.compile(r'(?<!\bnie )\b(?:caly|calego|wszystk\w*|lacznie|razem|takze|rowniez|wraz)\b[^.;]{0,50}'
                          r'(?:potom\w*|podelement\w*|zagniezdz\w*|pod-element\w*|<tytul>)')
_EMPTY = re.compile(r'\bpust\w*|\bnic\s+nie\s+zwr\w*|\bbrak\s+(?:wynik|dopasowan)\w*|\bzero\s+wezl\w*')
_NO_ID = re.compile(r'\b(?:nie\s+ma\w*|brak\w*|bez|nie\s+posiada\w*)\s+(?:zadn\w*\s+)?(?:atrybut\w*\s+)?[„"]?id\b|'
                    r'\b(?:nie\s+ma|brak)\w*\s+(?:element\w*\s+)?ksiazk\w*')
_NO_TEXT = re.compile(r'\b(?:tylko|wylacznie|jedynie)\s+(?:pod-?)?element\w*|\b(?:tylko|wylacznie|jedynie)\s+'
                      r'(?:dzieci|potomk)\w*\s+element\w*|\b(?:nie\s+ma\w*|brak\w*|bez)\s+(?:bezposredni\w*\s+)?'
                      r'(?:tekst\w*|wezl\w*\s+tekst\w*)|\btekst\w*\s+(?:jest\s+)?(?:tylko|wylacznie|jedynie)\s+w\s+'
                      r'(?:pod|potom|dziec|zagniezdz)\w*|<ksiazka><tytul>|\bpust\w*\s+element\w*')


def _owned(body: str) -> dict[str, str]:
    """W każdym zdaniu tekst należy do najbliższego wcześniejszego wyrażenia (przed pierwszym: do pierwszego);
    zdanie bez wyrażenia (np. punkt listy pod nagłówkiem `//ksiazka/@id`) należy do ostatnio nazwanego."""
    owned = {'attr': '', 'text': ''}
    current = None
    for sentence in re.split(r'(?<=[.!?;])\s+|\n+', body):
        marks = sorted([(m.start(), m.end(), 'attr') for m in _ATTR_PATH.finditer(sentence)]
                       + [(m.start(), m.end(), 'text') for m in _TEXT_PATH.finditer(sentence)])
        if not marks and current:
            owned[current] += ' ' + sentence
        for i, (start, end, which) in enumerate(marks):
            current = which
            left = 0 if i == 0 else end
            right = marks[i + 1][0] if i + 1 < len(marks) else len(sentence)
            owned[which] += ' ' + sentence[left:start] + ' ' + sentence[end:right]
    return owned


def _xpath_attribute_text(text: str, _ref: str = '') -> tuple[float, str]:
    """Cztery części po 0,25: `@id` zwraca węzły atrybutu, `text()` tylko bezpośrednie węzły tekstu
    (nie tekst potomków), pusty `@id` przy braku atrybutu, pusty `text()` przy samych podelementach."""
    owned = _owned(fold_diacritics(presentation_text(text)).casefold())
    # „Brak id” jednoznacznie dotyczy `@id`, nawet w zdaniu bez nazwy wyrażenia.
    body = fold_diacritics(presentation_text(text)).casefold()
    attr, txt = owned['attr'], owned['text']
    parts = {
        '@id: węzły atrybutu': bool(_ATTRIBUTE.search(attr)) and not _ELEMENT_ID.search(attr),
        'text(): tylko bezpośredni tekst': bool(_DIRECT.search(txt)) and not _DESCENDANTS.search(txt),
        'pusty @id: brak atrybutu': bool(_NO_ID.search(body)) and bool(_EMPTY.search(body)),
        'pusty text(): same podelementy': bool(_NO_TEXT.search(txt)),
    }
    return sum(parts.values()) / 4, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())

_T: list[Task] = [
    Task(key="xml-v-xpath-atrybut-tekst", domain="xml", level=5, tags=["statyczna"],
             title="XML: //a/@b vs //a/text() (very hard)",
             prompt=(
                 "Czym różni się `//ksiazka/@id` od `//ksiazka/text()`? Podaj, co dokładnie zwraca "
                 "każde z nich i kiedy wyniki będą puste."
             ),
             max_tokens=600,
             evaluator=_xpath_attribute_text,
             solution=(
                 "`//ksiazka/@id` zwraca WĘZŁY ATRYBUTÓW `id` każdej książki. `//ksiazka/text()` "
                 "zwraca węzły TEKSTU będące BEZPOŚREDNIMI dziećmi książki — czyli sam tekst "
                 "między tagami, a nie tekst z pod-elementów. Wynik bywa pusty, gdy: "
                 "atrybut nie istnieje (dla @id), albo gdy tekst siedzi w pod-elementach "
                 "(`<ksiazka><tytul>X</tytul></ksiazka>` — `text()` książki jest puste), a także "
                 "gdy w XML są tylko białe znaki/formatowanie."
             ),
             expect="@id = węzły atrybutów; text() = tylko bezpośredni tekst (nie z dzieci).")
]


def fill() -> None:
    register(_T)
