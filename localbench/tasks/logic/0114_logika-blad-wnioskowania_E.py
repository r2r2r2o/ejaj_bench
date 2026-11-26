"""logika-blad-wnioskowania — Wykrycie błędu logicznego

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

def _eval_fallacy(text: str) -> tuple[float, str]:
    name = any_group([["odwrócenie implikacji", "afirmacja następnika", "affirming the consequent", "affirmatio consequentis"]])
    if name(text)[0] == 0:
        return 0.0, "brak nazwy błędu"
    return any_group([["niepoprawne", "błęd", "niesłuszn", "nie jest poprawne"],
                      ["odwrócenie implikacji", "afirmacja następnika", "affirming the consequent", "affirmatio consequentis"]])(text)

_T: list[Task] = [
    Task(
        key="logika-blad-wnioskowania", domain="logika", difficulty=2,
        title="Wykrycie błędu logicznego",
        prompt=(
            "Przesłanki: (1) Jeśli pada, to ulice są mokre. (2) Ulice są mokre.\n"
            "Wniosek: pada.\n"
            "Czy wnioskowanie jest poprawne? Podaj nazwę błędu (po polsku lub łacinie).\n"
            "Format: `Niepoprawne: <nazwa błędu>`."
        ),
        max_tokens=250,
        evaluator=lambda text, _r="": _eval_fallacy(text),
        expect="Niepoprawne: afirmacja następnika (odwrócenie implikacji).",
    )
]


def fill() -> None:
    register(_T)
