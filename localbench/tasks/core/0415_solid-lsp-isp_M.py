# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=solid-lsp-isp
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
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
        key="solid-lsp-isp", domain="programowanie", level=3, lang="pl",
        title="SOLID: LSP i ISP w praktyce",
        prompt=(
            "Interfejs `Worker` ma metody `work()` i `eat()`. Klasa `Robot` implementuje `eat()` jako "
            "`raise NotImplementedError`. Które zasady SOLID są złamane i jak to poprawić? "
            "Podaj nazwy zasad oraz poprawiony podział interfejsów (maks. 4 zdania + kod w ```python)."
        ),
        max_tokens=1250,
        evaluator=lambda text, _r=(""): _solid_lsp(text),
        expect="""Złamane są LSP i ISP: Robot nie może zastąpić Workera w miejscu, gdzie oczekiwane jest eat(), bo łamie kontrakt podtypu. Naprawa: rozdzielić interfejsy na IWorkable (work) i IEatable (eat) i implementować tylko to, czego klasa naprawdę potrzebuje.
```python
class IWorkable(Protocol):
    def work(self) -> None: ...

class IEatable(Protocol):
    def eat(self) -> None: ...

class Human(IWorkable, IEatable):
    def work(self): ...
    def eat(self): ...

class Robot(IWorkable):
    def work(self): ...
```""", solution=("Złamane są LSP i ISP: Robot nie może zastąpić Workera w miejscu, gdzie oczekiwane jest eat(), "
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
