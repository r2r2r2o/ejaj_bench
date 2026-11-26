"""prawd-u-zmienna-losowa-i-jej-funkcja — Prawdopodobieństwo: rozkład funkcji zmiennej losowej (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prawd-u-zmienna-losowa-i-jej-funkcja", domain="prawdopodobienstwo", difficulty=5,
             tags=["edge"],
             title="Prawdopodobieństwo: rozkład funkcji zmiennej losowej (U)",
             prompt=(
                 "Zmienna X ma rozkład jednostajny na [0, 2]. Ktoś liczy Y = X² i twierdzi, że Y "
                 "też ma rozkład jednostajny, tylko na [0, 4], „bo to samo przedziały”. Wyjaśnij, "
                 "dlaczego to nieprawda, i podaj gęstość Y."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["gęstoś", "gestoś", "gestos", "gęstości", "gestosci"],
                 ["1/(4√y)", "1/(4√y)", "1/(4√", "1 / (4√y)", "pierwiastek", "√y", "4√y"],
                 ["nie liniow", "nieliniow", "nieliniow", "przekształcen", "przeksztalcen", "zagęszcz",
                  "zageszcz", "rozciąg", "rozciag"],
                 ["jakobian", "jakobian", "pochodn", "transformacj", "dy/dx", "dx/dy", "odwrotn"],
                 ["dystrybuant", "dystrybuant", "cdf", "p(y", "prawdopodobieństw", "prawdopodobienstw"],
             ]),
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
