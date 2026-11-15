"""TypeScript: typy, generics, zawężanie, async, pułapki. Ocena statyczna (+ opcjonalny `tsc`)."""
from __future__ import annotations

import re

from . import Task, cs_static, matches, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

_T += [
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
    ),
    Task(
        key="ts-union-narrowing", domain="typescript", difficulty=2, lang="pl",
        title="Zawężanie typów unii",
        prompt=(
            "Masz typ `type Shape = { kind: 'circle'; r: number } | { kind: 'square'; a: number };`. "
            "Napisz funkcję `area(shape: Shape): number` używając wyczerpującego switcha (exhaustive check "
            "z typem `never`).\n" + TS_ONLY
        ),
        max_tokens=700, kind="ts",
        evaluator=cs_static(
            required=[r"case\s*['\"]circle|kind\s*===?\s*['\"]circle", r"case\s*['\"]square|kind\s*===?\s*['\"]square",
                      r"\bnever\b", r"Math\.PI|\*\*|pow"],
            required_any=[r"default\s*:", r"assertNever", r"switch\s*\("],
        ),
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
    ),
    Task(
        key="ts-utility-types", domain="typescript", difficulty=2, lang="pl",
        title="Utility types: Partial i Pick",
        prompt=(
            "Masz interfejs `User { id: number; name: string; email: string; createdAt: Date }`. "
            "Zdefiniuj typ `UserPatch` = wszystkie pola poza `id` i `createdAt`, opcjonalne. Użyj "
            "utility types (`Pick`/`Omit` i `Partial`).\n" + TS_ONLY
        ),
        max_tokens=400, kind="ts",
        evaluator=cs_static(
            required=[r"type\s+UserPatch", r"Partial\s*<", r"Omit\s*<|Pick\s*<"],
            required_any=[r"'id'", r"'createdAt'", r"User"],
        ),
        solution="""
interface User { id: number; name: string; email: string; createdAt: Date }

type UserPatch = Partial<Omit<User, 'id' | 'createdAt'>>;
""",
        expect="Partial<Omit<User, 'id' | 'createdAt'>>",
    ),
    Task(
        key="ts-async-error", domain="typescript", difficulty=2, lang="pl",
        title="async/await i obsługa błędów",
        prompt=(
            "Napisz funkcję `fetchJson<T>(url: string): Promise<T>`, która pobiera URL przez `fetch`, "
            "rzuca błąd z kodem statusu, gdy `!res.ok`, i zwraca sparsowany JSON. Użyj generyka i `await`.\n"
            + TS_ONLY
        ),
        max_tokens=600, kind="ts",
        evaluator=cs_static(
            required=[r"async\s+function|async\s+\(", r"Promise\s*<\s*T\s*>", r"await\s+fetch", r"\.ok\b", r"\bthrow\b"],
            required_any=[r"res\.status", r"\.json\s*\(\s*\)", r"response\.status"],
        ),
        solution="""
export async function fetchJson<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} dla ${url}`);
  }
  return (await res.json()) as T;
}
""",
        expect="fetch + !res.ok + throw + res.json()",
    ),
    Task(
        key="ts-hooks", domain="typescript", difficulty=2, lang="pl",
        title="React hook z typami",
        prompt=(
            "Napisz hook `useDebounced<T>(value: T, delayMs: number): T`, który zwraca wartość opóźnioną "
            "o `delayMs` i czyści poprzedni timer (`clearTimeout`). Pamiętaj o tablicy zależności.\n" + TS_ONLY
        ),
        max_tokens=700, kind="ts",
        evaluator=cs_static(
            required=[r"useState", r"useEffect", r"clearTimeout", r"setTimeout", r"\[\s*value\s*,\s*delayMs\s*\]"],
        ),
        solution="""
import { useEffect, useState } from 'react';

export function useDebounced<T>(value: T, delayMs: number): T {
  const [debounced, setDebounced] = useState(value);
  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delayMs);
    return () => clearTimeout(id);
  }, [value, delayMs]);
  return debounced;
}
""",
        expect="useState + useEffect + clearTimeout",
    ),
    Task(
        key="ts-strict-null", domain="typescript", difficulty=1, lang="pl",
        title="strictNullChecks: bezpieczny dostęp",
        prompt=(
            "Napisz funkcję `greet`, która przyjmuje opcjonalne imię i zwraca powitanie, a gdy imienia "
            "brak — powitanie ogólne. Kod ma przechodzić `strictNullChecks` i nie używać operatora `!`.\n" + TS_ONLY
        ),
        max_tokens=400, kind="ts",
        evaluator=cs_static(
            required=[r"name\s*\??\s*:\s*string", r"\?\s*:", r"return"],
            required_any=[r"\?\?", r"if\s*\(\s*!?name", r"name\s*===\s*undefined"],
            forbidden=[r"name\s*!\s*\."],
        ),
        solution="""
export function greet(name?: string): string {
  return `Cześć, ${name ?? 'gościu'}!`;
}
""",
        expect="?? lub if + brak '!'",
    ),
    Task(
        key="ts-type-guard", domain="typescript", difficulty=3, lang="pl",
        title="Type guard (predykat typu)",
        prompt=(
            "Napisz funkcję `isStringArray(x: unknown): x is string[]`, która sprawdza, że argument jest "
            "tablicą i każdy element jest stringiem.\n" + TS_ONLY
        ),
        max_tokens=500, kind="ts",
        evaluator=cs_static(
            required=[r"x\s+is\s+string\[\]", r"Array\.isArray", r"every"],
        ),
        solution="""
export function isStringArray(x: unknown): x is string[] {
  return Array.isArray(x) && x.every((v) => typeof v === 'string');
}
""",
        expect="x is string[] + Array.isArray + every",
    ),
]


def _ts_quality(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    bad = [k for k in ("any", "as any", "ts-ignore", "ts-expect-error") if k in body]
    typed = bool(re.search(r":\s*(string|number|boolean|\w+\[\])", text or ""))
    # 0,4 za „brak zakazanych konstrukcji" jest prawdziwe o dowolnym tekście —
    # „42" dostawało 0,4. Bez typów nie ma za co przyznać punktu.
    score = (0.6 if typed else 0.0) + (0.4 if (typed and not bad) else 0.0)
    return score, f"typy={typed}, zakazane konstrukcje={bad or 'brak'}"
