# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-u-wartosci-wlasne-potegi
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""mac-u-wartosci-wlasne-potegi — Macierze: wartości własne macierzy podniesionej do potęgi (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Karta 132 core-v1: wartości 32 i 243, uzasadnienie bez liczenia A⁵ (wprost albo przez A⁵v = λ⁵v)
# i zachowanie wektorów własnych — po 1/3.
_SENTENCES = re.compile(r'[.!?;\n]+')
_FIFTH = r'(?:\s*(?:\^\s*\{?\s*5\s*\}?|⁵|\*\*\s*5))'
# „32 i 243”, „2⁵ = 32 i 3⁵ = 243” — wynik w zdaniu, nie lista słów („32, 243, 2^n”).
_VALUES = re.compile(r'\b32\b\s*(?:i|oraz|a)\s*(?:3' + _FIFTH + r'\s*=\s*)?243\b')
_EQUATIONS = (re.compile(r'\b2' + _FIFTH + r'\s*=\s*32\b'), re.compile(r'\b3' + _FIFTH + r'\s*=\s*243\b'))
_DERIVATION = re.compile(r'\ba\s*(?:' + _FIFTH + r'|\^\s*n|ⁿ)\s*[·*]?\s*v\s*=[^.;\n]{0,80}?λ\s*(?:' + _FIFTH + r'|\^\s*n|ⁿ)\s*[·*]?\s*v\b')
_COLLEAGUE_RIGHT = re.compile(r'(?<!\bnie )\b(?:racje\s+ma\s+kolega|kolega\s+ma\s+racje)|student\w*\s+(?:sie\s+myli|nie\s+ma\s+racji)|'
                              r'(?<!\bnie )\btrzeba\s+(?:najpierw\s+)?(?:policzyc|obliczyc|wyznaczyc)\s+a\b')
_NO_NEED = re.compile(
    r'\bnie\s+(?:trzeba|musimy|musisz|potrzeba|jest\s+(?:to\s+)?(?:potrzebne|konieczne))\b[^.;\n]{0,40}\b(?:liczyc|obliczac|obliczyc|wyznaczac)\b'
    r'[^.;\n]{0,25}(?:\ba\b|macierz|poteg|calej)|'
    r'\b(?:liczenie|obliczanie|wyznaczanie)\b[^.;\n]{0,40}(?:zbedn|niepotrzebn|niekonieczn)|'
    r'\bkolega\w*[^.;\n]{0,80}(?:sie\s+myli|nie\s+ma\s+racji|niepotrzebn|zbedn|nie\s+musi|nie\s+trzeba)|'
    r'\bwystarczy\b[^.;\n]{0,40}(?:podnies|poteg|wartosc\w*\s+wlasn)')
_KEPT = re.compile(
    r'wektor\w*\s+wlasn\w*[^.;\n]{0,60}?(?:pozostaj\w*|(?:sa|jest)\s+(?:nadal|wciaz|rowniez|tez|takze)|te\s+same|ten\s+sam|'
    r'nie\s+zmieniaj\w*|nie\s+zmienia\s+sie|bez\s+zmian|niezmienion\w*)|'
    r'\b(?:ten\s+sam|te\s+same)\s+wektor\w*|wektor\w*\s+(?:v\s+)?(?:jest|sa)\s+(?:nadal|wciaz|rowniez|tez|takze)\s+wektor\w*\s+wlasn')
_CHANGED = re.compile(
    r'wektor\w*\s+wlasn\w*[^.;,\n]{0,40}?(?:(?<!\bnie )(?:zmieniaj\w*|zmienia\s+sie)|(?:sa|beda)\s+inn\w*|trzeba\s+(?:je\s+)?(?:policzyc|wyznaczyc))')
_RESTRICTED = re.compile(r'(?:tylko|jedynie|wylacznie)\s+(?:wtedy\s+)?(?:gdy|jesli|jezeli|dla)\b[^.;\n]{0,40}diagonaliz')
_REJECTED = re.compile(r'nieprawda|falsz|nie\s+jest\s+prawda|bledn\w*\s+twierdzen')


def _asserted(pattern: re.Pattern, sentences: list[str]) -> bool:
    return any(pattern.search(s) and not _REJECTED.search(s[:pattern.search(s).start()]) for s in sentences)


def _eigen_powers(text: str, reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text or '')).casefold().replace('−', '-')
    body = re.sub(r'\\lambda\b|lambda\b', 'λ', body).replace('\\cdots', '…')
    sentences = [s for s in _SENTENCES.split(body) if s.strip()]
    colleague = _asserted(_COLLEAGUE_RIGHT, sentences)
    values = not colleague and (any(_VALUES.search(s) for s in sentences)
                                or all(equation.search(body) for equation in _EQUATIONS))
    no_need = not colleague and (_asserted(_NO_NEED, sentences) or bool(_DERIVATION.search(body)))
    vectors = _asserted(_KEPT, sentences) and not _asserted(_CHANGED, sentences)
    score = (values + no_need + vectors) / 3
    restricted = _asserted(_RESTRICTED, sentences)
    if restricted:
        score = min(score, 0.5)
    return score, (f'wartości 32 i 243={values} | bez liczenia A⁵={no_need} | wektory własne te same={vectors}'
                   + (' | fałszywy warunek diagonalizowalności' if restricted else ''))


# Dotychczasowe `requires` rubryki shard08 (v3 i rejestr czytają je z evaluatora).
_eigen_powers.requires = [['32'], ['243'], ['Wektory własne'], ['Av=λv'], ['nie są konieczne']]  # type: ignore[attr-defined]


_T: list[Task] = [
    Task(key="mac-u-wartosci-wlasne-potegi", domain="macierze",
             level=6,
             title="Macierze: wartości własne macierzy podniesionej do potęgi (U)",
             prompt=(
                 "Macierz A ma wartości własne 2 i 3. Student twierdzi, że wartości własne A⁵ "
                 "wynoszą 2⁵ i 3⁵, a jego kolega, że „trzeba policzyć A⁵ i dopiero wtedy”. "
                 "Rozstrzygnij i wyjaśnij, co dzieje się z wektorami własnymi."
             ),
             max_tokens=1050,
             evaluator=_eigen_powers,
             solution=(
                 "Rację ma pierwszy: wartości własne A⁵ to 2⁵ = 32 i 3⁵ = 243. Wynika to wprost "
                 "z definicji: jeśli A·v = λ·v, to A²·v = A·(λ·v) = λ·(A·v) = λ²·v, i przez "
                 "indukcję A^n·v = λ^n·v. Wniosek: WEKTORY WŁASNE pozostają TE SAME, a wartości "
                 "własne podnoszą się do potęgi. Nie trzeba więc liczyć A⁵ — wystarczy "
                 "podnieść dwie liczby, oczywiście pod warunkiem, że macierz jest "
                 "DIAGONALIZOWALNA (ma pełny zestaw liniowo niezależnych wektorów własnych). "
                 "Wtedy A = P·D·P⁻¹, gdzie D jest diagonalna, i A⁵ = P·D⁵·P⁻¹ — potęgowanie "
                 "macierzy sprowadza się do potęgowania przekątnej, co jest tą samą sztuczką co "
                 "szybkie potęgowanie macierzy Fibonacciego. Uwaga na pułapkę: przy "
                 "wartościach wielokrotnych i macierzy NIE diagonalizowalnej (np. [[λ, 1], "
                 "[0, λ]]) wartości własne nadal podnoszą się do potęgi, ale wektory własne "
                 "przestają wystarczać do opisania macierzy — pojawia się postać Jordana i "
                 "dodatkowe składniki. Zasada: potęgi macierzy licz przez widmo, gdy macierz "
                 "jest diagonalizowalna; w przeciwnym razie trzeba rozkładu Jordana."
             ),
             expect="Wartości własne 32 i 243, wektory własne bez zmian (A^n·v = λ^n·v); działa "
                    "przy diagonalizowalnej macierzy.")
]


def fill() -> None:
    register(_T)
