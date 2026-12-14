# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-trzy-przelaczniki
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""edge-trzy-przelaczniki — Zagadka: trzy przełączniki

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Karta 135 core-v1: plan wiązany z konkretnymi przełącznikami — nagrzanie, zmiana, odczyt (po 1/3).
_ID = re.compile(r'(?i:\b(?P<w>pierwsz\w*+|drug\w*+|trzec\w*+))(?!\s+poko)|\b(?P<l>[ABC])\b|'
                 r'(?i:przelacznik\w*|\bnr|#)\s*(?P<d>[123])\b')
_ON = re.compile(r'(?i)\bwlacz\w*|\bzapal\w*|\bustaw\w*\s+(?:\w+\s+)?na\s+on\b|\bna\s+on\b|\bw\s+pozycj\w*\s+on\b')
_OFF = re.compile(r'(?i)\bwylacz\w*|\bzgas\w*|\bna\s+off\b|\bw\s+pozycj\w*\s+off\b')
_WAIT = re.compile(r'(?i)minut|chwil\w*|\bczeka\w*|odczek\w*|nagrz\w*|kilka|dluzsz\w*|\b\d+\s*(?:-|–|do)?\s*\d*\s*min')
_PRONOUN = re.compile(r'(?i)\b(?:go|je|niego|ten|tamten)\b')
_LIT = re.compile(r'(?i)(?<!nie )\b(?:swieci\w*|pali\s+sie|zapalon\w*)')
_WARM = re.compile(r'(?i)\b(?:ciepl\w*|gorac\w*|nagrzan\w*)')
_COLD = re.compile(r'(?i)\b(?:zimn\w*|chlodn\w*)')
_DECODE_END = re.compile(r'(?i)[.;\n]|\bjesli\b|\bjezeli\b|\bgdy\b')


def _ident(match: re.Match) -> int:
    token = (match.group('w') or match.group('l') or match.group('d')).casefold()
    return 1 if token[0] in 'pa1' else 2 if token[0] in 'db2' else 3


def _target(body: str, cue: re.Pattern) -> int | None:
    """Przełącznik wskazany po ostatnim wystąpieniu stanu żarówki („świeci → drugi”)."""
    found = None
    for match in cue.finditer(body):
        window = body[match.end():match.end() + 60]
        end = _DECODE_END.search(window)
        ident = _ID.search(window[:end.start()] if end else window)
        if ident:
            found = _ident(ident)
    return found


def _switches(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text or ''))
    sentences = [s for s in re.split(r'[.;\n]+|\s\d\)\s', body) if s.strip()]
    decoding = [s for s in sentences if _LIT.search(s) or _WARM.search(s) or _COLD.search(s)]
    heated = heat_at = None
    for index, sentence in enumerate(sentences):
        ident = _ON.search(sentence) and _ID.search(sentence)
        if ident and sentence not in decoding or ident and _WAIT.search(sentence):
            heated, heat_at = _ident(ident), index
            break
    waited = heat_at is not None and bool(_WAIT.search(' '.join(sentences[heat_at:heat_at + 2])))
    later = sentences[heat_at:] if heat_at is not None else []
    switched_off = any(_OFF.search(s) and (_PRONOUN.search(s) or any(_ident(m) == heated for m in _ID.finditer(s)))
                       for s in later)
    second = next((_ident(m) for s in later if _ON.search(s) and s not in decoding
                   for m in _ID.finditer(s) if _ident(m) != heated), None)
    lit, warm, cold = _target(body, _LIT), _target(body, _WARM), _target(body, _COLD)
    third = ({1, 2, 3} - {heated, second}).pop() if heated and second else None
    step1 = heated is not None and waited
    step2 = heated is not None and switched_off and second is not None
    stated = lit is not None or warm is not None
    decode = (step2 and lit == second and warm == heated and cold in (None, third))
    score = (step1 + step2 + decode) / 3
    if stated and not decode and (lit not in (None, second) or warm not in (None, heated) or cold not in (None, third)):
        score = min(score, 1 / 3)
    return score, (f'nagrzany={heated} (czekanie={waited}) | wyłączony i włączony={second if step2 else None} | '
                   f'świeci→{lit}, ciepła→{warm}, zimna→{cold}')


# Dotychczasowe grupy oceny (rejestr i v3 czytają `requires` z evaluatora).
_switches.requires = [['nie świeci, ale ciepła → pierwszy'], ['Włącz pierwszy na kilka minut'],  # type: ignore[attr-defined]
                      ['wyłącz go i włącz drugi']]


_T: list[Task] = [
    Task(key="edge-trzy-przelaczniki", domain="logika", level=4, lang="pl", tags=["edge"],
         title="Zagadka: trzy przełączniki",
         prompt=("Jesteś w pokoju z 3 przełącznikami (jeden działa). Za ścianą jest pokój z żarówką. Możesz wejść "
                 "do drugiego pokoju tylko raz. Jak ustalić, który przełącznik włącza żarówkę? "
                 "Podaj plan w 3 krokach."),
         max_tokens=400,
         evaluator=_switches,
         expect="1) Włącz pierwszy na kilka minut; 2) wyłącz go i włącz drugi; 3) wejdź: świeci się → drugi; "
                "nie świeci, ale ciepła → pierwszy; zimna → trzeci.")
]


def fill() -> None:
    register(_T)
