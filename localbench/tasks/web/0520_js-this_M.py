"""js-this — JS: `this` i metody

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _this(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "this przy wywołaniu": any(k in body for k in ("przy wywołaniu", "utrata kontekstu", "traci kontekst", "nie ma this", "undefined")),
        "bind": "bind" in body,
        "arrow": "=>" in body or "arrow" in body or "strzałk" in body or "strzalk" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="js-this", domain="javascript", difficulty=3, lang="pl", title="JS: `this` i metody",
         prompt=("Dlaczego `const f = obj.metoda; f()` rzuca błąd lub daje `undefined`? Podaj dwa sposoby "
                 "zachowania kontekstu (`bind`, arrow). Kod w ```js."),
         max_tokens=600,
         evaluator=lambda text, _r=(""): _this(text),
         expect="`this` wiąże się przy wywołaniu, nie przy przypisaniu: `f()` traci `obj`. Naprawa: `obj.metoda.bind(obj)` "
                "albo arrow function przechwytująca `this` z otoczenia.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = '`this` wiąże się przy wywołaniu, nie przy przypisaniu: `f()` traci `obj`. Naprawa: `obj.metoda.bind(obj)` albo arrow function przechwytująca `this` z otoczenia.'
    register(_T)
