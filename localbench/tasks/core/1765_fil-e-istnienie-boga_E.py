# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-e-istnienie-boga
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""fil-e-istnienie-boga — Ontologia: dowód ontologiczny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_NOT = r'(?<!\bnie )'
# Kant: istnienie nie jest predykatem/cechą, nie dodaje niczego do pojęcia, nie czyni większym.
_NOT_A_PREDICATE = re.compile(
    r'\bistnieni\w*\b[^.!?;]{0,40}?\bnie\s+(?:jest|stanowi)\s+(?:\w+\s+){0,2}?'
    r'(?:predykat|cech|wlasnosci|przymiot|atrybut|doskonalosci|orzecznik)\w*|'
    r'\bistnieni\w*\b[^.!?;]{0,40}?\bnie\s+(?:dodaje|doklada|dodaja|zwieksza|powieksza|czyni)\b|'
    r'\btraktuje\s+(?:\w+\s+){0,2}istnienie\s+(?:\w+\s+){0,2}?jako\s+(?:\w+\s+){0,2}?'
    r'(?:predykat|cech|wlasnosc|przymiot|atrybut|doskonalosc)\w*'
)
# Nieuprawnione przejście od pojęcia (definicji, myśli) do istnienia w rzeczywistości.
_CONCEPT_TO_REALITY = re.compile(
    r'\bz\s+(?:samego\s+|samej\s+)?(?:pojeci|definicj|mysl|idei|wyobrazeni)\w*\b[^.!?;]{0,60}?'
    r'\bnie\s+(?:mozna|da\s+sie|wynika)\b|'
    r'\bnie\s+(?:mozna|da\s+sie)\s+(?:\w+\s+){0,4}?(?:wyprowadzic|wywnioskowac|wnioskowac|dowiesc|udowodnic)'
    r'\b[^.!?;]{0,40}?\bistnieni\w*\b[^.!?;]{0,30}?\bz\s+(?:samego\s+|samej\s+)?'
    r'(?:pojeci|definicj|mysl|idei)\w*|'
    r'\b(?:przejsci|przechodz|przeskok|przeskakuj)\w*\s+(?:od|z)\s+(?:\w+\s+){0,2}?(?:pojeci|definicj|mysl|idei|umysl)\w*\s+'
    r'(?:\w+\s+){0,4}?(?:do|na)\s+(?:\w+\s+){0,2}?(?:rzeczywist|istnieni)\w*'
)
# Gaunilon: to samo rozumowanie „dowodzi” istnienia najdoskonalszej wyspy.
_GAUNILO = re.compile(r'\bgaunil\w*|\b(?:doskonal|najdoskonal|najwieksz|idealn)\w*\s+wysp\w*')
# Wpisanie istnienia w definicję zakłada tezę.
_BEGS_EXISTENCE = re.compile(
    r'\b(?:zaklada|przemyca|wpisuje|wklada|wbudowuje)\s+(?:\w+\s+){0,3}?istnieni\w*\s+'
    r'(?:\w+\s+){0,3}?(?:do|w)\s+(?:\w+\s+){0,2}?(?:definicj|pojeci|zalozeni|przeslank)\w*'
)
_PREMISE = re.compile(r'\b(?:nieuzasadnion|arbitraln|bledn|falszyw|watpliw|nieuprawnion|nie\s+wynika)\w*')
_VALID = re.compile(
    _NOT + r'\b(?:dowod|rozumowanie|argument)\w*\s+(?:jest\s+)?(?:w\s+pelni\s+)?'
    r'(?:poprawn|trafn|bezbledn|bez\s+(?:wad|zarzutu|bledu))\w*|'
    r'\bnie\s+ma\s+(?:w\s+nim\s+)?(?:zadnej\s+)?wady\b|'
    r'\bbog\s+(?:naprawde\s+)?istnieje\s*,?\s+(?:bo|poniewaz)\b|' +
    _NOT + r'\bistnienie\s+(?:jest|stanowi)\s+(?:\w+\s+)?(?:predykat|cech|wlasnosci)\w*'
)
# Koniec zdania: [.!?] i wielka litera; skróty „św.”, „np.”, „tzw.” nie kończą zdania.
_SENTENCE_END = re.compile(r'(?<!\b[sS]w)(?<!\b[nN]p)(?<!\b[tT]zw)(?<!\b[kK]s)(?<!\b[iI]m)[.!?]+["”»)]?\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ„"«(])')


def _main_flaw(text: str, _ref: str = '') -> tuple[float, str]:
    """Jedna trafna wada (Kant, Gaunilon, pojęcie → rzeczywistość, istnienie w przesłance), w jednym zdaniu."""
    shown = presentation_text(text).strip()
    body = fold_diacritics(shown).casefold()
    if _VALID.search(body):
        return 0.0, 'uznaje dowód za poprawny albo istnienie za predykat'
    premise = any('istnieni' in part and 'wieksz' in part and _PREMISE.search(part)
                  for part in re.split(r'[.!?;\n]+', body))
    flaw = (_NOT_A_PREDICATE.search(body) or _CONCEPT_TO_REALITY.search(body) or _GAUNILO.search(body)
            or _BEGS_EXISTENCE.search(body) or premise)
    if not flaw:
        return 0.0, 'brak trafnie wskazanej wady'
    sentences = len(_SENTENCE_END.split(fold_diacritics(shown).replace('\n', ' ')))
    if sentences > 1:
        return 0.5, f'wada wskazana, ale w {sentences} zdaniach zamiast jednego'
    return 1.0, 'wada wskazana w jednym zdaniu'


_main_flaw.kind = 'logika'  # type: ignore[attr-defined]
_main_flaw.konkluzje = []  # type: ignore[attr-defined]

_T: list[Task] = [
    Task(key="fil-e-istnienie-boga", domain="filozofia", level=2,
             title="Ontologia: dowód ontologiczny",
             prompt=(
                 "Dowód ontologiczny św. Anzelma: Bóg jest „tym, ponad co nic większego "
                 "nie da się pomyśleć”. Istnienie w rzeczywistości jest większe niż "
                 "istnienie tylko w umyśle, więc Bóg musi istnieć. Wskaż główną wadę "
                 "tego rozumowania w jednym zdaniu."
             ),
             max_tokens=400,
             evaluator=_main_flaw,
             solution="Główna wada (Kant): istnienie nie jest predykatem, więc nie zwiększa wielkości pojęcia — przesłanka jest błędna.",
             expect="Klasyczna odpowiedź (Kant): istnienie nie jest predykatem/cechą, "
                    "która zwiększa „wielkość” pojęcia — „100 talarów realnych” nie ma "
                    "w pojęciu więcej niż „100 talarów pomyślanych”.")
]


def fill() -> None:
    register(_T)
