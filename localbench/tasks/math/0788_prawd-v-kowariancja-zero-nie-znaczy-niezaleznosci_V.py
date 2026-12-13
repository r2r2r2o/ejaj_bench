# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci
# verifier_kind=consistency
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci — Prawdopodobieństwo: kowariancja 0 i mimo to zależność (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_NUM = r'-?\d+(?:[.,]\d+)?'
# Nośnik X: lista wartości po „X =”, „X ∈”, „wartości”, „przyjmuje” albo w klamrach.
_SUPPORT = re.compile(rf'(?:\bx\s*(?:=|∈|\bin\b|\bz\b)|\bwartosc\w*|\bprzyjmuj\w*|\{{)\s*:?\s*\{{?\s*'
                      rf'({_NUM}(?:\s*(?:,|;|\bi\b|\blub\b)\s*{_NUM})+)')
_COV_ZERO = re.compile(r'\b(?:cov|kowariancj\w*)[^.;\n]{0,80}?(?:=|\bwynosi\b|\browna\s+sie\b|\bjest\s+rowna\b)'
                       r'\s*0(?![.,]?\d)')
_POINT_MASS = re.compile(rf'\bp\s*\(\s*x\s*=\s*({_NUM})\s*\)')
_DEPENDENT = re.compile(r'\bp\s*\(\s*y[^)|]*\|\s*x|\bp\s*\(\s*x\s*=[^),]*,\s*y\s*=|\bznajac\s+(?:wartosc\s+)?x\b|\bx\s+wyznacza\s+y|'
                        r'\by\s+jest\s+(?:\w+\s+){0,2}(?:wyznaczon|zdeterminowan|okreslon|funkcj)\w*|'
                        r'\bzaleznosc\w*\s+(?:jest\s+)?(?:pelna|deterministyczn\w*|funkcyjn\w*|scisl\w*)')
_LINEAR = re.compile(r'\b(?:kowariancj\w*|cov|korelacj\w*)\b[^.;\n]{0,60}\b(?:mierzy|mowi|oznacza|wyklucza|'
                     r'wykrywa|opisuje|dotyczy|informuje|wskazuje|to)\b[^.;\n]{0,60}liniow|'
                     r'\bbrak\w*\s+(?:\w+\s+){0,2}(?:zwiazku|zaleznosci)\s+liniow|\bale\s+nie\s+odwrotnie\b|'
                     r'\b(?:zwiazek|zaleznosc)\w*\s+(?:jest\s+)?nieliniow|\bnieliniow\w*\s+(?:zwiazek|zaleznosc)')
_WRONG = re.compile(r'\bstudent\w*\s+ma\s+racj|\bwiec\s+(?:x\s+i\s+y\s+)?sa\s+niezalezne\b(?!\s+liniowo)')


def _symmetric_support(body: str) -> bool:
    lists = [re.findall(_NUM, match[1]) for match in _SUPPORT.finditer(body)]
    lists.append(_POINT_MASS.findall(body))  # P(X=-1)=1/4, P(X=0)=1/2, P(X=1)=1/4
    for found in lists:
        values = {float(v.replace(',', '.')) for v in found}
        if values == {-v for v in values} and len({abs(v) for v in values}) >= 2:
            return True
    return False


def _cov_zero(text: str, _ref: str = '') -> tuple[float, str]:
    """Dwie części po 0,5: liczbowy kontrprzykład (symetryczny nośnik z ≥ 2 modułami,
    cov = 0, wykazana zależność) oraz różnica: cov = 0 wyklucza tylko związek liniowy."""
    body = fold_diacritics(text or '').casefold().replace('−', '-').replace('**', '').replace('`', '')
    body = re.sub(r'\\[()\[\]]', ' ', body)  # ograniczniki LaTeX \( \) \[ \]
    if _WRONG.search(body):
        return 0.0, 'przyznaje rację studentowi'
    example = _symmetric_support(body) and bool(_COV_ZERO.search(body)) and bool(_DEPENDENT.search(body))
    explanation = bool(_LINEAR.search(body))
    return example / 2 + explanation / 2, f'kontrprzykład: {example}, różnica: {explanation}'


_T: list[Task] = [
    Task(key="prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci", domain="prawdopodobienstwo",
             level=5,
             title="Prawdopodobieństwo: kowariancja 0 i mimo to zależność (V)",
             prompt=(
                 "Zmienna X ma rozkład symetryczny wokół zera, a Y = X². Student policzył "
                 "kowariancję i dostał 0, więc twierdzi, że X i Y są niezależne. Podaj "
                 "kontrprzykład liczbowy i wyjaśnij różnicę."
             ),
             max_tokens=900,
             evaluator=_cov_zero,
             solution=(
                 "Kowariancja zero mówi tylko, że między X i Y nie ma ZALEŻNOŚCI LINIOWEJ — nie "
                 "że nie ma żadnej. Kontrprzykład: X przyjmuje wartości −1, 0, 1 z "
                 "prawdopodobieństwem 1/3, a Y = X², czyli 1, 0, 1. Wtedy E[X] = 0, "
                 "E[Y] = 2/3, E[X·Y] = E[X³] = 0, więc KOWARIANCJA = E[XY] − E[X]E[Y] = 0. "
                 "A jednak zmienne są ze sobą ściśle związane: znając X, znasz Y dokładnie. "
                 "Niezależność byłaby prawdziwa tylko wtedy, gdyby P(Y = 1 | X = 1) = P(Y = 1), "
                 "a tu pierwsze wynosi 1, drugie 2/3. Różnica jest fundamentalna: NIEZALEŻNOŚĆ "
                 "oznacza, że rozkład jednej zmiennej nie zmienia się pod wpływem drugiej, "
                 "a zerowa kowariancja oznacza jedynie brak LINIOWEGO związku — zależność "
                 "NIELINIOWA (jak KWADRAT) jest z nią w pełni zgodna. Dlatego w praktyce zawsze "
                 "trzeba patrzeć na wykres rozrzutu, a nie tylko na macierz korelacji: pary "
                 "zmiennych z korelacją 0 mogą być całkowicie zdeterminowane. Wniosek do "
                 "zapamiętania: niezależność pociąga za sobą zerową kowariancję, ale NIE "
                 "odwrotnie."
             ),
             expect="Kowariancja 0 = brak związku liniowego. X ∈ {−1,0,1}, Y = X²: cov = 0, "
                    "a zależność pełna.")
]


def fill() -> None:
    register(_T)
