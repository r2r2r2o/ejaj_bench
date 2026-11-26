"""ts-union-narrowing — Zawężanie typów unii

Poziom E (easy). Plik wygenerowany w podziale P3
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

def _ts_union_narrowing(text: str, _r: str = "") -> tuple[float, str]:
    """F0465: wyczerpywalność + wykładnik przy właściwej zmiennej w każdej gałęzi.

    Stare `Math.PI|**|pow` punktowało wyczerpujący switch z błędnym
    `Math.PI * shape.r` (brak kwadratu) na 1.0. Tu: PI oraz r² (r**2, r*r
    lub pow(r,2)) i a² — każda potęga przy swojej zmiennej.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    kwadrat = r"(?:{v}\s*\*\*\s*2|{v}\s*\*\s*{v}|pow\s*\(\s*{v}\s*,\s*2\s*\))"
    checks = {
        "galaz circle": bool(re.search(r"case\s*['\"]circle|kind\s*===?\s*['\"]circle", body, re.I)),
        "galaz square": bool(re.search(r"case\s*['\"]square|kind\s*===?\s*['\"]square", body, re.I)),
        "never": bool(re.search(r"\bnever\b", body)),
        "Math.PI": bool(re.search(r"Math\.PI", body)),
        "r do kwadratu": bool(re.search(kwadrat.format(v=r"(?:shape\.)?r\b"), body)),
        "a do kwadratu": bool(re.search(kwadrat.format(v=r"(?:shape\.)?a\b"), body)),
        "default/switch": bool(re.search(r"default\s*:|assertNever|switch\s*\(", body, re.I)),
    }
    ok = sum(checks.values())
    score = ok / len(checks)
    # Brak kwadratu w którejkolwiek gałęzi to zły wynik, nie brak ozdobnika.
    # Tak samo brak never: bez niego switch nie jest wyczerpujący (istota zadania).
    if not checks["r do kwadratu"] or not checks["a do kwadratu"] or not checks["never"]:
        score = min(score, 0.5)
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="ts-union-narrowing", domain="typescript", difficulty=2, lang="pl",
        title="Zawężanie typów unii",
        prompt=(
            "Masz typ `type Shape = { kind: 'circle'; r: number } | { kind: 'square'; a: number };`. "
            "Napisz funkcję `area(shape: Shape): number` używając wyczerpującego switcha (exhaustive check "
            "z typem `never`).\n" + TS_ONLY
        ),
        max_tokens=700, kind="ts",
        evaluator=_ts_union_narrowing,
        solution="""
type Shape = { kind: 'circle'; r: number } | { kind: 'square'; a: number };

export function area(shape: Shape): number {
  switch (shape.kind) {
    case 'circle':
      return Math.PI * shape.r ** 2;
    case 'square':
      return shape.a ** 2;
    default: {
      const _exhaustive: never = shape;
      throw new Error(`nieznany kształt: ${_exhaustive}`);
    }
  }
}
""",
        expect="switch + never",
    )
]


def fill() -> None:
    register(_T)
