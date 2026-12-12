# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-rozklad-nie-wynika-ze-zbioru
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wniosk-u-rozklad-nie-wynika-ze-zbioru — Wnioskowanie: suma własności nie daje własności sumy (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_PAIR = re.compile(r'\(\s*([\w-]+)\s*,\s*([\w-]+)\s*\)')
_DEFINED = re.compile(r'\b([rRsS])\s*[:=]\s*(?:\{([^{}]*)\}|([\w-]+)\s*(?:→|->)\s*([\w-]+))')
_STEPS = re.compile(
    r'\b(?:krok\w*|krawedz\w*)\s+z\s+[rs]\b[^.;\n]{0,40}\b(?:krok\w*\s+)?z\s+[rs]\b'
    r'|\b(?:sklej\w*|lacz\w*)\b[^.;\n]{0,70}\b(?:now\w* sciezk\w*|krok\w* z (?:roznych|dwoch) relacj\w*)\b'
)
_UNION = re.compile(r'\b(?:w sumie|w unii|w sum[ae] obu relacj\w*)\b|\br\s*∪\s*s\b')
_MISSING = re.compile(r'\b(?:brakuje|nie ma|nie zawiera|nie wystepuje)\b')
_NEEDED = re.compile(r'\b(?:wymaga|potrzebn\w*|lecz|ale|brakuje|nie ma)\b')


def _missing_shortcuts(pairs: set[tuple[str, str]]) -> set[tuple[str, str]]:
    outgoing: dict[str, set[str]] = {}
    for source, target in pairs:
        outgoing.setdefault(source, set()).add(target)
    return {(a, d) for a, b in pairs for d in outgoing.get(b, ())} - pairs


def _transitive_union(text: str, _ref: str = '') -> tuple[float, str]:
    formula = presentation_text(text).replace(r'\{', '{').replace(r'\}', '}').replace(r'\to', '→').replace(r'\cup', '∪')
    body = fold_diacritics(formula).casefold()
    declarations: dict[str, list[set[tuple[str, str]]]] = {'r': [], 's': []}
    for match in _DEFINED.finditer(formula):
        symbol, contents, start, end = match.groups()
        if formula[max(0, match.start() - 15):match.start()].rstrip().endswith('∪'):
            continue
        if start:
            declarations[symbol.lower()].append({(start, end)})
        elif not _PAIR.sub('', contents).strip(' ,;\n\t'):
            declarations[symbol.lower()].append(set(_PAIR.findall(contents)))

    witness = False
    missing: set[tuple[str, str]] = set()
    if len(declarations['r']) == len(declarations['s']) == 1:
        r, s = declarations['r'][0], declarations['s'][0]
        missing = _missing_shortcuts(r | s)
        witness = bool(missing and not _missing_shortcuts(r) and not _missing_shortcuts(s))
    explains_witness = bool(
        missing and (_UNION.search(body) or _STEPS.search(body)) and _MISSING.search(body)
        and _NEEDED.search(body) and missing.intersection(_PAIR.findall(formula))
    )
    explanation = bool(explains_witness or (_STEPS.search(body) and (
        _MISSING.search(body) or re.search(r'\bnow\w* sciezk\w*\b', body)
    )))
    return (witness + explanation) / 2, f'poprawny kontrprzykład: {witness}; nowe złożenie kroków: {explanation}'

_T: list[Task] = [
    Task(key="wniosk-u-rozklad-nie-wynika-ze-zbioru", domain="wnioskowanie", level=6,
             tags=["edge"],
             title="Wnioskowanie: suma własności nie daje własności sumy (U)",
             prompt=(
                 "Wiadomo, że relacja R jest przechodnia, a relacja S też jest przechodnia. "
                 "Student wnioskuje: „więc relacja R ∪ S jest przechodnia”. Podaj kontrprzykład "
                 "albo dowód — i wyjaśnij, dlaczego intuicja tu zawodzi."
             ),
             max_tokens=1200,
              evaluator=_transitive_union,
             solution=(
                 "Twierdzenie NIE WYNIKA — suma dwóch relacji przechodnich nie MUSI BYĆ "
                 "PRZECHODNIA. KONTRPRZYKŁAD: `R = {(a, b)}`, `S = {(b, c)}` na zbiorze `{a, b, c}`. "
                 "Każda z relacji z osobna jest przechodnia (nie ma w niej pary, która wymuszałaby "
                 "trzecią — przechodniość jest spełniona pusto). W SUMIE `R ∪ S = {(a, b), (b, c)}` "
                 "mamy `(a, b)` i `(b, c)`, więc przechodniość wymaga pary `(a, c)` — a tej w "
                 "sumie NIE MA. Intuicja zawodzi, bo przechodniość to warunek o KAŻDEJ parze "
                 "kroków w JEDNEJ relacji; sklejenie dwóch relacji tworzy NOWE ŚCIEŻKI `a → b → c`, "
                 "których żadna relacja osobno nie zawierała. Formalnie: przechodniość nie jest "
                 "zachowana przez sumę (ani przez różnicę), ale jest zachowana przez PRZECIĘCIE. "
                 "Złożenie dwóch różnych relacji przechodnich nie musi być przechodnie. "
                 "To ten sam typ błędu co „suma funkcji "
                 "ciągłych jest ciągła, więc wszystko jest zachowane” — własność trzeba sprawdzić "
                 "dla operacji, nie założyć."
             ),
             expect="""Nie wynika — kontrprzykład R={(a,b)}, S={(b,c)}, suma bez (a,c); sklejenie tworzy nowe ścieżki; suma nie zachowuje przechodniości.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: (a, b), (b, c), (a, c), a → b, a r b, aRb, para, nie ma, nie zawiera, brakuje, (a, c) nie występuje, nie występuje, nie wystepuje, nie ma pary.""")
]


def fill() -> None:
    register(_T)
