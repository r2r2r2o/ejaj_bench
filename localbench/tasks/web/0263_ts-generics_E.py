# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-generics
# verifier_kind=exec
# execution_requirement=always
# capability_group=web_api_formaty
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""ts-generics — Generics: funkcja grupująca

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import cs_static, Task, register

TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="ts-generics", domain="typescript", level=2, lang="pl",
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
        expect="""
export function groupBy<T, K extends keyof T>(items: T[], key: K): Record<string, T[]> {
  const out: Record<string, T[]> = {};
  for (const item of items) {
    const k = String(item[key]);
    (out[k] ??= []).push(item);
  }
  return out;
}
""",
    )
]


def fill() -> None:
    register(_T)
