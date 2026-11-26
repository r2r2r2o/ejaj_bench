"""ts-type-guard — Type guard (predykat typu)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

def _bez_komentarzy(src: str) -> str:
    """Kod bez komentarzy liniowych i blokowych (regeksy nie punktują komentarzy)."""
    src = re.sub(r"/\*.*?\*/", " ", src, flags=re.S)
    return re.sub(r"(?m)//.*$", " ", src)

def _ts_guard(text: str, _r: str = "") -> tuple[float, str]:
    """F0470: predykat wiąże `every` z testem na stringi, nie z samą nazwą.

    Stare regeksy (sygnatura + isArray + every) zaliczały predykat testujący
    `typeof v === 'number'` na 1.0. Tu: brak testu typeof-==='string' albo
    brak Array.isArray tnie do 0.5 (deklarowany predykat kłamie / crash).
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    sygn = bool(re.search(r"x\s+is\s+string\[\]", body))
    is_arr = bool(re.search(r"Array\.isArray", body))
    every = bool(re.search(r"\bevery\s*\(", body))
    test = bool(re.search(r"typeof\s+\w+\s*===\s*['\"]string['\"]|typeof\s+\w+\s*==\s*['\"]string['\"]", body))
    base = (sygn + is_arr + every + test) / 4
    score = base if (test and is_arr) else min(base, 0.5)
    return round(score, 2), (f"sygnatura={'ok' if sygn else 'NIE'} | isArray={'ok' if is_arr else 'NIE'} | "
                             f"every={'ok' if every else 'NIE'} | test stringów={'ok' if test else 'NIE'}")

_T: list[Task] = [
    Task(
        key="ts-type-guard", domain="typescript", difficulty=3, lang="pl",
        title="Type guard (predykat typu)",
        prompt=(
            "Napisz funkcję `isStringArray(x: unknown): x is string[]`, która sprawdza, że argument jest "
            "tablicą i każdy element jest stringiem.\n" + TS_ONLY
        ),
        max_tokens=500, kind="ts",
        evaluator=_ts_guard,
        solution="""
export function isStringArray(x: unknown): x is string[] {
  return Array.isArray(x) && x.every((v) => typeof v === 'string');
}
""",
        expect="x is string[] + Array.isArray + every",
    )
]


def fill() -> None:
    register(_T)
