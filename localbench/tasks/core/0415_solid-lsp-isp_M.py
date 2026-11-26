"""solid-lsp-isp — SOLID: LSP i ISP w praktyce

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _solid_lsp(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "LSP wymienione": "lsp" in body or "liskov" in body or "podtyp" in body,
        "ISP wymienione": "isp" in body or "interfejsów" in body or "interfejs" in body,
        "podział interfejsów w kodzie": bool(re.search(r"(class|class)\s+\w*(Work|Eat)", text or "", re.I)),
        "uzasadnienie": any(k in body for k in ("nie implementuje", "nie powinien", "zastąpić", "kontrakt")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="solid-lsp-isp", domain="programowanie", difficulty=3, lang="pl",
        title="SOLID: LSP i ISP w praktyce",
        prompt=(
            "Interfejs `Worker` ma metody `work()` i `eat()`. Klasa `Robot` implementuje `eat()` jako "
            "`raise NotImplementedError`. Które zasady SOLID są złamane i jak to poprawić? "
            "Podaj nazwy zasad oraz poprawiony podział interfejsów (maks. 4 zdania + kod w ```python)."
        ),
        max_tokens=1250,
        evaluator=lambda text, _r=(""): _solid_lsp(text),
        solution=("Złamane są LSP i ISP: Robot nie może zastąpić Workera w miejscu, gdzie oczekiwane jest eat(), "
                  "bo łamie kontrakt podtypu. Naprawa: rozdzielić interfejsy na IWorkable (work) i IEatable (eat) "
                  "i implementować tylko to, czego klasa naprawdę potrzebuje.\n"
                  "```python\nclass IWorkable(Protocol):\n    def work(self) -> None: ...\n\n"
                  "class IEatable(Protocol):\n    def eat(self) -> None: ...\n\n"
                  "class Human(IWorkable, IEatable):\n    def work(self): ...\n    def eat(self): ...\n\n"
                  "class Robot(IWorkable):\n    def work(self): ...\n```"),
    )
]


def fill() -> None:
    register(_T)
