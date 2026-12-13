# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-h-niezalezne-nie-rozaczne
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prawd-h-niezalezne-nie-rozaczne — Prawdopodobieństwo: niezależne czy rozłączne (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_CAP = r'p\s*\(\s*a\s*(?:∩|\^|n|i|and|,)\s*b\s*\)'
_INTERSECTION = re.compile(r'(?:' + _CAP + r'|czesc\w*\s+wspoln\w*[^=\n]{0,40}?)\s*(=|≈)')
# Cytat z rozumowania studenta albo wzór z definicji („rozłączne: P(A∩B) = 0”) nie jest wynikiem.
_QUOTED = re.compile(r'\b(?:student\w*|twierdzi|blednie|zamiast|nie\s+wynosi|rzekomo|zalozyl\w*|rozlaczn\w*|'
                     r'niezalezn\w*|definicj\w*|gdy|gdyby|jesli|jezeli|wtedy|oznacza\w*|wymaga\w*)\b[^.;\n]{0,40}$')
_FRACTION = re.compile(r'\s*(\d+)\s*/\s*(\d+)(?!\s*[·*x×/\d])|\s*(\d+(?:[.,]\d+)?)(?!\s*[·*x×/\d])')
_ERROR = re.compile(r'(?:wzor\w*|iloczyn\w*|mnozeni\w*|' + r'p\s*\(\s*a\s*\)\s*[·*x×]?\s*p\s*\(\s*b\s*\)|1/2\s*[·*x×]\s*1/2)'
                    r'[^.;\n]{0,90}(?:tylko|jedynie|wylacznie|zaklada\w*|wymaga\w*|dla|gdy)[^.;\n]{0,40}niezalezn\w*|'
                    r'1/3\s*(?:≠|!=|=/=|nie\s+(?:jest\s+)?rown\w*|,?\s*a\s+nie)\s*1/4|\b(?:sa|jest)\s+zalezn\w*|'
                    r'\bnie\s+sa\s+(?:\w+\s+)?(?:ani\s+)?(?:rozlaczn\w*\s*,?\s*ani\s+)?niezalezn\w*|\bmyl\w*\s+(?:niezaleznosc|rozlacznosc)\w*')
_NOT_DISJOINT = re.compile(r'\bnie\s+(?:sa\s+|jest\s+)?(?:\w+\s+)?(?:ani\s+)?rozlaczn\w*|\bmoga\s+zajsc\s+(?:jednoczesnie|razem|naraz)|'
                           r'\bwspoln\w*\s+wynik\w*|\bniepust\w*|\bnie\s+jest\s+(?:pust\w*|zbiorem\s+pustym)')
_IS_DISJOINT = re.compile(r'(?<!\bnie )\b(?:sa|jest)\s+rozlaczn\w*')
_DISJOINT_DEF = re.compile(r'rozlaczn\w*[^.;\n]{0,80}(?:pust\w*|nie\s+moga\s+(?:zajsc|wystapic)|wyklucz\w*|'
                           r'=\s*0\b|zadnych\s+wspolnych|brak\w*\s+wspolnych)|(?:pust\w*|nie\s+moga\s+zajsc)[^.;\n]{0,60}rozlaczn\w*')
_INDEPENDENT_DEF = re.compile(r'niezalezn\w*[^.;\n]{0,80}(?:p\s*\(\s*a\s*\)\s*[·*x×]?\s*p\s*\(\s*b\s*\)|iloczyn\w*|'
                              r'nie\s+wplywa\w*|nie\s+zmienia\w*|wplyw\w*)|(?:p\s*\(\s*a\s*\)\s*[·*x×]?\s*p\s*\(\s*b\s*\)|'
                              r'iloczyn\w*)[^.;\n]{0,80}niezalezn\w*')
_SAME = re.compile(r'\bto\s+(?:to\s+)?samo\b|\boznacza\w*\s+to\s+samo\b|\bsynonim\w*')


def _value(segment: str) -> Fraction | None:
    match = _FRACTION.match(segment)
    if not match:
        return None
    if match.group(1):
        return Fraction(int(match.group(1)), int(match.group(2))) if int(match.group(2)) else None
    return Fraction(match.group(3).replace(',', '.'))


def _disjoint_vs_independent(text: str, _ref: str = '') -> tuple[float, str]:
    """Wynik P(A ∩ B) = 1/3 (0,5) oraz po 1/6: błąd w użyciu iloczynu (wzór tylko dla niezależnych,
    1/3 ≠ 1/4), zdarzenia nie są rozłączne, definicje rozłączności i niezależności."""
    body = fold_diacritics(presentation_text(text)).casefold().replace('−', '-')
    # LaTeX (\cap, \varnothing, \cdot) i nagłówek z dwukropkiem nad wzorem w następnej linii.
    for tex, plain in ((r'\cap', '∩'), (r'\varnothing', '∅'), (r'\emptyset', '∅'), (r'\cdot', '·'), (r'\neq', '≠')):
        body = body.replace(tex, plain)
    body = re.sub(r':[ \t]*\n+\s*', ': ', body)
    values = []
    for match in _INTERSECTION.finditer(body):
        if _QUOTED.search(body[max(0, match.start() - 50):match.start()]):
            continue
        chain = re.split(r'≠|!=|\.(?!\d)|;', body[match.end():].split('\n', 1)[0])[0]
        # P(A∩B) = 0 to wzór z definicji rozłączności, nie wynik dla tych zdarzeń.
        values += [v for v in map(_value, re.split(r'=|≈', chain)) if v is not None and v != 0]
    result = bool(values) and all(v == Fraction(1, 3) for v in values)
    sentences = [s for s in re.split(r'(?<=[.!?])\s+|\n+', body) if s.strip()]
    parts = {
        'P(A∩B) = 1/3': result,
        'błąd: iloczyn tylko dla niezależnych': bool(_ERROR.search(body)),
        'nie są rozłączne': bool(_NOT_DISJOINT.search(body)) and not _IS_DISJOINT.search(body),
        'definicje': (any(_DISJOINT_DEF.search(s) for s in sentences) and any(_INDEPENDENT_DEF.search(s) for s in sentences)
                      and not _SAME.search(body)),
    }
    score = 0.5 * parts['P(A∩B) = 1/3'] + sum(v for k, v in parts.items() if k != 'P(A∩B) = 1/3') / 6
    return score, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())

_T: list[Task] = [
    Task(key="prawd-h-niezalezne-nie-rozaczne", domain="prawdopodobienstwo",
             level=4, tags=["edge"],
             title="Prawdopodobieństwo: niezależne czy rozłączne (H)",
             prompt=(
                 "Rzucamy kostką. Zdarzenie A: wypadła liczba parzysta (P = 1/2). "
                 "Zdarzenie B: wypadła liczba większa od 3 (P = 1/2). Student twierdzi, że skoro "
                 "P(A ∩ B) = 1/2 · 1/2, to zdarzenia są rozłączne, bo nie mogą zajść razem. "
                 "Gdzie jest błąd i czym różni się „rozłączne” od „niezależne”?"
             ),
             max_tokens=900,
             evaluator=_disjoint_vs_independent,
             solution=(
                 "Błąd jest w pierwszym kroku: P(A ∩ B) NIE wynosi 1/2 · 1/2 — ten wzór wolno "
                 "stosować tylko wtedy, gdy zdarzenia są NIEZALEŻNE, a student właśnie z niego "
                 "wnioskuje o niezależności (błędne koło). Część wspólna to liczby parzyste "
                 "większe od 3, czyli {4, 6} — dwa wyniki z sześciu, więc P(A ∩ B) = 2/6 = 1/3. "
                 "Skoro 1/3 ≠ 1/4, zdarzenia NIE SĄ niezależne (wiedza, że wypadło coś "
                 "większego od 3, podnosi szansę parzystości z 1/2 do 2/3). Za to z pewnością "
                 "nie są ROZŁĄCZNE: rozłączne znaczą, że nie mogą zajść JEDNOCZEŚNIE, czyli ich "
                 "część wspólna jest zbiorem PUSTYM. Tutaj część wspólna jest "
                 "niepusta ({4, 6}), a prawdopodobieństwo wynosi 1/3. "
                 "Rozłączność to brak wspólnych wyników, "
                 "niezależność to brak wpływu jednego zdarzenia na drugie. Dodatkowo przy "
                 "dodatnich prawdopodobieństwach zdarzenia rozłączne są zawsze ZALEŻNE: "
                 "zajście jednego wyklucza drugie, czyli informuje o nim wszystko."
             ),
             expect="""Błąd: P(A∩B)=2/6=1/3, nie 1/4. Rozłączne = część wspólna pusta; niezależne = brak wpływu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: {4, 6}, 4, 6, 4 i 6, czwórk, czwork, jednocześnie, jednoczesn, naraz, oba naraz, łącznie, lacznie, pustym, zbiorem pustym, pusty, zero.""")
]


def fill() -> None:
    register(_T)
