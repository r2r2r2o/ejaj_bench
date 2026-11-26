"""ts-generics — Generics: funkcja grupująca

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import cs_static, Task, register

TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="ts-generics", domain="typescript", difficulty=2, lang="pl",
        title="Generics: funkcja grupująca",
        prompt=(
            "Napisz generyczną funkcję `groupBy`, która przyjmuje tablicę obiektów i nazwę pola, a zwraca "
            "słownik tablic zgrupowanych po wartości tego pola. Nazwa funkcji: groupBy.\n" + TS_ONLY
        ),
        max_tokens=700, kind="ts",
        evaluator=cs_static(
            required=[r"<\s*T[^>]*>", r"K\s+extends\s+keyof\s+T", r"Record<\s*string\s*,\s*T\[\]\s*>",
                      r"for\s*\(|\breduce\b"],
            required_any=[r"String\s*\(", r"\.push\s*\(", r"reduce"],
        ),
        solution="""
export function groupBy<T, K extends keyof T>(items: T[], key: K): Record<string, T[]> {
  const out: Record<string, T[]> = {};
  for (const item of items) {
    const k = String(item[key]);
    (out[k] ??= []).push(item);
  }
  return out;
}
""",
        expect="function groupBy<T, K extends keyof T>: Record<string, T[]>",
    )
]


def fill() -> None:
    register(_T)
