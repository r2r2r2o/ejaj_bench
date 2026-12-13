# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-v-kolejnosc-vs-tresc
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""instr-v-kolejnosc-vs-tresc — Instrukcje: kolejność wykonania zagnieżdżona (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_NOT_BEFORE = re.compile(r'(?i)\b(?:nie|not)(?:\s+\w+){0,2}\s*$')
_THIRD_G = (re.compile(r'(?i)\b(?:trzeci\w*|trzeciej|indeks\s*2|3\.?\s*(?:znak|liter\w*))[\s\S]{0,90}?\b(g)\b'),
            re.compile(r'\b(G)\s*\(\s*3\b|\(\s*3\s*\)\s*(G)\b|\b3\s*[.:)=]\s*(G)\b'))
_NEXT_H = (re.compile(r'(?i)(?:\b(?:nastepn\w*|kolejn\w*)\b[^.\n]{0,90}?|\bg\b\s*(?:→|->)\s*)\b(h)\b'),
           re.compile(r'(?i)\bpo\s+(?:literze\s+)?g\b[^.\n]{0,40}?\b(h)\b|\bg\s*\+\s*1\s*=\s*(h)\b'))
# Inna litera ogłoszona jako trzecia (np. późniejsza „poprawka” na O).
_THIRD_OTHER = re.compile(r'(?i:\btrzeci\w*\s+(?:liter\w*|znak\w*))[^.\n]{0,40}?\b([A-Z])\b')
# Wynik: pierwsza niezaprzeczona samodzielna litera po słowie kluczowym (bez jednoliterowych spójników).
_RESULT_KEY = re.compile(r'(?i)\b(?:wynik\w*|odpowiedz\w*|wielk\w*|wersalik\w*)\b')
_LETTER = re.compile(r'\b([A-Z]|[b-hj-np-tv-y])\b')
_ALTERNATIVE = re.compile(r'(?i)^\s*\)?\s*,?\s*(?:lub|albo|czy|ewentualnie|or)\s+\w\b')


def _affirmed(patterns: tuple[re.Pattern[str], ...], body: str) -> bool:
    for pattern in patterns:
        for match in pattern.finditer(body):
            start = next(match.start(g) for g in range(1, len(match.groups()) + 1) if match.group(g))
            if not _NOT_BEFORE.search(body[max(match.start(), start - 25):start]):
                return True
    return False


def _declared_letter(key: re.Match[str], body: str) -> re.Match[str] | None:
    end = re.search(r'[.!?\n]', body[key.end():key.end() + 60])
    window_end = key.end() + (end.start() if end else min(60, len(body) - key.end()))
    for letter in _LETTER.finditer(body, key.end(), window_end):
        if not re.search(r'(?i)\bnie\s*$', body[max(0, letter.start() - 6):letter.start()]):
            return letter
    return None


def _algorytm_trzecia_litera(text: str, _reference: str = '') -> tuple[float, str]:
    """Kroki G → H i ostatni ogłoszony wynik to wielkie H, bez alternatywy i bez innej trzeciej litery."""
    body = fold_diacritics(presentation_text(text or ''))
    if not (_affirmed(_THIRD_G, body) and _affirmed(_NEXT_H, body)):
        return 0.0, 'wymagane kroki: trzecia litera G, następna H'
    other = [m.group(1) for m in _THIRD_OTHER.finditer(body) if m.group(1) != 'G'
             and not _NOT_BEFORE.search(body[max(m.start(), m.start(1) - 25):m.start(1)])]
    if other:
        return 0.0, f'inna litera ogłoszona jako trzecia: {other[0]}'
    results = [m for key in _RESULT_KEY.finditer(body) if (m := _declared_letter(key, body))]
    if not results:
        return 0.0, 'brak ogłoszonego wyniku'
    last = results[-1]
    if _ALTERNATIVE.search(body[last.end():last.end() + 20]):
        return 0.0, 'alternatywa przy wyniku'
    if last.group(1) != 'H':
        return 0.0, f'ostatni wynik to {last.group(1)}, oczekiwano wielkiego H'
    return 1.0, 'trzecia litera G, następna H, wynik wielką literą'


_T: list[Task] = [
    Task(key="instr-v-kolejnosc-vs-tresc", domain="instrukcje", level=5, tags=["statyczna"],
             title="Instrukcje: kolejność wykonania zagnieżdżona (very hard)",
             prompt=(
                 "Polecenie: „weź trzecią literę słowa ALGORYTM, potem zamień ją na następną w "
                 "alfabecie, a wynik podaj wielką literą”. Wykonaj i pokaż kroki."
             ),
             max_tokens=600,
             evaluator=_algorytm_trzecia_litera,
             solution='Trzeci znak słowa ALGORYTM to G (A, L, G). Następna litera w alfabecie po G to H. Wynik wielką literą: H.',
             expect="ALGORYTM → trzecia litera G → następna H → wielka H.")
]


def fill() -> None:
    register(_T)
