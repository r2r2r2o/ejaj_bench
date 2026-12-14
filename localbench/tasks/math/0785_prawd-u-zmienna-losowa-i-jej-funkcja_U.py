# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-u-zmienna-losowa-i-jej-funkcja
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
"""prawd-u-zmienna-losowa-i-jej-funkcja — Prawdopodobieństwo: rozkład funkcji zmiennej losowej (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Karta 150 core-v1: dlaczego Y nie jest jednostajny (0,5) i gęstość 1/(4√y) przy etykiecie gęstości (0,5).
_NONLINEAR = re.compile(
    r'\bjest\s+(?:\w+\s+)?nieliniow\w*|\bprzeksztalcen\w*\s+nieliniow\w*|\bnieliniow\w*\s+(?:przeksztalcen|funkcj)\w*|'
    r'\bnie\s+jest\s+(?:\w+\s+)?liniow\w*|rozciag\w*[^.;\n]{0,40}nier[oó]wn\w*|'
    r'nie\s+zachowuj\w*[^.;\n]{0,25}jednostajn\w*|gestosc\w*[^.;\n]{0,30}nie\s+jest\s+stal\w*|'
    r'p\(y\s*(?:<=|≤|\\le)\s*1\)\s*=[^.;\n]{0,40}?=?\s*1/2')
_UNIFORM = re.compile(r'\b(?:ma|maja|jest|bedzie)\s+(?:tez\s+|rowniez\s+)?(?:rozklad\w*\s+)?jednostajn\w*|\by\s*~\s*u\s*\[')
_NOT_ASSERTED = re.compile(r'\b(?:nie|gdyby|jesli|jezeli|twierdz\w*|uwaza\w*|sadzi|mowi|nieprawd\w*|bledn\w*|ktos)\b')
_DENSITY_LABEL = re.compile(r"(?:\bf_?y?\s*\(\s*y\s*\)|\bgestosc\w*(?:\s+(?:zmiennej\s+)?y)?)\s*(?:wynosi|to|jest|ma\s+postac|[:=])\s*")
_RIGHT = ('1/4√y', '1/4y^1/2', '1/4y^-1/2', 'y^-1/2/4', '0,25/√y', '0.25/√y')


def _compact(value: str) -> str:
    value = re.sub(r'\\sqrt\s*\{\s*y\s*\}|\\sqrt\s*y\b|sqrt\s*\(\s*y\s*\)|\by\s*\*\*\s*0\.5', '√y', value)
    value = re.sub(r'\\frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}', r'(\1)/(\2)', value)
    return re.sub(r'[\s(){}·*]|\\cdot|\\,|\;', '', value).replace('−', '-')


def _density_function(text: str, reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text or '')).casefold()
    sentences = [s for s in re.split(r'[.;\n]+', body) if s.strip()]
    if any(_UNIFORM.search(s) and not _NOT_ASSERTED.search(s[:_UNIFORM.search(s).start()]) for s in sentences):
        return 0.0, 'twierdzi, że Y jest jednostajny'
    why = any(_NONLINEAR.search(s) for s in sentences)
    values = []
    for line in body.split('\n'):
        for label in _DENSITY_LABEL.finditer(line):
            chain = re.split(r'\s(?:dla|na|gdy|przy)\s|,|;|\s+poza\b', line[label.end():], maxsplit=1)[0]
            value = _compact(re.split(r'=', chain)[-1])
            # Postać zamknięta: pomija „gęstość jest poprawna”, wzór ogólny f_X(g⁻¹(y))·|…| i f_Y(y) = 0 poza nośnikiem.
            if re.fullmatch(r'[\d.,/^√y+-]+', value) and re.search(r'[1-9y√]', value):
                values.append(value)
    density = bool(values) and values[-1].startswith(_RIGHT)
    return 0.5 * why + 0.5 * density, f'nieliniowość/kontrprzykład={why} | gęstość={values[-1] if values else None}'


# Atrybut dotychczasowego must_have (rejestr i v3 czytają go z evaluatora).
_density_function.requires = [  # type: ignore[attr-defined]
    ["gęstoś", "gestoś", "gestos", "gęstości", "gestosci"],
    ["1/(4√y)", "1/(4√y)", "1/(4√", "1 / (4√y)", "pierwiastek", "√y", "4√y"],
    ["nie liniow", "nieliniow", "nieliniow", "przekształcen", "przeksztalcen", "zagęszcz", "zageszcz", "rozciąg",
     "rozciag"],
    ["jakobian", "jakobian", "pochodn", "transformacj", "dy/dx", "dx/dy", "odwrotn"],
    ["dystrybuant", "dystrybuant", "cdf", "p(y", "prawdopodobieństw", "prawdopodobienstw"],
]


_T: list[Task] = [
    Task(key="prawd-u-zmienna-losowa-i-jej-funkcja", domain="prawdopodobienstwo", level=6,
             tags=["edge"],
             title="Prawdopodobieństwo: rozkład funkcji zmiennej losowej (U)",
             prompt=(
                 "Zmienna X ma rozkład jednostajny na [0, 2]. Ktoś liczy Y = X² i twierdzi, że Y "
                 "też ma rozkład jednostajny, tylko na [0, 4], „bo to samo przedziały”. Wyjaśnij, "
                 "dlaczego to nieprawda, i podaj gęstość Y."
             ),
             max_tokens=1100,
             evaluator=_density_function,
             solution=(
                 "Rozkład nie przechodzi przez przekształcenie zachowując jednostajność, bo "
                 "`Y = X²` jest NIELINIOWE: przedział `x ∈ [0, 2]` rozciąga się na `[0, 4]`, ale "
                 "nierówno — wartości blisko 0 dostają mało „miejsca”, a blisko 4 dużo. Formalnie "
                 "liczy się DYSTRYBUANTĘ: `P(Y ≤ y) = P(X ≤ √y) = √y/2`, a GĘSTOŚĆ to jej "
                 "POCHODNA: `f_Y(y) = 1/(4√y)` dla `y ∈ [0, 4]`. Ta gęstość rośnie przy zerze i "
                 "maleje ku czwórce, więc rozkład nie jest jednostajny. Ogólna metoda: dla "
                 "przekształcenia odwracalnego `f_Y(y) = f_X(g⁻¹(y)) · |d/dy g⁻¹(y)|` — mnożnik to "
                 "JAKOBIAN (wartość bezwzględna pochodnej przekształcenia ODWROTNEGO), który "
                 "kompensuje zmianę skali. Jednostajność zachowuje wyłącznie przekształcenie "
                 "LINIOWE. Sprawdzenie: całka z `1/(4√y)` po [0, 4] równa się 1, więc gęstość jest "
                 "poprawna."
             ),
             expect="Rozkład nie jest jednostajny — przekształcenie nieliniowe; gęstość 1/(4√y) z "
                    "pochodnej dystrybuanty; metoda jakobianu.")
]


def fill() -> None:
    register(_T)
